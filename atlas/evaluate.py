"""Leave an entire mission out, including every one of its strips."""
from collections import Counter
import json
from pathlib import Path
import sys
from .dogs import load
from .grammar import Grammar, MaskGrammar, sites
from .learn import grid


def benchmark(maps):
    folds, comparisons = [], []
    total = Counter()
    for mission in sorted({m["mission"] for m in maps}):
        test = [m for m in maps if m["mission"]==mission]
        bank = test[0]["bank"]
        train = [m for m in maps if m["mission"]!=mission and m["bank"]==bank]
        grammar = Grammar(train)
        masks = MaskGrammar(train)
        counts = Counter()
        examples = {}
        for m in test:
            g = grid(m)
            for t,cross,ring,ref in sites(m):
                if t<0:
                    continue
                counts["eligible"]+=1
                if (t,ring) in grammar.patches:
                    counts["duplicate"]+=1
                    continue
                result = grammar.complete(cross)
                counts["tested"]+=1
                counts["seen_cross"]+=int(result["method"]=="cross")
                counts["unseen_tile"]+=int(t not in grammar.unigram)
                for k in ("frequency","adjacency","grammar"):
                    counts[k]+=int(t==result[k])
                match = masks.apply(g,*ref[1:])
                counts["covered"]+=int(bool(match))
                counts["mask_correct"]+=int(bool(match) and t==match["tile"])
                counts["hybrid"]+=int(t==(match["tile"] if match else result["grammar"]))
                if match and "mask" not in examples:
                    examples["mask"] = dict(ref=ref,actual=t,grammar=match["tile"],**match)
                outcome = "hit" if t==result["grammar"] else "miss"
                if outcome not in examples or (result["method"]=="cross" and not examples[outcome]["examples"]):
                    examples[outcome] = dict(ref=ref,actual=t,**result)
        comparisons.append(examples)
        total.update(counts)
        folds.append(dict(mission=mission,bank=bank,**counts))
    return dict(protocol="v1 / interior occupied top overlay / exclude exact 3x3 top-layer duplicates",
                folds=folds, total=dict(total)),comparisons


if __name__=="__main__":
    folder = Path(sys.argv[1])
    maps,_ = load(folder)
    folder = Path(".local")
    folder.mkdir(exist_ok=True)
    report,examples = benchmark(maps)
    for name,value in [("benchmark",report),("completions",examples)]:
        (folder / (name+".json")).write_text(json.dumps(value,indent=2)+"\n")
    print(json.dumps(report,indent=2))
