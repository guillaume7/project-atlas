# Inverse planning and local memory

## Using the skill

From the ATLAS root, run these commands with the project Python environment.
The first command reads the sibling workbench’s local Dogs of War import.
No server, model API, scheduler or database is needed.

    python3 -m atlas.brain maintain
    python3 -m atlas.brain find "enclosed green"
    python3 -m atlas.brain trace 9.1:6 --hops 2
    python3 -m atlas.brain growth
    python3 -m atlas.brain note 9.1:6 "Compare the deck with the open edge of 9.3:11"
    python3 -m atlas.brain dream

Use maintain --source PATH for a different supported import. After a
documentation change, maintain --index-only uses the last decoded bundle.
The disposable index is .local/memory.json. Only original observations
enter the spatial graph. The text index searches local Markdown sections,
ontology text, object names and notes by lexical terms. A match in a
document is context, not a new empirical observation.

Notes live separately in .local/notes. Repeating the same observation,
text and snapshot addresses the same file. Review compares the original
observation with its stored digest. If it changed or disappeared, compare
the strip and bounds before transferring the claim. Dream is read-only.
It lists stale notes, alternate growth orders, errors and abstentions. It
does not merge notes, decide which hypothesis is true or schedule itself.

## Inverting the road graph

Start with reciprocal centre-line links only. Remove one junction at a time
provided the remainder stays connected. Equivalently, choose a seed and add
one adjacent junction at a time. Dynamic programming counts distinct vertex
orders over connected subsets. A valid order is a possible derivation under
this grammar. The actual construction date, travel direction, first settlement
and relative probability of those alternatives are unknown. Numbers of
orders are combinatorial counts. Unlinked junctions do not participate.

| Original component | Junctions | Connected orders | Orders by possible root along the chain |
|---|---:|---:|---|
| 0.0 | 3 | 4 | 1, 2, 1 |
| 6.1 upper | 6 | 32 | 1, 5, 10, 10, 5, 1 |
| 6.1 lower | 4 | 8 | 1, 3, 3, 1 |

All three linked components are chains. The horizontal offsets of one
and four tiles appear on the same upper chain. The lower chain uses five
tiles. Frontier can now select offsets from one component in spatial order
and reuse compatible longitudinal gaps. The horizontal arms, common,
frontages, orchard infill and their sequence remain authored proposals.
Only the two offset-bearing examples can inform this particular placement.

For the town bank we tested prediction of carriageway width by the unique
mode on the same axis, excluding the entire target mission. Four correct
and four incorrect predictions, with three ties withheld, give 4/8 accuracy
at 8/11 coverage. The nine-cell examples in 11.1 are both missed. That is
weak evidence for predicting geometry from axis alone. The new market town
uses a four-wide spine and crossing from 3.1, five- and three-wide profiles
from 2.2, and alternating frontages including the 2.2 and 11.0 panels.
No original town chronology is assumed.

## Try the generator

Use a fresh country stamp for network metadata. Older stamps still work
with their original offset fallback. In Frontier select Last Tram and
choose a growth phase beside Build market town. Undo restores the previous
world. The market, secondary shopping streets and terminal form a designed
sequence. The town uses the existing bank's tile indices throughout.

    node tests/example.mjs 7
    python3 -m atlas.preview
    node tests/towns.mjs
    node tests/neighborhoods.mjs

The campaign is .local/urban-campaign.json. The two tile-only previews
omit gameplay overlays. The town suite covers 100 seeds and three phases.
The village suite covers 288 parcels, four seeds and three phases. They
are related variations, not thousands of independent training examples.

## Competing destinations · study 05

Run `python3 -m atlas.brain maintain --index-only` and inspect the
catchments field of `python3 -m atlas.brain growth`. Start from the first
exposed walk cell of each traced doorway, merging doors on the same
building. For each visible walk cell, compare nearest frontage by Manhattan
distance with nearest frontage by four-connected walk distance. Ties are
a separate outcome. No movement across unknown strip boundaries is allowed.

