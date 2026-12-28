# First benchmark

[Per-mission counts](atlas/benchmark.json) · [Protocol](EXPERIMENTS.md) · [Reconstruction rules](GRAMMAR.md)

## Masked foreground identity

Of 10,082 eligible sites, 2,339 had a duplicate 3×3 neighborhood including the answer in training. The remaining 7,743 were pooled after withholding each complete mission in turn. Of these, 816 had an answer absent from the training interiors. In desert slots 5 and 7 alone this accounts for 562 misses that a closed vocabulary cannot avoid.

| Predictor | Correct | Accuracy |
|---|---:|---:|
| Bank frequency | 303 | 3.91% |
| Directional votes | 4,649 | 60.04% |
| Exact cross with vote fallback | 4,684 | 60.49% |
| Largest matching mask with cross fallback | 4,584 | 59.20% |

A matching mask fired on 3,909 cases and got 3,319 right (84.91%). On precisely those same cases Cross got 3,419 right (87.46%). Both systems have identical behavior elsewhere. The mask rule wins in two missions and loses in eight. Large overlapping rectangles can encode repeated texture and obscure a more informative small neighbor. Check this explanation by separating detections according to method, footprint and ambiguity before tuning another threshold.

## Dictionary size

| Bank | Contact | Reciprocal | Rectangles | Union | Directed rules | Spacing rules |
|---|---:|---:|---:|---:|---:|---:|
| Desert | 11 | 35 | 449 | 465 | 534 | 21 |
| Country | 10 | 108 | 2,414 | 2,501 | 1,536 | 401 |
| Town | 27 | 73 | 851 | 907 | 904 | 162 |

These are overlapping candidate types, including fragments and decorative repeats. Of 3,873 candidates, 1,543 occur across multiple missions. No precision estimate is available. The analysis is conditional on visible top tiles and known occupancy. Shared motifs and correlated nearby cells remain after deduplication. Use missions as the uncertainty unit. Ten missions and only two desert examples do not support strong statistical conclusions.

## Separate engineering checks

The direct 68000 reference and the port agreed for all 500 controlled dispatch steps, with 5,628 active actor observations. Lateral replay covered 384 ticks per crossing for slot 0. The continuous custom campaign completed ten missions with three lives remaining. The three seed-1 Frontier layouts reached all four beacons each. These validate the retained baseline only.

## Human assessment still to run

For each bank choose matched 12×12 crops by density and boundary proximity. Randomize source, treatment order and left/right position independently. Hide provenance, agent scores and seed. Collect forced preference plus a tie option, mark broken objects and rank frontage, continuity and repetition separately. Block analysis by rater and mission and publish disagreement. Reject exact copied crops before judging novelty. No human preference data have been collected.
