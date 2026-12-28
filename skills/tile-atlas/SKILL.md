---
name: tile-atlas
description: Infer and test spatial grammars from a supplied microtileset and original human-authored tile maps. Use for inverse procedural modeling, object segmentation, boundary audits and held-out reconstruction. Exclude routine map painting and gameplay debugging.
---

# Tile atlas

Start with two evidence sources, original tile pixels and original authored layouts. Keep generated maps and designer annotations in separate collections. Never treat a previous editor's object names as labels for unsupervised discovery.

1. Audit the coordinate transform using a rendered landmark and a source record. Preserve orientation, palette or bank, layer order, pointer, offset and revision. If two fragments meet only in storage, censor the edge. Look for scrolling margins and reused regions before fitting.
2. Store each observation with an ID, parent mission or authoring unit, width, height, bank and row-major stacks. Indicate the role of the ground layer. Inspect opaque and transparent parts separately. Mark incomplete objects at the crop boundary.
3. Compare contact components, recurring relative offsets and exact masks. Count a neighbor only if its position is observable. Preserve multiple masks on the same cell. Test palette-insensitive visual continuity as independent variant evidence. Do not rotate art without orientation evidence.
4. For each mask preserve translation anchors, distinct mission support and competing explanations. Measure conditional alignment, spacing and enclosure. Separate observed facts, statistical relations, human visual labels, general priors, designer choices and speculative interpretations. An established adjacency is not a functional requirement.
5. Freeze whole-mission folds before learning. Refit the dictionary in every fold. Report duplicate exclusions, unseen symbols, predictions, abstentions, support and counterexamples. Compare on the same eligible cases. Never extrapolate conditional accuracy on easy cases to overall quality.
6. Before synthesis, inspect at least one failure at microtile, whole-object and neighborhood scales. Check interface feasibility against the actual tile vocabulary. For generated candidates retain a source record per cell, copied-region measurements and rejection reasons. Evaluate human preference and gameplay separately.

In Project ATLAS run `python -m atlas --build-only` after import, then `python -m atlas.evaluate ../amiga-assets-workbench/.local/library/dogs-of-war`. Compare the aggregate output with the versioned benchmark. Use the ATLAS viewer to inspect original stacks, alternate masks, supporting occurrences and held-out misses. In another project adapt the observation reader and split unit before transferring any experiment. Treat numeric thresholds as dataset-specific.
