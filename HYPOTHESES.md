# Falsifiable hypotheses

These tests are exploratory. The visual probes were selected after seeing the corpus.

| Claim | Falsifier or decision rule | Evidence so far |
|---|---|---|
| Reciprocal adjacency isolates tightly bound parts despite touching clutter | On independently outlined instances, exact-mask recall fails to improve over connected components at fixed precision | Promising town vehicle example, no independent segmentation labels |
| Four-neighbor conjunction contributes material information | A gain below two percentage points over directional voting is too small to justify a strong claim | +0.45 points. Descriptive threshold chosen after inspection |
| Largest consistent mask should take precedence | Lower aggregate accuracy than Cross rejects this precedence | Rejected, 100 fewer correct predictions |
| Repetition interval depends on enclosing context | A boundary-aware model fails to beat bank-wide pitch frequencies when a complete row is hidden | Two visibly different country layouts. Untested |
| Blank bands reflect transition staging | Original camera traces show the bands persist as ordinary navigable terrain across transitions | Strong position dependence, runtime evidence pending |
| Local visual continuity predicts functional access | Permuting doors along visually legal walls leaves human judgments and access scores unchanged | Requires annotated entrances and route evidence |

Before running new comparisons, freeze the held-out unit, metric, exclusions and minimum effect. Reuse an independent dataset to confirm choices tuned on these ten missions.
