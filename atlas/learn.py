"""Translation-only discovery. Coordinates never cross an input observation."""
from collections import Counter, defaultdict
from itertools import combinations
from math import log2

DIRECTIONS = {"N":(0,-1), "E":(1,0), "S":(0,1), "W":(-1,0)}
OPPOSITE = {"N":"S","S":"N","E":"W","W":"E"}


def points(m):
    for i, stack in enumerate(m["cells"]):
        yield (i % m["width"], i // m["width"]), stack[-1] if len(stack)>1 else -1


def grid(m):
    return dict(points(m))


def validate(maps):
    if len({m["id"] for m in maps}) != len(maps):
        raise ValueError("duplicate observation id")
    for m in maps:
        if m["origin"] != "original" or len(m["cells"]) != m["width"]*m["height"]:
            raise ValueError("expected complete original observations")


def adjacency(maps):
    # Trials include empty neighbors. An invisible neighbor outside the window
    # supplies neither positive nor negative evidence.
    trials = defaultdict(list)
    for m in maps:
        g = grid(m)
        for (x,y),a in g.items():
            if a < 0:
                continue
            for d,(dx,dy) in DIRECTIONS.items():
                b = g.get((x+dx,y+dy))
                if b is not None:
                    trials[a,d].append((b,[m["id"],x,y]))
    return trials


def relationships(trials):
    counts = {key: Counter(t for t,_ in rows) for key,rows in trials.items()}
    for (a,d), dist in sorted(counts.items()):
        n = dist.total()
        entropy = -sum(c/n*log2(c/n) for c in dist.values())
        for b,c in sorted(dist.items()):
            if b<0 or c<2:
                continue
            reverse = counts[b,OPPOSITE[d]].total()
            yield dict(tile=a, direction=d, neighbor=b, support=c, trials=n,
                       confidence=round(c/n,5), reciprocal=round(c/reverse,5),
                       entropy=round(entropy,4), evidence="B",
                       examples=[r for t,r in trials[a,d] if t==b],
                       exceptions=[r for t,r in trials[a,d] if t!=b][:6])


def components(m, strong):
    g = grid(m)
    remaining = {p for p,t in g.items() if t>=0}
    for start in g:
        if start not in remaining:
            continue
        remaining.remove(start)
        region = [start]
        for x,y in region:
            for d,(dx,dy) in DIRECTIONS.items():
                pos = x+dx,y+dy
                if pos in remaining and (strong is None or (g[x,y],d,g[pos]) in strong):
                    remaining.remove(pos)
                    region.append(pos)
        if len(region)<2:
            continue
        left,top = map(min,zip(*region))
        mask = tuple(sorted((x-left,y-top,g[x,y]) for x,y in region))
        yield mask,[m["id"],left,top]


def windows(m, sizes):
    g = grid(m)
    for w,h in sizes:
        for y in range(m["height"]-h+1):
            for x in range(m["width"]-w+1):
                if g[x,y]<0:
                    continue
                mask = tuple((i,j,g[x+i,y+j]) for i in range(w) for j in range(h))
                values = {t for _,_,t in mask}
                if -1 not in values and len(values)>1:
                    yield mask,[m["id"],x,y]


def motifs(maps, rules):
    strong = {(r["tile"],r["direction"],r["neighbor"]) for r in rules
              if min(r["confidence"],r["reciprocal"]) >= .8 and r["support"]>=3}
    candidates = defaultdict(lambda: defaultdict(list))
    for m in maps:
        for method,graph in [("contact",None),("reciprocal",strong)]:
            for mask,ref in components(m,graph):
                candidates[mask][method].append(ref)
        for mask,ref in windows(m, [(1,2),(2,1),(2,2),(2,3),(3,2),(3,3),(4,4),
                                               (4,5),(5,4),(3,11),(6,2),(2,6)]):
            candidates[mask]["rectangle"].append(ref)
    result = []
    for mask, methods in candidates.items():
        refs = sorted(set(tuple(r) for rows in methods.values() for r in rows))
        if len(refs)<2:
            continue
        w = max(x for x,_,_ in mask)+1
        h = max(y for _,y,_ in mask)+1
        result.append(dict(mask=mask, width=w,height=h, occurrences=refs, support=len(refs),
                           methods={k:len(v) for k,v in methods.items()}, evidence="B",
                           transforms=["translate"]))
    result.sort(key=lambda r:(-len(r["mask"])*r["support"],r["mask"]))
    return result


def variants(objects, tiles):
    # Compare visible silhouettes and color transitions, invariant to palette
    # permutations. A similar edge field is weaker evidence than identity.
    def signature(p):
        return bytes((v!=0) + 2*(i%16!=0 and v!=p[i-1]) + 4*(i>=16 and v!=p[i-16])
                     for i,v in enumerate(p))
    features = [signature(p) for p in tiles]
    groups = defaultdict(list)
    for obj in objects:
        if 4<=len(obj["mask"])<=48:
            groups[tuple((x,y) for x,y,_ in obj["mask"])].append(obj)
    costs = {}
    for group in groups.values():
        for a,b in combinations(group,2):
            distance = silhouette = 0
            for (_,_,i),(_,_,j) in zip(a["mask"],b["mask"]):
                if (i,j) not in costs:
                    costs[i,j] = (sum(x!=y for x,y in zip(features[i],features[j]))/256,
                                  sum(bool(x)!=bool(y) for x,y in zip(tiles[i],tiles[j]))/256)
                distance += costs[i,j][0]
                silhouette += costs[i,j][1]
            error = distance / len(a["mask"])
            silhouette /= len(a["mask"])
            # Only compare alpha silhouettes on isolated, strongly bound masks.
            silhouettes = ("reciprocal" in a["methods"] and "reciprocal" in b["methods"]
                           and any(0 in tiles[t] for _,_,t in a["mask"]) and silhouette<=.08)
            if error <= .12 or silhouettes:
                yield dict(a=a["id"],b=b["id"],disagreement=round(error,5),silhouette=round(silhouette,5),evidence="F")


def assemblies(objects):
    for obj in objects:
        for axis in (1,2):
            lines = defaultdict(list)
            for ref in obj["occurrences"]:
                lines[ref[0],ref[3-axis]].append(ref)
            grouped = defaultdict(list)
            for refs in lines.values():
                refs.sort(key=lambda r:r[axis])
                for a,b in zip(refs,refs[1:]):
                    distance = b[axis]-a[axis]
                    if distance >= (obj["width"] if axis==1 else obj["height"]):
                        grouped[distance].append([a,b])
            total = sum(map(len,grouped.values()))
            for gap,examples in sorted(grouped.items()):
                if len(examples)>=3:
                    yield dict(object=obj["id"],axis="xy"[axis-1],step=gap,examples=examples,
                               confidence=round(len(examples)/total,5),trials=total,evidence="B",
                               exceptions=[r for k,v in grouped.items() if k!=gap for r in v][:6])


def discover(maps,banks):
    validate(maps)
    output = {}
    for bank, tiles in banks.items():
        observations = [m for m in maps if m["bank"]==bank]
        rules = list(relationships(adjacency(observations)))
        objects = motifs(observations,rules)
        missions = {m["id"]:m["mission"] for m in observations}
        for i,obj in enumerate(objects):
            obj["id"] = f"{bank}.{i+1}"
            obj["missions"] = len({missions[r[0]] for r in obj["occurrences"]})
        usage = Counter(t for m in observations for stack in m["cells"] for t in stack)
        output[bank] = dict(rules=rules,objects=objects,variants=list(variants(objects,tiles)),
                            assemblies=list(assemblies(objects)),
                            tiles=[dict(id=i,uses=usage[i],colors=len(set(p)),nonzero=sum(v!=0 for v in p))
                                   for i,p in enumerate(tiles)])
    return dict(version=1,banks=output)
