"""Exploratory spatial grammar. No candidate can supply training votes to its own mission."""

from collections import Counter, defaultdict
from .spatial import Observation, analyze


def mode(counts):
    return min(counts, key=lambda t: (-counts[t], t)) if counts else None


def predict(rows):
    """Hold out entire missions. A missing context is an abstention, even if a marginal exists."""
    for mission in sorted({r["mission"] for r in rows}):
        votes = defaultdict(Counter)
        marginal = defaultdict(Counter)
        support = defaultdict(list)
        for r in rows:
            if r["mission"] != mission:
                key = r["bank"], r["context"]
                votes[key][r["actual"]] += 1
                marginal[r["bank"]][r["actual"]] += 1
                support[key].append(r)
        for r in rows:
            if r["mission"] == mission:
                key = r["bank"], r["context"]
                guess = mode(votes[key])
                r.update(
                    prediction=guess,
                    baseline=mode(marginal[r["bank"]]),
                    support=votes[key].total(),
                    votes=dict(votes[key]),
                    witnesses=[s["ref"] for s in support[key] if s["actual"] == guess][
                        :4
                    ],
                    outcome=(
                        "unseen"
                        if guess is None
                        else "hit" if guess == r["actual"] else "miss"
                    ),
                )
    covered = [r for r in rows if r["outcome"] != "unseen"]
    return dict(
        eligible=len(rows),
        missions=len({r["mission"] for r in rows}),
        covered=len(covered),
        correct=sum(r["outcome"] == "hit" for r in covered),
        marginal=sum(r["baseline"] == r["actual"] for r in covered),
    )


def sample(o, p, context, actual, **kw):
    return dict(
        bank=o.bank,
        mission=o.m["mission"],
        ref=[o.m["id"], *p],
        context=context,
        actual=actual,
        **kw
    )


def trials(maps, objects):
    source = {m["id"]: Observation(m) for m in maps}
    tests = {k: [] for k in ("facade", "module", "corner", "flower")}
    # All occurrences of the selected visual roles, irrespective of segmentation.
    roles = {
        1: {106, 108, 109},
        2: {119, 120, 53},
        3: {62, 63, 64, 65, 66, 115, 116, 117},
    }
    for o in source.values():
        for x, y in o.cells:
            p = x, y + 1
            if p not in o.cells:
                continue
            t = o.top((x, y))
            if t in roles[o.bank]:
                tests["module"].append(sample(o, p, t, o.top(p)))
            if o.bank == 3 and y > 0:
                for symbol in (91, 106, 107):
                    if o.has((x, y), {symbol}):
                        tests["flower"].append(
                            sample(
                                o,
                                p,
                                symbol,
                                int(o.has(p, {201})),
                                above=int(o.has((x, y - 1), {201})),
                            )
                        )
    for r in objects:
        o = source[r["strip"]]
        if r["kind"] == "junction":
            for corner in r["corners"]:
                i, j = corner["quadrant"]
                direction = ("N" if j < 0 else "S") + ("W" if i < 0 else "E")
                tests["corner"].append(
                    sample(
                        o,
                        corner["outer"],
                        direction,
                        corner["observed"][1],
                        object=r["id"],
                    )
                )
        if r["kind"] == "building" and r["bank"] in (2, 3):
            # Include even one-row and clipped facades. Never filter by bottom row or closure.
            x, y, w, _ = r["box"]
            target = y + r["roofRows"] + 1
            if target < o.h:
                for i in range(x, x + w):
                    p = i, target
                    tests["facade"].append(
                        sample(o, p, o.top((i, target - 1)), o.top(p), object=r["id"])
                    )
    return tests


def row_scores(rows, closed_ids=None):
    groups = defaultdict(list)
    for r in rows:
        groups[r["object"]].append(r)
    selected = [
        g for key, g in groups.items() if closed_ids is None or key in closed_ids
    ]
    covered = [g for g in selected if all(r["outcome"] != "unseen" for r in g)]
    exact = [g for g in covered if all(r["outcome"] == "hit" for r in g)]

    def signature(g):
        return g[0]["bank"], tuple(r["actual"] for r in g)

    return dict(
        eligible=len(selected),
        covered=len(covered),
        correct=len(exact),
        copiedUpper=sum(all(r["context"] == r["actual"] for r in g) for g in covered),
        correctWithoutTrainingRow=sum(
            not any(
                signature(g) == signature(other)
                and g[0]["mission"] != other[0]["mission"]
                for other in groups.values()
            )
            for g in exact
        ),
    )


