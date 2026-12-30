"""Private, rebuildable evidence index. Run python -m atlas.brain --help."""
import argparse
import json
import re
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile

from .inverse import infer, threshold_contexts
from .morphology import build, query

ROOT=Path(__file__).resolve().parents[1]
LOCAL=ROOT/".local"
SOURCE=ROOT.parent/"amiga-assets-workbench/.local/library/dogs-of-war"


def digest(value):
    return sha256(json.dumps(value,sort_keys=True).encode()).hexdigest()


def save(path,data):
    with NamedTemporaryFile("w",dir=path.parent,delete=False) as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
        f.write("\n")
    Path(f.name).replace(path)


def index(root,local):
    raw=json.loads((local/"spatial.json").read_text())
    graph=build(raw["objects"])
    docs={}
    for path in sorted(root.glob("*.md")):
        for i,chunk in enumerate(re.split(r"(?m)(?=^## )",path.read_text())):
            if chunk.strip():
                docs[f"{path.name}#{i}"]=chunk.strip()
    docs["ontology"]=json.dumps(json.loads((root/"atlas/ontology.json").read_text()))
    growth=infer(graph)
    source=local/"atlas.json"
    if source.exists():
        growth["thresholdContexts"]=threshold_contexts(json.loads(source.read_text())["maps"])
    return dict(graph=graph,research=docs,growth=growth)


def review(memory,local):
    stale=[]
    nodes=memory["graph"]["nodes"]
    for path in sorted((local/"notes").glob("*.json")):
        note=json.loads(path.read_text())
        if digest(nodes.get(note["id"]))!=note["snapshot"]:
            stale.append(path.name)
    return stale


def maintain(root=ROOT,local=LOCAL):
    memory=index(root,local)
    stale=review(memory,local)
    path=local/"memory.json"
    changed=not path.exists() or digest(json.loads(path.read_text()))!=digest(memory)
    if changed:
        save(path,memory)
    return dict(updated=changed,objects=len(memory["graph"]["nodes"]),
                sections=len(memory["research"]),stale_notes=stale)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    rebuild=sub.add_parser("maintain",help="Rebuild evidence and the index. Preserve local notes.")
    rebuild.add_argument("--source",type=Path,default=SOURCE)
    rebuild.add_argument("--index-only",action="store_true")
    sub.add_parser("dream",help="List competing hypotheses and stale notes without writing.")
    sub.add_parser("growth",help="Report inverse grammars and cross-mission trials.")
    sub.add_parser("find").add_argument("text")
    trace=sub.add_parser("trace")
    trace.add_argument("id")
    trace.add_argument("--hops",type=int,choices=range(5),default=2)
    note=sub.add_parser("note")
    note.add_argument("id")
    note.add_argument("text")
    args=parser.parse_args()
    if args.action=="maintain":
        if not args.index_only:
            from .dogs import build as recover
            recover(args.source,LOCAL)
        result=maintain()
    else:
        path=LOCAL/"memory.json"
        if not path.exists():
            parser.error("Run python -m atlas.brain maintain first.")
        memory=json.loads(path.read_text())
        graph=memory["graph"]
        if args.action in ("trace","note") and args.id not in graph["nodes"]:
            parser.error("Unknown observation ID")
        if args.action=="growth":
            result=memory["growth"]
        elif args.action=="trace":
            result=query(graph,args.id,args.hops)
        elif args.action=="note":
            item=dict(id=args.id,text=args.text,snapshot=digest(graph["nodes"][args.id]))
            folder=LOCAL/"notes"
            folder.mkdir(exist_ok=True)
            path=folder/(digest(item)+".json")
            save(path,item)
            result=dict(note=path.name)
        elif args.action=="dream":
            result=dict(stale_notes=review(memory,LOCAL),
                        alternatives=memory["growth"]["networks"],
                        review_widths=[f for f in memory["growth"]["folds"]
                                       if f["observed"]!=f["predicted"]])
        else:
            docs=dict(memory["research"])
            for i,n in graph["nodes"].items():
                docs[i]=f'{n["name"]} {n["kind"]} {n["strip"]} {n["box"]}'
            for path in sorted((LOCAL/"notes").glob("*.json")):
                n=json.loads(path.read_text())
                docs[path.name]=n["id"]+" "+n["text"]
            terms=args.text.lower().split()
            matches=[(sum(v.lower().count(t) for t in terms),k,v[:180])
                     for k,v in docs.items() if all(t in (k+" "+v).lower() for t in terms)]
            result=sorted(matches,reverse=True)[:12]
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
