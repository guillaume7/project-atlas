"""Build or query an evidence graph from local spatial observations."""
import argparse
import json
from collections import Counter
from pathlib import Path


def build(objects):
    nodes = {o["id"]:o for o in objects}
    edges = []
    def link(a, predicate, b, grade="B", **props):
        if b not in nodes or nodes[a]["strip"] != nodes[b]["strip"]:
            raise ValueError(f"Unknown or cross-strip reference {a} -> {b}")
        edges.append(dict(source=a, relation=predicate, target=b, evidence=grade, **props))
    for a,o in nodes.items():
        for arm,b in o.get("links",{}).items():
            if b <= a or a not in nodes[b].get("links",{}).values():
                continue
            x,y=o["center"]
            u,v=nodes[b]["center"]
            link(a,"linkedByCentre",b,length=abs(x-u)+abs(y-v),arm=arm)
        for b in o.get("neighbors",[]):
            link(a,"borders",b)
        for b in o.get("buildings",[]):
            link(b,"partOf",a,"F")
        for r in o.get("routes",[]):
            link(r["building"],"tracedToPaving",a,"F",door=r["points"][0],steps=len(r["points"])-1)
    # Derive a second relation from the independently detected masks. A
    # single contact is geometric evidence only, not a right of access.
    for o in objects:
        if o["kind"]!="garden" or not o["complete"]:
            continue
        rim={(x+dx,y+dy) for x,y in o["mask"] for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))}
        rim.difference_update(map(tuple,o["mask"]))
        for t in objects:
            if t["strip"]==o["strip"] and t["kind"]=="terrace":
                n=len(rim.intersection(map(tuple,t["mask"])))
                if n:
                    link(o["id"],"touchesWalk",t["id"],contacts=n)
    junctions=Counter(o["name"] for o in objects if o["kind"]=="junction")
    links=[e for e in edges if e["relation"]=="linkedByCentre"]
    offsets=[]
    for e in links:
        a,b=nodes[e["source"]],nodes[e["target"]]
        if a["center"][1]==b["center"][1] and ("N" in a["arms"])!=("N" in b["arms"]):
            offsets.append(dict(span=e["length"],source=a["id"],target=b["id"]))
    return dict(nodes=nodes,edges=edges,offsets=offsets,summary=dict(junctions=junctions,
        lengths=sorted(e["length"] for e in links),
        greens=[o["id"] for o in objects if o["kind"]=="garden" and o["complete"]]))


def query(graph,start,hops=1,relations=None):
    seen={start}
    for _ in range(hops):
        new=set()
        for e in graph["edges"]:
            if relations and e["relation"] not in relations:
                continue
            pair={e["source"],e["target"]}
            if pair & seen:
                new.update(pair)
        seen.update(new)
    return dict(nodes=[{k:v for k,v in graph["nodes"][i].items()
                        if k in ("id","kind","name","strip","box","complete","rim","center")}
                       for i in sorted(seen)],
                edges=[e for e in graph["edges"] if {e["source"],e["target"]}<=seen
                       and (not relations or e["relation"] in relations)])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("start",nargs="?")
    p.add_argument("--hops",type=int,choices=range(5),default=2)
    p.add_argument("--relation",action="append")
    args=p.parse_args()
    graph=build(json.loads(Path(".local/spatial.json").read_text())["objects"])
    if args.start and args.start not in graph["nodes"]:
        p.error("Unknown observation ID")
    print(json.dumps(query(graph,args.start,args.hops,args.relation) if args.start else graph["summary"],indent=2))
