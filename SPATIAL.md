# Dogs of War spatial grammar

The most useful unit found so far is a **layered assembly**. Two town buildings have the same roof and six identical backing positions under their shopfronts. The visible faces over all six positions change. An exact image match would miss the common construction. A silhouette alone would miss the change.

This is an exploratory reading of 40 original strips across ten mission slots. [Run the inspector](README.md) to check the examples against the original art. The analysis uses the decoded banks and placements. It does not import the editor catalogue, collision data, generated maps or labels from another game. I use visual role names for selected tile families. Geometry, counts and associations are computed from the placements. The distinction matters when interpreting the tests.

## Buildings

[The detector](atlas/spatial.py) keeps ordered stacks, a footprint, roof and facade depths, possible doors, border contact and a reason for accepting or withholding closure. A roof ends at a visual boundary. Country and town facades begin with at least 75% role coverage per row. A bounded candidate needs two or more fully populated rows, observable vertical limits and either interior lateral limits or explicit terminal posts. Reed structures require four terminal corners. Tents use paired cap rows. These are inspection criteria. A cropped object can pass only with positive evidence of termination at the crop.

| Visual family | Candidates | Bounded |
|---|---:|---:|
| Country house | 14 | 5 |
| Slate roof | 2 | 1 |
| Town frontage | 10 | 2 |
| Reed structure | 7 | 4 |
| Tent | 10 | 8 |

* **Shared construction.** Compare strip 2.2 at (5,42) with 11.0 at (6,63). Both span 5 × 4. Ten uppermost symbols agree, all on the roof. Seven nonempty backing stacks agree. Six sit behind the changing 3 × 2 centre of the facade. The two examples support a possible interchangeable panel. They do not establish which other panels fit.
* **Abutting units.** In 7.2 at y = 17, three roof starts are three columns apart. Two bounded tents measure 3 × 3 and 3 × 4. The right edge cuts through the third. Flood fill alone joins them. At y = 55 another row contains two bounded units with different depths.
* **Closure and access.** Only eight of the 20 bounded candidates have recognised door markers. In 6.1 at (5,23) a visually bounded house has no such marker. Do not invent a doorway. The sample misses some complex roofs, landmarks and fragments with no surviving start cap.

All 13 pairs of bounded buildings with matching bank, extent and roof depth can be compared in the inspector. Blank backing layers earn no agreement credit.

## Gardens and plots

Keep three explanations separate. A planted patch can be surrounded by other surfaces, surrounded by a built wall with an opening, or visible only in part. Four-connected green regions require six cells, a planting marker and four boundary contacts. Country regions with recognisable headstones are excluded. Outside the strip is unknown. A ground change alone cannot seal a plot.

* In 9.1 the irregular region starting at (4,20) covers 132 cells. Its 60 perimeter contacts comprise 49 path edges, six deck edges and five building edges. Its enclosing rectangle would include parts of other objects.
* In 9.3 the region at (1,55) has 18 path, 15 deck and one wall contact. Adjacency alone does not assign that green to a particular house.
* In 1.1 at (3,51) four corners and intact sides delimit a 6 × 7 walled plot. Two missing wall cells at the top preserve an opening. The wall detector includes the rim in the footprint. Its area field counts only the 20 interior cells.

The other 104 green regions remain fragments. Within each region compare planting density beside a visible barrier with density at cells surrounded by green on all four sides. Among regions with both zones, margins exceed cores in 42 of 67 country cases and 15 of 24 town cases. Mean paired differences are +2.65 and +14.49 percentage points. Each region has equal weight. These are exploratory proxies, affected by cropping and by the choice of plant markers.

Town edge 106 has flower marker 201 immediately below it 98 times in 124 observations, and above it zero times. The lower rate is 20/44 in mission 4 and 78/80 in mission 11. This explains why a pooled pattern looks stronger than its predictive value across missions.

## Roads

Paired kerbs and an uninterrupted surface define a cross-section. Country roads also require the ordered shoulders and centre. Runs combine consecutive matching slices. The 32 country segments have interior widths 2, 3 and 4 with counts 5, 26 and 1. The 11 town segments have widths 3, 4, 5 and 9 with counts 2, 2, 5 and 2. These are widths in cells between kerbs. Twenty short or transverse spans are retained separately. Four components carry zebra markings.

