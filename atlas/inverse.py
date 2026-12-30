"""Enumerate connected growth orders on observed junction components."""
from collections import Counter, defaultdict
from functools import lru_cache


def histories(graph):
    adj=defaultdict(set)
    for e in graph["edges"]:
        if e["relation"]=="linkedByCentre":
            a,b=e["source"],e["target"]
            adj[a].add(b)
            adj[b].add(a)
    remaining=set(adj)
    while remaining:
        ids=[min(remaining)]
        remaining.remove(ids[0])
        for a in ids:
            for b in sorted(adj[a]&remaining):
                ids.append(b)
                remaining.remove(b)
        full=(1<<len(ids))-1
        neighbors=[sum(1<<ids.index(b) for b in adj[a]) for a in ids]

        @lru_cache(None)
        def orders(mask):
            if mask==full:
                return 1
            return sum(orders(mask|(1<<i)) for i,n in enumerate(neighbors)
                       if not mask&(1<<i) and mask&n)

        roots={a:orders(1<<i) for i,a in enumerate(ids)}
        yield dict(nodes=ids,roots=roots,orders=sum(roots.values()),
                   centers=[graph["nodes"][a]["center"] for a in ids])


def infer(graph):
    nodes=graph["nodes"].values()
    roads=[o for o in nodes if o["bank"]==3 and o["kind"]=="road"]
    frontages=[]
    for o in nodes:
        if o["kind"]!="terrace" or not o["routes"]:
            continue
        doors=defaultdict(list)
        for r in o["routes"]:
            doors[r["building"]].append(len(r["points"])-1)
        # Compress cardinal runs without losing the turn around a corner.
        bearings=[]
        for r in o["routes"]:
            run=[]
            for (x,y),(u,v) in zip(r["points"],r["points"][1:]):
                heading={(1,0):"E",(-1,0):"W",(0,1):"S",(0,-1):"N"}[u-x,v-y]
                if not run or heading!=run[-1]:
                    run.append(heading)
            bearings.append(dict(building=r["building"],directions="".join(run)))
        frontages.append(dict(surface=o["id"],approaches=dict(doors),
                              shared=len(doors)>1,bearings=bearings))
    # Test the most frequent cross-section on entirely different missions.
    folds=[]
    for r in roads:
        train=Counter(t["width"] for t in roads
                      if t["mission"]!=r["mission"] and t["axis"]==r["axis"])
        winners=[k for k,v in train.items() if v==max(train.values())]
        folds.append(dict(source=r["id"],observed=r["width"],
                          predicted=winners[0] if len(winners)==1 else None))
    return dict(networks=list(histories(graph)),frontages=frontages,catchments=catchments(nodes),
                streets=[dict(source=r["id"],axis=r["axis"],width=r["width"]) for r in roads],
                folds=folds)


def catchments(objects):
    """Compare two candidate anchors over observable shared walk surfaces."""
    results=[]
    for o in objects:
        if o["kind"]!="terrace" or o["doorFrontages"]!=2:
            continue
        anchors=defaultdict(set)
        for route in o["routes"]:
            anchors[route["building"]].add(tuple(route["points"][1]))
        mask=set(map(tuple,o["mask"]))
        def distances(starts):
            queue=sorted(starts)
            d=dict.fromkeys(queue,0)
            for x,y in queue:
                for p in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if p in mask and p not in d:
                        d[p]=d[x,y]+1
                        queue.append(p)
            return d
        a,b=anchors.values()
        da,db=distances(a),distances(b)
        if not (set(da)==set(db)==mask):
            raise ValueError("Disconnected walk surface")
        def direct(p,group):
            return min(abs(p[0]-x)+abs(p[1]-y) for x,y in group)
        votes=Counter()
        changes=[]
        for p in sorted(mask):
            walk=da[p]-db[p]
            line=direct(p,a)-direct(p,b)
            votes["first" if walk<0 else "second" if walk>0 else "tie"]+=1
            if (walk>0)-(walk<0)!=(line>0)-(line<0):
                changes.append(dict(cell=p,direct=line,walk=walk))
        results.append(dict(surface=o["id"],anchors=list(anchors),area=len(mask),
                            distance=min(da[p] for p in b),
                            direct=min(direct(p,a) for p in b),votes=dict(votes),
                            changed=len(changes),reversed=sum(c["direct"]*c["walk"]<0 for c in changes),
                            examples=changes[:3]))
    return results


def threshold_contexts(maps):
    """Scan raw top layers independently of the south-facing building detector."""
    rows=[]
    for strip in maps:
        markers={2:{21,22,49},3:{53,55}}.get(strip["bank"])
        if not markers:
            continue
        width=strip["width"]
        top=[s[-1] if s else None for s in strip["cells"]]
        for i,tile in enumerate(top):
            if tile not in markers or not 0<i%width<width-1 or not width<=i<len(top)-width:
                continue
            rows.append(dict(strip=strip["id"],bank=strip["bank"],tile=tile,
                             x=i%width,y=i//width,north=top[i-width],south=top[i+width],
                             west=top[i-1],east=top[i+1]))
    return rows
