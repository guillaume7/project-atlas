---
name: tile-atlas
description: Infer and test spatial grammars from a supplied microtileset and original human-authored tile maps. Use for inverse procedural modeling, object segmentation, boundary audits held-out reconstruction, inverse planning and maintaining the local ATLAS evidence index. Exclude routine map painting and gameplay debugging.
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

## Inspect spatial evidence before synthesis

Run the [spatial protocol](../../SPATIAL.md). Check each of these comparisons using only locally recovered originals.

* For a bounded building, align equal extents by roof depth. Score agreement on visible symbols and nonempty backing layers separately. Keep abutting caps and missing terminal posts as controls.
* For a planted region, count contacts by material, unknown edges and openings. Compare planting at the margin and in the core within the same region.
* For a road, check ordered shoulders, parallel kerbs and changes of width. A thick straight centre can produce false branches. Withhold outer corners and compare predictions by quadrant.
* For a settlement, retain alternative membership by alignment, proximity and continuous exposed surfaces. Trace the visible steps from possible doors. Report how membership changes as the distance cutoff changes.
* Report exact rows separately for bounded examples and fragments. Flag visual role selection on the evaluation corpus. The present experiments give no basis for asserting movement, district completion or a general world generator.

## Investigate urban morphology

Read [the morphology study](../../MORPHOLOGY.md). From the repository root run
`python3 -m atlas.morphology` after rebuilding the local evidence. Follow
a candidate green with `python3 -m atlas.morphology 9.1:6 --hops 2 --relation touchesWalk --relation tracedToPaving`.
Keep the source IDs and boxes. Distinguish shared paving from ownership,
contact edges from adjacent cells and static layouts from proposed growth.
Use the spatial inspector to check each inference. Test design changes
on generated layouts separately with `node tests/neighborhoods.mjs`.

## Maintain local ATLAS memory

Read [inverse planning](../../INVERSE.md). Use only the local CLI from
the project root. After a new import or detector change run
`python3 -m atlas.brain maintain`. For documentation-only updates use
`python3 -m atlas.brain maintain --index-only`. Use `find "terms"` for
lexical recall, `trace ID --hops 2` for evidence, `growth` for competing
derivations and `note ID "text"` for a private hypothesis. Run `dream`
before carrying a claim across revisions. It reports stale notes and
counterexamples without editing them. Validate the original strip, box
and stack before accepting a relationship. Keep notes private, separate
from generated indexes. Do not equate growth counts with probabilities.

For competing centers, compare direct and walk-constrained catchments
in `growth`. Check the door anchors, ties and censored edges before
interpreting the result. Run `node tests/history.mjs 100` for the
three-era comparison. Keep simulated demand separate from source evidence.