def compare_houses(maps, complete):
    """Align disjoint observations by extent. Never conflate overlay and substrate."""
    observations = {m["id"]: Observation(m) for m in maps}
    families = defaultdict(list)
    for r in complete:
        o = observations[r["strip"]]
        x, y, w, h = r["box"]
        stacks = {(i - x, j - y): o.cells[i, j][1:] for i, j in r["mask"]}
        r["underlays"] = dict(Counter(t for s in stacks.values() for t in s[:-1]))
        r["peers"] = []
        families[r["bank"], w, h, r["roofRows"]].append((r, stacks))
    for group in families.values():
        for r, a in group:
            for other, b in group:
                if r is other:
                    continue
                common = a.keys() & b.keys()
                r["peers"].append(
                    dict(
                        id=other["id"],
                        cells=len(common),
                        sameTop=sum(a[k][-1] == b[k][-1] for k in common),
                        sameUnder=sum(
                            bool(a[k][:-1]) and a[k][:-1] == b[k][:-1] for k in common
                        ),
                        changedAboveSameUnder=sorted(
                            k
                            for k in common
                            if a[k][:-1]
                            and a[k][:-1] == b[k][:-1]
                            and a[k][-1] != b[k][-1]
                        ),
                    )
                )
    return sum(len(r["peers"]) for r in complete) // 2


def survey(maps):
    objects = analyze(maps)
    tests = trials(maps, objects)
    results = {name: predict(rows) for name, rows in tests.items()}
    layout = defaultdict(list)
    for r in objects:
        layout[r["kind"]].append(r)
    houses = layout["building"]
    complete = [r for r in houses if r["complete"]]
    paired = compare_houses(maps, complete)
    closed_ids = {r["id"] for r in complete}
    eligible = [
        r
        for r in complete
        if all(r["probes"][d]["visible"] == r["probes"][d]["span"] for d in "NS")
    ]
    access = {}
    for distance in (1, 2, 3):

        def hit(r, d):
            return any(a["distance"] <= distance for a in r["probes"][d]["hits"])

        access[str(distance)] = dict(
            eligible=len(eligible),
            north=sum(hit(r, "N") for r in eligible),
            south=sum(hit(r, "S") for r in eligible),
            sharedSouth=sum(
                len(
                    {
                        a["building"]
                        for a in r.get("contacts", [])
                        if a["distance"] <= distance
                    }
                )
                >= 2
                for r in layout["settlement"]
            ),
        )
    flowers = {}
    for t in (91, 106, 107):
        group = [r for r in tests["flower"] if r["context"] == t]
        flowers[str(t)] = dict(
            total=len(group),
            below=sum(r["actual"] for r in group),
            above=sum(r["above"] for r in group),
        )
    planting = {}
    for bank in (2, 3):
        plots = [
            r
            for r in layout["garden"]
            if r["bank"] == bank
            and "zones" in r
            and all(v["area"] for v in r["zones"].values())
        ]
        margin = [r["zones"]["margin"] for r in plots]
        core = [r["zones"]["core"] for r in plots]
        differences = [
            a["planted"] / a["area"] - b["planted"] / b["area"]
            for a, b in zip(margin, core)
        ]
        planting[str(bank)] = dict(
            plots=len(plots),
            marginHigher=sum(d > 0 for d in differences),
            coreHigher=sum(d < 0 for d in differences),
            meanDifference=round(sum(differences) / len(plots), 5) if plots else None,
        )
    summary = dict(
        planting=planting,
        version=1,
        observations=len(maps),
        counts=dict(Counter(r["kind"] for r in objects)),
        buildings={
            name: dict(
                total=sum(r["name"] == name for r in houses),
                closed=sum(r["name"] == name for r in complete),
            )
            for name in sorted({r["name"] for r in houses})
        },
        alignedPairs=paired,
        closedBuildings=len(complete),
        withDoor=sum(bool(r["doors"]) for r in complete),
        gardens=dict(Counter(r["name"] for r in layout["garden"])),
        flowers=flowers,
        widths={
            str(b): dict(
                Counter(str(r["width"]) for r in layout["road"] if r["bank"] == b)
            )
            for b in (2, 3)
        },
        junctions=dict(Counter(r["name"] for r in layout["junction"])),
        links=sum(len(r.get("links", {})) for r in layout["junction"]) // 2,
        settlements=dict(Counter(r["name"] for r in layout["settlement"])),
        terraces=dict(
            groups=len(layout["terrace"]),
            sharedDoors=sum(r["doorFrontages"] >= 2 for r in layout["terrace"]),
            routes=sum(len(r["routes"]) for r in layout["terrace"]),
            countryDoors=sum(len(r["doors"]) for r in houses if r["bank"] == 2),
        ),
        probes=access,
        holdout=results,
        facadeRows=row_scores(tests["facade"]),
        closedFacadeRows=row_scores(tests["facade"], closed_ids),
    )
    return dict(summary=summary, objects=objects, tests=tests)