A three-neighbour centre pixel alone produced 20 false branches on the wide straight in 1.0. Excluding solid 2 × 2 centres and separately recognising paired narrow shoulders yields 12 ordinary T candidates, two narrow Ts and one four-way crossing. The centre at (6,30) in 0.0 exposes four corner pairs. Two adjacent Ts at (2,29) and (3,29) in 6.1 model an offset junction. Ten links have reciprocal arms and continuous centre lines. Narrow mouths, bends and unseen continuations remain unresolved.

## Settlements

Three competing relations give different memberships. Keep them separately addressable.

1. **Aligned roofs.** Four groups have the same top row within a strip. The two tent rows touch. The other rows have gaps of five and six cells. This is weak evidence of a shared plan.
2. **Projected frontage.** From each exposed side cast cardinal rays up to three cells, stopping at recognised barriers, buildings and strip edges. Two path components meet multiple south frontages at distance three. Neither does at one or two. Of 19 bounded outlines with both full north and south windows in frame, nine see a surface south and seven north at distance three. A mandatory south path would reject many originals.
3. **Continuous deck and paving.** In the country bank, remove occupied cells and keep only exposed deck or paving. Search from paving through cardinal neighbours. A possible door needs deck directly to its south. Nine of 12 country door markers have a continuous trace to paving. Five surface groups touch a facade. Two link doors from different buildings. In 9.1 four doors are three steps from paving. In 9.3 three doors are two to three steps away. Each of these groups contains just one bounded building. The other buildings are fragments.

Use **Deck connections** to follow the pink traces and **Settlement candidates** to inspect the alternatives. The surfaces establish visual continuity. Walkability, property boundaries, village extent and geographic joins across strips remain unresolved. No complete settlement is certified.

## What transfers to another mission?

[The scoring code](atlas/relations.py) withholds one mission at a time, including all its sections. Each rule predicts the modal answer for a context within a bank. Ties take the smaller answer. Unseen contexts abstain. The baseline uses the training bank's modal answer for that task on exactly the covered trials. A trial records its source coordinate, votes, example references, predicted and actual answers.

| Target | Context | Eligible | Covered | Correct | Baseline correct |
|---|---|---:|---:|---:|---:|
| Second facade row cell | First facade cell above | 142 | 123 | 89 | 6 |
| Lower tile of a selected architectural module | Upper symbol across all placements | 66 | 50 | 47 | 12 |
| Outer kerb corner | Quadrant of detected branch | 32 | 32 | 32 | 8 |
| Flower below a town border | Border symbol 91, 106 or 107 | 367 | 367 | 231 | 235 |

**Whole rows are harder.** Score every position one row below the first facade row, even if the detector found only one row. Among 26 country and town candidates, 13 have predictions for every column. Seven rows are exact, versus two by repeating the upper row. None of those seven answers occurs as a whole target row in training. In the bounded subset just three of eight rows are fully covered and one is exact. The bounded subset uses the observed outline, so it is a retrospective diagnostic. The second row can also be the middle of a deeper facade.

These are conditional tests on an inspected corpus. Visual roles, inclusion rules and thresholds were chosen after looking at the originals. Mission separation applies to votes. Repeated motifs remain in the sample, neighbouring observations correlate, and only two missions supply junctions. No score here establishes segmentation precision or the quality of an unseen complete building. Independent outlines, held-out entire assemblies and larger geographic context remain the next tests. No new worlds are produced.

## Reproduce

After importing the supported disk in the sibling workbench, run from this repository's root with its Python environment active.

```sh
python -m atlas --build-only
cmp .local/spatial-summary.json atlas/spatial-summary.json
DOW_SOURCE=../amiga-assets-workbench/.local/library/dogs-of-war python -m unittest discover -s tests
```

The [versioned summary](atlas/spatial-summary.json) includes aggregates only. The detailed local evidence contains all masks, relations and trial records. Select any cell to open its stack and file offset in the microtile inspector. Coordinates use the [original display convention](DATASET.md).
