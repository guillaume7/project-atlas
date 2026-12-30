# Urban morphology · study 04

## Reproduce the evidence

Build the ATLAS bundle using the README. From the repository root run

    python3 -m atlas.morphology
    python3 -m atlas.morphology 9.1:6 --hops 2 --relation touchesWalk --relation tracedToPaving
    python3 -m atlas.morphology 6.1:24 --relation linkedByCentre

The first command reports the corpus. The second follows a green to two
circulation surfaces and back to the possible doors they serve. The third
inspects a staggered pair of T junctions. The [viewer](http://127.0.0.1:8138/?object=9.1:6)
links the same observations. Hop traversal accepts either direction but
the JSON retains edge direction. A centre link is stored once. Observation
IDs are local to a detector revision. Preserve strip and box with the ID.

## Observations and limits

Of 15 detected junctions, 12 are ordinary Ts, two are narrow Ts and one
is a crossroads. The ten reciprocal links measure 1, 4, 5, 6, 7, 9, 9,
11, 11 and 33 tiles. The three horizontal offsets between opposing Ts
are all from strip 6.1. Narrow crops and a detector favoring kerbed
roads make these poor estimates of citywide frequencies.

The only three complete garden candidates are not interchangeable.

| Source | Area in tiles | Boundary evidence |
|---|---:|---|
| 1.1:2 | 20 | A walled plot with two opening cells |
| 9.1:6 | 132 | 49 path contacts, 5 building contacts and 6 deck contacts |
| 9.3:11 | 16 | 18 path contacts, 15 deck contacts and 1 wall contact |

The last two are plausible shared spaces. A contact alone establishes
neither ownership nor public access. The rim counts measure contact edges.
The graph separately counts unique neighboring circulation cells. In 9.1,
39 of these belong to surface 14 and 13 to surface 15. Surface 15 connects
four possible doors on two facades. This is stronger evidence for a shared
approach than roof alignment. It cannot determine a legal parcel boundary.

## Design experiment

Frontier takes measured offsets with their source IDs in a new local
ATLAS stamp. Older stamps use the three observed distances as defaults.
The widths, phasing, side of the green, use of greenery as common land
and the transfer from kerbed roads to paths are design choices. The two
paths to the map edges stop at the cross lanes and resume off axis at the
cemetery. The larger flank gets a planted common bounded by paths. Side
streets take frontages from the remaining land. Rebuild the same stamp
and seed at successive growth stages for a controlled comparison.

1. Establish the green, cemetery and first frontages.
2. Extend the side streets and subdivide their frontages.
3. Add a southern residential lane where space permits and plant the margins.

Original maps are snapshots. This is a plausible order of construction,
not recovered chronology. The central loop is still rectangular and the
trees use regular planting intervals. The generator does not yet test
alternate historical explanations or infer lot ownership.

Run node tests/example.mjs 7 to create the private residential campaign.
Run node tests/neighborhoods.mjs for 288 stamps × 4 seeds × 3 stages.
All 3,456 runs finished with three lives. These are related scenarios.
Their completion demonstrates navigability, not human aesthetic preference.

## Assistant workflow

The project memory comprises methods and observations in Markdown,
the versioned ontology and the locally rebuilt evidence graph. The
tile-atlas skill guides interpretation. The CLI retrieves observations
and the browser visualizes them. No embedding service, external memory
store or automatic ingestion into a personal vault is required.