| Surface | Cells | Direct / walk between closest approaches | Changes including ties | Strict reversals |
|---|---:|---:|---:|---:|
| 9.1:15 | 142 | 16 / 24 | 5 | 4 |
| 9.3:18 | 173 | 40 / 50 | 7 | 3 |

At (9,47) in 9.1 the first building is four cells nearer by direct
distance but six farther along the visible walk. Inspect the graph before
assuming a rectangular catchment. These two examples share a mission.
They show geometric detours, not actual traffic counts or historical demand.

### Frontier experiment

Use [country](http://127.0.0.1:8001/frontier.html?map=orchard&seed=1&era=3)
or [town](http://127.0.0.1:8001/frontier.html?map=town&seed=1&era=3).
Choose an era and Grow settlement. With Routes and parcels enabled, compare
the four color-coded centers, parcel boundaries, trip paths and R markers.
A rebuild replaces the selected map in memory. Undo restores the previous
map. The overlay records the original simulation, not subsequent manual edits.

Four authored destinations and two edge connections exchange nine batches
of trips. The routing heuristic charges for terrain and turns, discounts
existing routes and widens busy corridors. This is a fixed trip order with
a local turn preference, not an optimal traffic assignment. The initial
street network is held constant across eras. More distant frontages can
join it through short paths during infill. Four travel-cost fields compete
with changing center weights. Gardens expand in rounds until meeting
another claim, a street or a terrain limit. Future building space is
reserved before planting so the same seed is comparable across eras.
Redevelopment exchanges compatible facade panels near the second center.
Where no second panel fits, the frontage apron alone is rebuilt. This is
a designed counterfactual, not a reconstruction of past events.

Run `node tests/history.mjs 100` then
`python3 -c 'from atlas.preview import render; render(name="history",prefix="history")'`.
The private campaign is .local/history.json. The 600 runs across two
terrain banks and three eras all finished with three lives. All 200 final
layouts had at least one nonrectangular plot. Infill occurred in 100
villages and 99 towns. Five villages had apron-only redevelopment.
The browser test is tests/inspect_history.py. These checks cover gameplay
and geometry, not aesthetic preference.

## Frontage and street evolution

Run `python3 -m atlas.brain maintain --index-only` then `python3 -m atlas.brain growth`.
The frontages report compresses consecutive identical steps. Eight of nine
traced approaches go straight south. At 1.2:5 the route runs SENE.
The detector starts below the door, so the first direction is a sampling
constraint. Surfaces 9.1:15 and 9.3:18 each link two buildings. Shared
circulation alone cannot establish ownership, enclosure or chronology.

The growth report also includes thresholdContexts, an independent scan of
visible tile stacks with four in-bounds neighbors. Thirteen rural candidates
have 118, 119 or 120 immediately north. Five urban ones have 65 or 66.
Frontier uses this pairing to assemble side entrances with upright doors.
The side elevations are generated interpretations. The original roof
projection remains fixed. No rotation of source images is required.

Five initial journeys link four centers to the exits. In each subsequent era
occupied estates bid for new connections. Frontage pairs can initiate a
shortcut. Earlier gardens, approaches and courts block new routes and
widening. Streets can reuse existing routes. A bid for a link does not
guarantee new pavement. Title changes reflect travel cost, center influence
and access to new routes. Each owner is a center, not a simulated household.

Under Routes and parcels, arrows indicate exits, gold indicates trade,
turquoise indicates shared courts, ↔ indicates changed title and R indicates
rebuilding. Commercial conversion uses traffic less twice the approach length,
with thresholds of ten at infill and eight at redevelopment. All dates,
ownership rules and thresholds are design hypotheses.

Run `node tests/history.mjs 100` to replay the campaign checks and write
private seed-one snapshots under .local.
