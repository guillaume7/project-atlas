# Reproducible experiments

Run the [setup](README.md) and import Dogs of War. The ATLAS experiments are deterministic enumerations with no sampling. All dimensions below are microtiles. Generated worlds use Frontier seed 1 and live separately.

## Structure discovery

`python -m atlas --build-only` rebuilds the originals sheet, atlas, per-fold comparisons and aggregate benchmark. Each bank is independent. Measure three detectors over the same visible foreground.

* Contact takes four-connected occupied components.
* Reciprocal builds a graph on neighboring cells whose directional conditional frequencies are at least 0.8 both ways with at least three examples. Take connected components. Conditioning censors out-of-bounds directions and retains empty in-bounds neighbors.
* Rectangle counts fully occupied, nonconstant windows of sizes 1×2, 2×1, 2×2, 2×3, 3×2, 3×3, 4×4, 4×5, 5×4, 3×11, 6×2 and 2×6. The long vehicle probe influenced the size list. Treat this as a hand-chosen search space.

Canonicalize masks by translation. Keep at least two distinct anchors, allowing overlap. Compare equal footprints of 4–48 cells using the fraction of different pixel feature triples (nonzero, left change, up change). Accept disagreement ≤0.12. For reciprocal candidates also consider nonopaque silhouettes with occupancy disagreement ≤0.08. Feature comparisons restart at each microtile. The variant links are exploratory and do not enter the benchmark.

For each mask, sort anchors on a line and histogram nearest consecutive non-overlapping steps by axis. Report intervals supported by at least three pairs. This measures repeated spacing, without inferring an enclosing parcel.

## Reconstruction and comparison

```sh
python -m atlas.evaluate ../amiga-assets-workbench/.local/library/dogs-of-war
cmp atlas/benchmark.json .local/benchmark.json
```

The first command learns from scratch for each omitted slot. Only fully interior, occupied centers qualify. Reject a test case when its complete 3×3 top-symbol pattern occurs in a training strip from the same bank. This uses the truth solely for exclusion. The output retains hit, miss and mask witnesses locally. In the viewer, inspect training coordinates before interpreting a successful prediction.

The historical Frontier baseline is maintained in the workbench. Its generated layouts are excluded from ATLAS.
