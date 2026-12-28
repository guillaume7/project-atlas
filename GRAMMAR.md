# Executable grammars

For the building, garden, road and settlement experiments see [Spatial grammar](SPATIAL.md) and [the prediction rules](atlas/relations.py). The single-cell comparison below remains the initial baseline.

## Single-cell grammar

The present task is to fill one known occupied foreground cell. The alphabet is the bank's top overlay IDs plus an empty sentinel of −1 for context. An unseen neighbor beyond the strip is unknown. A hidden tile is never consulted while matching candidates.

| Production | Conditions | Prediction |
|---|---|---|
| Frequency | One bank and at least one occupied training interior | Most frequent symbol |
| Adjacent | Observed neighbor at direction d | Sum counts for each center given d and neighbor, divided by that context's total plus 2. Use frequency when no votes exist |
| Cross | Ordered N, E, S, W tuple present | Most frequent training center for this tuple. Otherwise use Adjacent |
| Mask | A repeated 3–48 part shape matches every offset except the hole | Prefer most matched parts, then support, then smaller tile ID. Otherwise use Cross |

The implementation is [grammar.py](atlas/grammar.py). Context ties in the first three rules use first observation order. Rules return evidence, alternatives or votes. Edit these productions and rerun the benchmark before changing the default. The masking experiment found no reason to prioritize large shapes unconditionally.

## Run a query

After local import, run this from the repository root. Coordinates are zero based. The returned references point entirely outside slot 0.

```python
from pathlib import Path
from atlas.dogs import load
from atlas.grammar import MaskGrammar
from atlas.learn import grid

maps, _ = load(Path("../amiga-assets-workbench/.local/library/dogs-of-war"))
test = next(m for m in maps if m["id"] == "0.0")
train = [m for m in maps if m["bank"] == test["bank"] and m["mission"] != 0]
g = grid(test)
actual = g.pop((2, 21))
print(actual, MaskGrammar(train).apply(g, 2, 21))
```

This predicts 130 from a 20-part rectangle supported at 26 anchors. Smaller matches also offer 136 and 137. The viewer can show the witness tiles in the withheld panel. This query demonstrates reconstruction, not novel generation.

## Proposed parcel interface

Represent a boundary socket with its kind, local position, outward normal, width, layer and evidence. A candidate path entering a parcel must align with its neighbor and have a realizable sequence of original tile stacks. If no realization exists, revise the plan. A route to each door would be a designer condition until independently validated. Preserve competing alignments and record rejection causes. No such solver is currently enabled.
