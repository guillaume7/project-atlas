"""Finite-window spatial evidence. Never join separate strips or complete missing art."""

from collections import Counter, defaultdict
from itertools import groupby
from .learn import validate, DIRECTIONS, OPPOSITE

DIR = DIRECTIONS


def step(p, delta, n=1):
    return p[0] + delta[0] * n, p[1] + delta[1] * n


def runs(values):
    for _, g in groupby(enumerate(sorted(values)), lambda kv: kv[1] - kv[0]):
        yield [v for i, v in g]


def parts(points):
    left = set(points)
    for start in sorted(left, key=lambda p: (p[1], p[0])):
        if start not in left:
            continue
        left.remove(start)
        region = [start]
        for p in region:
            for d in DIR.values():
                q = step(p, d)
                if q in left:
                    left.remove(q)
                    region.append(q)
        yield set(region)


def box(points):
    xs, ys = zip(*points)
    return min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1


def rectangle(x, y, w, h):
    return {(i, j) for i in range(x, x + w) for j in range(y, y + h)}


class Observation:
    def __init__(self, m):
        self.m = m
        self.bank = m["bank"]
        self.w, self.h = m["width"], m["height"]
        self.cells = {(i % self.w, i // self.w): s for i, s in enumerate(m["cells"])}
        self.objects = []

    def top(self, p):
        s = self.cells.get(p, ())
        return s[-1] if len(s) > 1 else -1

    def has(self, p, tiles):
        return any(t in tiles for t in self.cells.get(p, ())[1:])

    def ground(self, p):
        return (self.cells[p][0] - 210) // 8 if p in self.cells else -1

    def select(self, tiles):
        return {p for p in self.cells if self.has(p, tiles)}

    def add(self, kind, name, mask, **kwargs):
        mask = set(mask)
        if not mask or not mask <= self.cells.keys():
            raise ValueError("invalid observed footprint")
        borders = [
            side
            for side, d in DIR.items()
            if any(step(p, d) not in self.cells for p in mask)
        ]
        obj = dict(
            id=f'{self.m["id"]}:{len(self.objects)}',
            strip=self.m["id"],
            mission=self.m["mission"],
            bank=self.bank,
            kind=kind,
            name=name,
            box=box(mask),
            mask=sorted(mask),
            edges=borders,
            **kwargs,
        )
        self.objects.append(obj)
        return obj


def buildings(o):
    """Visual role seeds. Geometry and relationships come from each actual placement."""
    b = o.bank
    # Tunable extent for tiled roof runs. Keep incomplete fragments as controls.
    if b == 1:
        for region in parts(o.select(set(range(99, 110)) | set(range(115, 120)))):
            x, y, w, h = box(region)
            cap = (
                o.top((x, y)),
                o.top((x + w - 1, y)),
                o.top((x, y + h - 1)),
                o.top((x + w - 1, y + h - 1)),
            )
            if h < 3 or not any(o.top(p) in (99, 100, 101) for p in region):
                continue
            doors = [p for p in region if o.top(p) == 118]
            complete = cap == (99, 101, 116, 117) and len(region) == w * h
            o.add(
                "building",
                "Reed structure",
                region,
                complete=complete,
                basis=(
                    "four terminal corners"
                    if complete
                    else "open or irregular perimeter"
                ),
                roofRows=h - 2,
                facadeRows=2,
                doors=sorted(doors),
                caps=cap,
            )
        # Repeated top triplets separate abutting tents of unequal depth.
        for x, y in sorted(o.select({89})):
            w = 1
            while w < 3 and o.top((x + w, y)) == 89 + w:
                w += 1
            h = 1
            while o.top((x, y + h)) == 92:
                h += 1
            if o.top((x, y + h)) == 96:
                h += 1
            region = {p for p in rectangle(x, y, w, h) if o.top(p) in range(89, 99)}
            ok = (
                w == 3
                and h >= 3
                and len(region) == w * h
                and [o.top((x + j, y + h - 1)) for j in range(3)] == [96, 97, 98]
            )
            o.add(
                "building",
                "Tent",
                region,
                complete=ok,
                basis="paired cap rows" if ok else "missing cap",
                roofRows=h - 1,
                facadeRows=1,
                doors=[],
            )
        return
    if b == 2:
        roofs = [("Country house", {56, 57}), ("Slate roof", {31, 32})]
        facade = {1, 8, 13, 21, 22, 25, 82, 118, 49, 50, 51, 52, 53, 54, 55, 119, 120}
        door = {21, 22, 49}
    else:
        roofs = [("Town frontage", {50, 105, 146})]
        facade = (
            set(range(45, 50))
            | set(range(53, 76))
            | {
                88,
                89,
                90,
                103,
                104,
                113,
                114,
                115,
                116,
                117,
                118,
                119,
                120,
                142,
                143,
                144,
                148,
                149,
                150,
                151,
                152,
                153,
                154,
                155,
                156,
                157,
                158,
                159,
                160,
                161,
                162,
                163,
                164,
                165,
                166,
                167,
                168,
                169,
            }
        )
        door = {53, 55}
    for name, ids in roofs:
        for region in parts({p for p in o.cells if o.top(p) in ids}):
            x, y, w, h = box(region)
            if len(region) != w * h:
                continue
            rows = []
            for j in range(y + h, o.h):
                row = {(i, j) for i in range(x, x + w) if o.has((i, j), facade)}
                if len(row) < w * 0.75:
                    break
                rows.append(row)
            if not rows:
                continue
            front = set().union(*rows)
            mask = region | front
            ends = ({54}, {55}) if b == 2 else ({69, 71, 73}, {70, 72, 74})
            # A terminal post supplies positive closure even on the last column.
            caps = [
                all(o.top((i, j)) in end for j in range(y + h, y + h + len(rows)))
                for i, end in zip((x, x + w - 1), ends)
            ]
            closed = (x > 0 or caps[0]) and (x + w < o.w or caps[1])
            ok = (
                closed
                and len(rows) >= 2
                and len(front) == len(rows) * w
                and y > 0
                and y + h + len(rows) < o.h
            )
            o.add(
                "building",
                name,
                mask,
                complete=ok,
                roofRows=h,
                facadeRows=len(rows),
                basis="bounded roof and facade" if ok else "edge or missing facade",
                caps=caps,
                doors=sorted(p for p in front if o.top(p) in door),
            )


def roads(o):
    """Measure road ribbons only where a matching pair of kerbs is visible."""
    b = o.bank
    if b == 1:
        return
    kerbs = ({131}, {130}, {132}, {133}) if b == 2 else ({180}, {179}, {181}, {182})
    road_ids = {138, 139, 140, 141, 142, 163, 164, 165, 166}

    def surface(p):
        if b == 2:
            return o.has(p, road_ids)
        return o.ground(p) == 3 or o.has(
            p, {125, 127, 128, 129, 130, 131, 132, 133, 134, 135, 172, 174, 178}
        )

    for axis, delta, low, high in [
        ("EW", (0, 1), *kerbs[:2]),
        ("NS", (1, 0), *kerbs[2:]),
    ]:
        samples = defaultdict(list)
        for start in sorted(o.select(low)):
            for n in range(1, max(o.w, o.h)):
                p = step(start, delta, n)
                if p not in o.cells:
                    break
                if o.has(p, high):
                    if b == 2:
                        first, last = (165, 166) if axis == "EW" else (163, 164)
                        if not o.has(step(start, delta), {first}) or not o.has(
                            step(p, delta, -1), {last}
                        ):
                            break
                        if any(
                            not o.has(step(start, delta, j), {142})
                            for j in range(2, n - 1)
                        ):
                            break
                    if n >= 3:
                        samples[start[delta[1]], n - 1].append(start[delta[0]])
                    break
                if not surface(p) or o.has(p, set.union(*kerbs)):
                    break
        for (fixed, width), positions in sorted(samples.items()):
            for run in runs(positions):
                mask = (
                    rectangle(run[0], fixed, len(run), width + 2)
                    if axis == "EW"
                    else rectangle(fixed, run[0], width + 2, len(run))
                )
                # A long view down the street between distant kerbs can mimic a width.
                # Town has no distinct shoulder alphabet, so keep short runs separate.
                parallel = (1, 0) if axis == "EW" else (0, 1)
                transverse = {163, 164} if axis == "EW" else {165, 166}
                ambiguous = len(run) < width and (
                    b == 3
                    or any(
                        o.has(step(p, parallel, n), transverse)
                        for p in mask
                        for n in (-1, 1)
                    )
                )
                o.add(
                    "span" if ambiguous else "road",
                    "Ambiguous span" if ambiguous else "Paired kerbs",
                    mask,
                    axis=axis,
                    width=width,
                    length=len(run),
                    crosswalk=sum(o.has(p, {178}) for p in mask) if b == 3 else 0,
                )
    if b == 2:
        centers = o.select({142})
        for p in sorted(centers):
            arms = [k for k, d in DIR.items() if step(p, d) in centers]
            # A wide straight core also produces degree-three pixels.
            wide = any(
                rectangle(p[0] + i, p[1] + j, 2, 2) <= centers
                for i in (-1, 0)
                for j in (-1, 0)
            )
            if len(arms) < 3 or wide:
                continue
            corners = []
            for i, j in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
                if ("W" if i < 0 else "E") in arms and ("N" if j < 0 else "S") in arms:
                    q, r = step(p, (i, j)), step(p, (i, j), 2)
                    if r in o.cells:
                        corners.append(
                            dict(
                                inner=q,
                                outer=r,
                                quadrant=[i, j],
                                observed=[o.top(q), o.top(r)],
                            )
                        )
            o.add(
                "junction",
                "Crossroads" if len(arms) == 4 else "T junction",
                rectangle(p[0] - 2, p[1] - 2, 5, 5) & o.cells.keys(),
                center=p,
                arms=arms,
                corners=corners,
            )
        # Trace reciprocal links. Never extrapolate around a bend or past a crop.
        nodes = {r["center"]: r for r in o.objects if r["kind"] == "junction"}
        for p, r in nodes.items():
            r["links"] = {}
            for arm in r["arms"]:
                q = step(p, DIR[arm])
                while q in centers and q not in nodes:
                    q = step(q, DIR[arm])
                if q in nodes and OPPOSITE[arm] in nodes[q]["arms"]:
                    r["links"][arm] = nodes[q]["id"]
        # A two-cell street can branch without any central 142 tile.
        for p in sorted(o.select({138, 140})):
            v = 1 if o.has(p, {140}) else -1
            q = step(p, (1, 0))
            if not o.has(q, {141 if v == 1 else 139}):
                continue
            if o.has(step(p, (0, v)), {163}) and o.has(step(q, (0, v)), {164}):
                corners = []
                for point, dx in [(p, -1), (q, 1)]:
                    r = step(point, (dx, v))
                    if r in o.cells:
                        corners.append(
                            dict(
                                inner=point,
                                outer=r,
                                quadrant=[dx, v],
                                observed=[o.top(point), o.top(r)],
                            )
                        )
                o.add(
                    "junction",
                    "Narrow T",
                    rectangle(p[0] - 1, p[1] - 1, 4, 3) & o.cells.keys(),
                    arms=["E", "W", "S" if v > 0 else "N"],
                    corners=corners,
                    center=p,
                )
    else:
        for region in parts(o.select({178})):
            o.add("crossing", "Zebra crossing", region)


def gardens(o):
    """Conservative enclosure test. Unknown edges cannot certify closure."""
    if o.bank == 1:
        return
    if o.bank == 2:
        boundaries = {
            "path": set(range(185, 191)),
            "wall": {38, 39, 45, 75, 76, 77, 78, 79, 80, 113, 114, 115},
            "kerb": set(range(130, 138)),
            "edging": {177, 178},
            "deck": {194, 195, 202, 203},
        }
        grass = {1, 2, 3, 4}
        plants = {
            44,
            62,
            63,
            64,
            65,
            66,
            67,
            68,
            69,
            70,
            71,
            72,
            73,
            74,
            179,
            180,
            181,
            182,
            183,
            184,
            192,
            193,
            199,
            204,
            205,
            206,
            207,
        }
    else:
        boundaries = {
            "wall": {91, 95},
            "hedge": {106, 107, 108, 109, 110},
            "kerb": set(range(179, 187)),
            "edging": {203, 204, 205, 206},
        }
        grass = {2}
        plants = {52, 96, 97, 98, 99, 100, 189, 190, 191, 192, 193, 197, 201, 202}
    barriers = {p: kind for kind, tiles in boundaries.items() for p in o.select(tiles)}
    for obj in o.objects:
        if obj["kind"] == "building":
            barriers.update((p, "building") for p in obj["mask"])
    green = {p for p in o.cells if o.ground(p) in grass and p not in barriers}
    for region in parts(green):
        if len(region) < 6:
            continue
        rim = Counter()
        openings = set()
        for p in region:
            for d in DIR.values():
                q = step(p, d)
                if q in region:
                    continue
                tag = barriers.get(q, "unknown" if q not in o.cells else "transition")
                rim[tag] += 1
                if tag == "transition":
                    openings.add(q)
        planting = sum(o.has(p, plants) for p in region)
        if (
            not planting
            or sum(v for k, v in rim.items() if k not in ("unknown", "transition")) < 4
        ):
            continue
        if o.bank == 2 and any(o.has(p, {116, 117}) for p in region):
            continue
        closed = not rim["unknown"] and not rim["transition"]
        # Compare cells alongside a visible barrier with a fully observed interior.
        # Neither an open terrain change nor the edge of a strip is evidence of a rim.
        margin = {
            p for p in region if any(step(p, d) in barriers for d in DIR.values())
        }
        core = {p for p in region if all(step(p, d) in region for d in DIR.values())}
        o.add(
            "garden",
            "Enclosed green" if closed else "Green fragment",
            region,
            complete=closed,
            neighbors=[
                r["id"]
                for r in o.objects
                if r["kind"] == "building"
                and any(step(p, d) in region for p in r["mask"] for d in DIR.values())
            ],
            zones={
                label: dict(
                    area=len(cells), planted=sum(o.has(p, plants) for p in cells)
                )
                for label, cells in (("margin", margin), ("core", core))
            },
            rim=dict(rim),
            planted=planting,
            openings=sorted(openings),
            area=len(region),
        )
    # A planting band is a component of landscaping, not a whole parcel.
    if o.bank == 3:
        for y in range(1, o.h - 1):
            for run in runs(x for x in range(o.w) if o.has((x, y), {91, 106, 107})):
                if len(run) < 2:
                    continue
                flowers = [x for x in run if o.has((x, y + 1), {201})]
                o.add(
                    "border",
                    "Landscape edge",
                    rectangle(run[0], y, len(run), 1),
                    below=len(flowers),
                    above=sum(o.has((x, y - 1), {201}) for x in run),
                    material=o.top((run[0], y)),
                    length=len(run),
                    row=y,
                )
    else:
        # Keep a wall with an opening separate from a region sealed by paths.
        for x, y in sorted(o.select({77})):
            for u, v in sorted(o.select({78})):
                if y != v or u - x < 3:
                    continue
                for a, z in sorted(o.select({79})):
                    if a != x or z - y < 3 or not o.has((u, z), {80}):
                        continue
                    side = {(x, j) for j in range(y + 1, z)} | {
                        (u, j) for j in range(y + 1, z)
                    }
                    if not all(o.has(p, {75 if p[0] == x else 76}) for p in side):
                        continue
                    missing = [
                        (i, j)
                        for i in range(x + 1, u)
                        for j in (y, z)
                        if not o.has((i, j), {45, 79, 80})
                    ]
                    interior = rectangle(x + 1, y + 1, u - x - 1, z - y - 1)
                    if len(missing) > u - x - 1 or not any(
                        o.ground(p) in grass for p in interior
                    ):
                        continue
                    if not any(o.has(p, plants) for p in interior):
                        continue
                    o.add(
                        "garden",
                        "Walled plot",
                        rectangle(x, y, u - x + 1, z - y + 1),
                        complete=True,
                        area=len(interior),
                        rim={"wall": 2 * (u - x + z - y) - len(missing)},
                        openings=missing,
                        planted=sum(o.has(p, plants | {74}) for p in interior),
                    )


def circulation(o):
    """Partition marked paths, then test projected facade contacts without bridging gaps."""
    b = o.bank
    paths = {1: set(range(147, 153)), 2: set(range(185, 191)), 3: set(range(179, 187))}[
        b
    ]
    network = o.select(paths)
    if b == 3:
        first = min((p[1] for p in o.cells if o.top(p) >= 0), default=o.h)
        network |= {
            p
            for p in o.cells
            if o.ground(p) in (0, 1, 4, 5) and o.top(p) == -1 and p[1] >= first
        }
    buildings = [r for r in o.objects if r["kind"] == "building"]
    occupied = {p for r in buildings for p in r["mask"]}
    blocked = {
        1: set(),
        2: {38, 39, 45, 75, 76, 77, 78, 79, 80, 113, 114, 115, 177, 178},
        3: {91, 95, 106, 107, 108, 109, 110},
    }
    obstacles = occupied | o.select(blocked[b])
    network -= obstacles
    groups = [g for g in parts(network) if len(g) >= 3]
    labels = {p: i for i, g in enumerate(groups) for p in g}
    links = defaultdict(list)
    for r in buildings:
        probes = {}
        for side, d in DIR.items():
            sidecells = [p for p in r["mask"] if step(p, d) not in r["mask"]]
            hits = []
            for p in sidecells:
                for distance in (1, 2, 3):
                    q = step(p, d, distance)
                    if q not in o.cells or q in obstacles:
                        break
                    if q in labels:
                        hits.append(
                            dict(start=p, end=q, distance=distance, component=labels[q])
                        )
                        break
            probes[side] = dict(
                visible=sum(step(p, d, 3) in o.cells for p in sidecells),
                span=len(sidecells),
                hits=hits,
            )
        r["probes"] = probes
        for i in {hit["component"] for hit in probes["S"]["hits"]}:
            links[i].append(r)
    for i, group in enumerate(groups):
        if not links[i]:
            continue
        members = links[i]
        o.add(
            "settlement" if len(members) > 1 else "frontage",
            "Shared circulation" if len(members) > 1 else "Single frontage",
            group,
            component=i,
            buildings=[r["id"] for r in members],
            contacts=[
                dict(building=r["id"], **hit)
                for r in members
                for hit in r["probes"]["S"]["hits"]
                if hit["component"] == i
            ],
            completeMembers=sum(r["complete"] for r in members),
        )
    # A row is a competing settlement hypothesis independent of marked paths.
    by_top = defaultdict(list)
    for r in buildings:
        by_top[r["box"][1]].append(r)
    for y, row in sorted(by_top.items()):
        if len(row) < 2:
            continue
        row.sort(key=lambda r: r["box"][0])
        gaps = [c["box"][0] - a["box"][0] - a["box"][2] for a, c in zip(row, row[1:])]
        o.add(
            "settlement",
            "Roof alignment",
            set().union(*(set(r["mask"]) for r in row)),
            buildings=[r["id"] for r in row],
            gaps=gaps,
            completeMembers=sum(r["complete"] for r in row),
        )


def terraces(o):
    """Trace exposed surfaces only. Store a shortest route to paving per possible door."""
    if o.bank != 2:
        return
    houses = [r for r in o.objects if r["kind"] == "building"]
    occupied = {p for r in houses for p in r["mask"]}
    paved = {p for p in o.cells if 185 <= o.top(p) <= 190}
    deck = {p for p in o.cells if o.top(p) in {194, 195, 202, 203}}
    for group in parts((deck | paved) - occupied):
        queue = sorted(group & paved)
        if not queue or not group & deck:
            continue
        predecessor = {p: None for p in queue}
        for p in queue:
            for d in DIR.values():
                q = step(p, d)
                if q in group and q not in predecessor:
                    predecessor[q] = p
                    queue.append(q)
        members, routes = [], []
        local_deck = group & deck
        for r in houses:
            if not any(step(p, DIR["S"]) in local_deck for p in r["mask"]):
                continue
            members.append(r)
            for door in r["doors"]:
                p = step(door, DIR["S"])
                if p not in group or p not in deck:
                    continue
                route = [door]
                while p is not None:
                    route.append(p)
                    p = predecessor[p]
                routes.append(dict(building=r["id"], points=route))
        if members:
            o.add(
                "terrace",
                "Deck and path",
                group,
                buildings=[r["id"] for r in members],
                completeMembers=sum(r["complete"] for r in members),
                routes=routes,
                doorFrontages=len({a["building"] for a in routes}),
                deck=len(deck & group),
                paved=len(group & paved),
            )


def analyze(maps):
    validate(maps)
    result = []
    for m in maps:
        o = Observation(m)
        for detector in (buildings, roads, gardens, circulation, terraces):
            detector(o)
        result.extend(o.objects)
    return result
