# Cemetery study 01 — spacing and access

Run ATLAS as described in the README and open the [parcel viewer](http://127.0.0.1:8138/cemetery.html).
The original prompt is archived in [RESEARCH_PROMPT.md](RESEARCH_PROMPT.md).
Its paths describe an earlier workspace. Use the sibling checkout and library in the README.

## What survives in the strips

The visual interpretation is a headstone. The detector requires country overlay 116 immediately above 117 in the same column, including buried layers. The original source bank is numbered 2, the corresponding Frontier index is 1. Group consecutive rows with identical anchor columns and a vertical gap of at most six tiles. Treat cut edges as unknown. Do not join strips.

| Strip | Anchor rows | Columns | Pairs | Horizontal path rows |
|---|---|---|---:|---|
| 1.0 | 40, 42, 44, 46 | 9, 11 | 8 | none |
| 9.0 | 49, 53, 58 | 2, 5, 8, 11 | 12 | 51, 55, 60 |
| 9.0 | 63, 65, 67 | 0, 2, 4, 6 | 12 | none |

Horizontal paths require overlay 185 in at least half the strip width. The open layout has a crossing exactly two rows below each anchor. The dense examples repeat at two-tile intervals in each direction. These observations cannot establish the full cemetery boundaries.

## Reconstruction result

Given an identified patch and two flanking anchor rows, predict the integer row between them, rounding down. The comparison uses the unique surviving cross path minus two tiles when it fits between the flanking headstones, otherwise falling back to the midpoint. Both scored 4/4. The path rule applied just once. The result is descriptive. Patch membership and the existence of one intervening row were supplied, and the path offset was observed in the same strip. No independent predictive advantage has been established.

Next, mask complete plots before segmentation. Compare predicted anchor sets and abstentions against independently marked plots, including negative examples of paths without graves. More examples are necessary to test transfer of the open layout.

## From observation to a design tool

The generator measures horizontal mode and lower median vertical gap by path context. The lower median selects four for the observed four and five tile gaps. A central axis, bilateral lots, wall openings, flower placements and regular aisles are authored hypotheses. Corner parts are taken from the country wall vocabulary. All terrain uses original tile indices. There are 48 combinations of two layouts, two to five rows, one to three plots per side and one or two gates.

Download a stamp, then use Import in The Orchard. The workbench checks the parcel footprint, objectives, patrol points, clear ground outside gates and gate reachability. Imported parcels replace terrain inside their rectangle. Inspect the preview for roads and structures before clicking. A usable connection does not imply a visually appropriate street entrance. Undo restores the previous map.

Run the suite with the real local bank from the ATLAS root.

    DOW_SOURCE=../amiga-assets-workbench/.local/library/dogs-of-war python3 -m unittest discover -s tests

With both local servers running and Playwright installed, run the round-trip check.

    python3 tests/inspect_cemetery.py

All maps, renderings and generated stamp payloads stay local. The stamp format is a JSON object with format atlas-parcel-v1, a country bank index, name, w, h, row-major cells and local gate coordinates in ports. Each stack starts with one ground index 210–257 and optional overlays 0–209. The format currently supports north and south gates.

## Study 02 — stepped boundaries and residential frontage

The initial 48 layouts now support a west wing, east wing or no extension,
with and without an adjoining residential street. This makes 288 variants.
An empty stack means preserve the underlying terrain in the recessed corner.
The garden wing uses a country tree from 1.0 at (2,40) and directional wall
corners. The shape and planting are design hypotheses.

Country overlay 22 occurs at five thresholds. At 1.2 (7,20), 9.1 (6,56)
and (8,56), and 9.3 (4,23), tile 185 or 186 appears three rows south.
At 1.0 (1,59) the third row instead contains 45. Two observations share
a facade. This tiny descriptive sample motivates a suggested setback, not
a universal rule. The viewer shows all five original crops. The stamp uses
a cottage from 1.2 and a two-row apron based on 9.1.

In Frontier import the stamp on The Orchard. Fit to street searches for
straight north/south approaches to paving within ten tiles, checks mission
access, avoids partial overlaps with registered buildings and ranks the
remaining locations by displaced paving, obstacles, buildings, approach
length and distance to houses. Inspect the preview. It can replace whole
buildings, remove stretches of road or affect unregistered objects. It
does not reroute displaced streets. Cancel leaves the map untouched.

Build new neighborhood replaces the current map in memory and can be
undone. The outer loop fits around the parcel with paths extending from
its gates. Repeated street bays mix cottages, shortened paired facades
from 9.1, planting courts and orchard rows. This is a regular authored
block layout. Its geometry is not evidence about the original towns.
The Frontier trial uses eight guards and four beacons on the perimeter.

Run node tests/neighborhoods.mjs from ATLAS after both local builds.
The 288 variants completed with all three lives. The Python corpus test
separately checks access to headstones, gates and doorsteps. Autopilot
success alone says nothing about inner access or aesthetic quality.

## Study 03 — facade width and shared approaches

Open the frontage selector in the cemetery study. Gold outlines the
detected building, and white traces show exposed walks to paving.
The six bounded country buildings span 4, 5, 6, 6, 7 and 7 squares.
Two have no recognized doorway. Width is a building measurement, not a
property measurement. Cropped facades do not set width limits.

The earlier five-door sample counted tile 22 alone. The broader spatial
detector considers 21, 22 and 49 in detected facades. Nine of twelve
possible doors lead across an exposed deck to paving. Two walks measure
two steps, six measure three steps and one bends over five steps.
The walks in 9.1 and 9.3 each include a connected surface serving doors
on two different structures. A common approach does not establish common
ownership or a party wall. A strict horizontal wall test requiring a visible
corner at each end and only tile 45 between finds one six-square span
at 1.1 (3,57). It excludes interrupted, cropped and other wall types.

Frontier samples intact facades from 1.2, 9.0, 9.1 and 9.3. Width and
threshold placement follow their source. Shifting the block, changing
side-street spacing, leaving gaps between houses, and ending a divider
at a common apron are procedural choices. The cemetery loop remains
orthogonal. Choose a Seed under World generation, then Build new
neighborhood with the imported parcel selected. Generate is the separate
general-purpose world generator.

Run these from the ATLAS root after both projects have local data.

    node tests/example.mjs 7
    node tests/neighborhoods.mjs

The first command writes a private three-mission bundle to
`.local/residential-campaign.json`. The second checks all 288 parcels at
seeds 1, 7, 23 and 61. All 1,152 missions finished with three lives.
The test also checks the approach tile of each sampled residential door.
The seed sweep reuses the same evidence and is a gameplay regression
test, not independent architectural validation.
