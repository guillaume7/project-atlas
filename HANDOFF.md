# Next investigation

Begin with [the protocol](EXPERIMENTS.md) and [the negative result](EVALUATION.md). Rebuild from a local disk and verify the aggregate report. The generated originals, mask dictionary, rules, examples and optional Frontier gallery are intentionally absent in a clean clone.

1. Audit transition geometry at stage offsets 0x651a, 0x1bc6 and 0x864c against original camera captures. Record the visible rectangle and active stream per frame. Resolve the 14–16 empty-row band before joining strips or measuring land-use density.
2. Collect independent outlines for cars, walls, trees, roofs and headstones. Allow partial masks on censored edges. Match predictions to annotations one-to-one and report precision, recall and intersection over union by mission. Include contact, reciprocal and rectangle baselines.
3. Investigate the 100 net errors from unconditional mask precedence. Freeze an ambiguity policy on training missions only. Withhold complete objects and measure both exact completion and abstention. Compare with simple adjacency at matched coverage.
4. Test typed spacing in the two burial layouts. Hide an entire row and compare pitch-only prediction against a model conditioned on path and boundary evidence. Reject a rule that requires a test-only label.
5. Attempt a single strict parcel only after the above checks. Log every tile source, mask choice, counterexample and rejected connector. Measure reused rectangles, compare against a withheld parcel and run a blinded assessment before integrating gameplay.

The [portable skill](skills/tile-atlas/SKILL.md) describes the evidence protocol. Keep this repository independent of the legacy workbench and add no local media to Git.
