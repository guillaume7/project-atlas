# PROJECT ATLAS

## Mission

Investigate, design, implement and experimentally validate a general-purpose
system capable of learning the visual, architectural, spatial, semantic
and functional design language of human-authored tile-based game worlds.

The system must infer reusable hierarchical structures and generative
rules from two primary sources of evidence:

1. A finite collection of original graphical micro-tiles.
2. A finite collection of original human-designed game levels composed
   from those tiles.

The ultimate objective is to generate entirely new worlds that exhibit
the artistic coherence, spatial intelligence, architectural credibility,
functional relationships and aesthetic quality of the original
human-designed examples.

The project should be applicable beyond any individual game.

The initial experimental case study is the Amiga game Dogs of War,
using the existing locally recovered assets and decoded original levels.

Treat this as a serious research and engineering project in inverse
procedural modelling, computational architecture, spatial intelligence
and hierarchical procedural content generation.

Do not rush toward implementing another random map generator.

The quality of the inferred design language is the central research
objective.


# 1. Background and motivation

An existing procedural generator has demonstrated that it can:

- Identify individual graphical tiles.
- Recover some multi-tile objects.
- Copy larger regions from original maps.
- Generate connected road networks.
- Place buildings and vegetation.
- Produce navigable game worlds.
- Complete generated missions using an autonomous player.

However, the resulting worlds exhibit weaknesses that are immediately
recognizable to a human observer.

Examples include:

- Roads with implausible geometry.
- Buildings placed without meaningful frontage.
- Repetitive houses without architectural variation.
- Gardens without coherent boundaries.
- Arbitrarily positioned walls and fences.
- Disconnected or poorly articulated pavements.
- Road intersections lacking believable construction details.
- Vegetation without landscaping logic.
- Large structures that appear pasted into unrelated surroundings.
- Functional objects positioned outside their intended context.
- Settlements lacking a recognizable organizing principle.

The existing system demonstrates that geometric connectivity and
successful gameplay are insufficient measures of world quality.

We want to discover and reproduce the implicit spatial intelligence
of the original human level designers.


# 2. Fundamental research questions

Investigate the following questions.

## 2.1 Structural discovery

Given only micro-tiles and their arrangements in example maps:

- How can we discover which tiles belong to the same physical object?
- How can we reconstruct objects spanning multiple tile families?
- How can we distinguish complete objects from fragments?
- How can we recognize multiple adjacent instances of the same object?
- How can we detect variants of an architectural object?
- How can we reconstruct partially occluded objects?
- How can we identify structural boundaries?
- How can we identify repeated motifs with local variation?
- How can we distinguish structural elements from decorative details?
- How can we infer different valid scales of decomposition?

Investigate both exact and approximate recurring patterns.

Preserve alternative interpretations when the evidence is ambiguous.

## 2.2 Semantic discovery

How can the system infer that a particular arrangement represents:

- A building.
- A wall.
- A tree.
- A parked car.
- A road.
- A pavement.
- A cemetery.
- A garden.
- A residential plot.
- An industrial compound.
- A village.
- A commercial street.

Investigate the complementary roles of visual appearance,
neighboring tiles, recurrence, spatial context, geometry,
connectivity and functional affordances.

Distinguish semantic labels inferred using general visual knowledge
from relationships discovered statistically in the supplied levels.

## 2.3 Hierarchical discovery

How can lower-level structures be recursively assembled into
higher-level structures?

Investigate a hierarchy covering:

L0. Pixels and visual features.
L1. Atomic graphical tiles.
L2. Physical objects.
L3. Object assemblies.
L4. Architectural parcels and compounds.
L5. Districts and neighborhoods.
L6. Settlements and landscapes.
L7. Complete worlds.

Determine whether a strict hierarchy is sufficient or whether
overlapping, multi-parent and cross-scale relationships require
a richer representation.

For example, a wall may simultaneously belong to a residential
property, a street frontage and a shared boundary between parcels.

## 2.4 Spatial grammar discovery

How can the system infer the implicit rules explaining why objects
occupy their particular positions?

Study relationships including:

- Adjacency.
- Containment.
- Alignment.
- Parallelism.
- Perpendicularity.
- Orientation.
- Symmetry.
- Repetition.
- Spacing.
- Ordering.
- Connectivity.
- Accessibility.
- Visibility.
- Enclosure.
- Frontage.
- Separation.
- Proximity.
- Continuity.
- Occlusion.
- Shared boundaries.
- Hierarchical membership.
- Functional dependency.

Determine which relationships are mandatory, optional, contextual,
probabilistic or aesthetic.

Learn empirical distributions of distances, orientations,
dimensions, densities and relative positions.

## 2.5 Functional reasoning

Infer the intended functional meaning of structures.

Examples:

- Roads support movement.
- Pavements accompany roads.
- Gutters follow pavement boundaries.
- Vehicles occupy roads or parking spaces.
- Parking spaces require access.
- Houses possess entrances and frontage.
- Footpaths connect entrances to circulation networks.
- Fences enclose properties.
- Gates provide passage through boundaries.
- Tombstones occupy organized burial plots.
- Railway crossings preserve multiple circulation networks.
- Vegetation may provide decoration, enclosure or separation.

Investigate how functional relationships can constrain generation
even when the original dataset contains few examples.

## 2.6 Aesthetic reasoning

Investigate the properties that make a tile-based environment
visually convincing and aesthetically pleasing.

Study:

- Visual rhythm.
- Balance.
- Proportion.
- Composition.
- Negative space.
- Hierarchical contrast.
- Controlled repetition.
- Variation within a shared style.
- Gradual environmental transitions.
- Landmark placement.
- Visual density.
- Coherent material combinations.
- Spatial legibility.
- Intentional asymmetry.
- Consistency of architectural scale.
- Relationships between local and global geometry.

Investigate whether these qualities can be measured, learned or
expressed as explicit optimization objectives.


# 3. Scientific literature review

Conduct a substantial literature review using primary research
papers, established algorithms and relevant open-source implementations.

Organize the review around the following fields.

## 3.1 Inverse procedural modelling

Study methods for recovering generative programs and grammars
from existing examples.

Investigate:

- Inverse procedural modelling.
- Architectural grammar induction.
- Inverse graphics.
- Program synthesis.
- Minimum description length.
- Bayesian structure learning.
- Unsupervised compositional discovery.
- Object-centric learning.

## 3.2 Architectural and urban grammars

Investigate:

- Shape grammars.
- Split grammars.
- CGA shape grammars.
- Procedural urban modelling.
- Architectural pattern languages.
- Space syntax.
- Urban morphology.
- Parcel subdivision.
- Street-network synthesis.
- Building frontage generation.
- Landscape architecture.

Study the treatment of roads, intersections, blocks, parcels,
buildings, gardens and public spaces.

## 3.3 Procedural content generation

Investigate:

- Procedural content generation via machine learning.
- Example-driven level generation.
- Graph grammars.
- Mission and space grammars.
- Generative design.
- Search-based procedural content generation.
- Quality-diversity optimization.
- MAP-Elites.
- Mixed-initiative design.

## 3.4 Texture and tile synthesis

Investigate:

- Wave Function Collapse.
- Overlapping pattern models.
- Wang tiles.
- Model synthesis.
- Constraint-based texture generation.
- Non-parametric texture synthesis.
- Image quilting.
- Patch-based synthesis.

Pay particular attention to their limitations in representing
long-range architectural and functional relationships.

## 3.5 Spatial knowledge representation

Investigate:

- Scene graphs.
- Knowledge graphs.
- Spatial ontologies.
- Region connection calculus.
- Qualitative spatial reasoning.
- Probabilistic relational models.
- Graph neural networks.
- Hypergraphs.
- Factor graphs.
- Spatial point processes.
- Marked point processes.

## 3.6 Constraint solving and optimization

Investigate:

- Constraint satisfaction problems.
- Constraint programming.
- SAT and SMT.
- CP-SAT.
- Mixed-integer optimization.
- Simulated annealing.
- Markov chain Monte Carlo.
- Energy-based models.
- Differentiable optimization where appropriate.

Compare their suitability for global planning, local completion,
hierarchical generation and interactive editing.

For every important technique:

1. Explain the principle.
2. Identify its strengths and limitations.
3. Identify its data requirements.
4. Assess its applicability to our small example dataset.
5. Provide precise references.
6. Establish whether an implementation is available.
7. Recommend an experimental evaluation where appropriate.

Avoid assuming that neural approaches are superior to symbolic,
statistical or combinatorial approaches.

The dataset is deliberately small.


# 4. Initial experimental dataset

The working repository is:

<workspace>

The Amiga workbench is located at:

<workspace>/amiga-workbench

The recovered Dogs of War data is located at:

<workspace>/work/amiga-recovery/dogs-of-war

Existing relevant implementation files include:

- assets/browser/dow_terrain.js
- assets/browser/dow_districts.js
- assets/browser/dow_worlds.js
- assets/browser/frontier.js
- assets/browser/dow_frontier.h
- scripts/dow_worlds.mjs
- scripts/frontier_previews.py

Existing research artifacts include:

- references/frontier/terrain-atlas.json
- references/frontier/frontier.json
- references/frontier/results.json

The existing dataset includes:

- Three distinct graphical terrain banks.
- 16 × 16 pixel micro-tiles.
- Layered graphical compositions.
- Forty decoded original terrain strips.
- Existing candidate groups and object templates.
- Existing inferred districts.
- Existing generated maps for comparison.

Treat the current classifications, object boundaries and inferred
districts as hypotheses requiring independent verification.

They are not ground truth.

Study the original levels visually and computationally.

Determine how the forty strips relate to the actual original
mission geography.

Investigate strip boundaries, transformations, orientation,
horizontal sections, repeated sections and neighboring regions.

Avoid learning artificial boundaries caused by the original game's
memory layout or scrolling implementation.

Keep the original human-designed examples separate from all
procedurally generated examples.

Never train or evaluate against the generated maps as though they
were human-authored ground truth.


# 5. Evidence and knowledge policy

The primary empirical evidence must come from the supplied tilesets
and original human-designed levels.

External research may provide algorithms, general architectural
knowledge and methods.

Do not introduce external graphical assets, external example game
maps or additional artistic styles into the primary experiment.

Explicitly distinguish:

A. Directly observed facts.

B. Statistically inferred relationships.

C. Visually interpreted semantic labels.

D. General architectural or functional priors.

E. Designer-specified constraints.

F. Speculative hypotheses requiring validation.

Every learned object, relationship and grammar rule should retain:

- Source evidence.
- Original map coordinates.
- Supporting occurrences.
- Counterexamples.
- Confidence.
- Applicability conditions.
- Dependencies.
- Provenance.

The system must support uncertainty and alternative interpretations.


# 6. Proposed experimental architecture

Investigate an architecture consisting of complementary analysis
and synthesis pipelines.

## 6.1 Bottom-up analysis

Original pixels
    ↓
Atomic tiles and visual descriptors
    ↓
Spatial adjacency and compatibility
    ↓
Recurring visual and structural motifs
    ↓
Physical object hypotheses
    ↓
Object dependency and relationship graphs
    ↓
Assemblies and architectural parcels
    ↓
Districts and circulation networks
    ↓
Inferred design grammar
    ↓
World ontology

## 6.2 Top-down synthesis

World design brief
    ↓
Landscape and settlement plan
    ↓
District organization
    ↓
Circulation and infrastructure networks
    ↓
Blocks and architectural parcels
    ↓
Building footprints and entrances
    ↓
Gardens, boundaries and secondary structures
    ↓
Physical objects and decorations
    ↓
Tile selection and local completion
    ↓
Rendering and validation

Study how top-down design constraints and bottom-up available
graphical vocabulary interact.

The system must recognize when an architectural design cannot be
expressed convincingly using the available tiles.

It should revise the higher-level design accordingly.


# 7. Object discovery experiments

Implement and compare several candidate approaches.

At minimum investigate:

- Exact repeated submatrix discovery.
- Approximate motif matching.
- Frequent spatial pattern mining.
- Connected component analysis.
- Contour and edge compatibility.
- Visual continuation across tile boundaries.
- Relative tile-position statistics.
- Conditional adjacency entropy.
- Co-occurrence significance.
- Multi-scale segmentation.
- Graph clustering.
- Minimum description length segmentation.
- Compositional dictionary learning.

Explore methods of discovering that multiple visually distinct
arrangements represent instances of the same underlying object class.

Examples include differently colored cars, houses with similar roofs,
different cemetery configurations and walls of variable length.

Investigate parameterized objects.

For example:

    Wall(length, orientation, material, endpoints)

    Building(width, depth, roof_type, entrance_position)

    Garden(width, height, boundary_type, planting_pattern)

    Cemetery(rows, columns, aisles, entrance, boundary)

    Street(width, pavement_width, markings, orientation)

Discover which parameters are supported by the actual graphical
vocabulary.

Do not arbitrarily rotate directional sprites or architectural
features when this would violate the original perspective or lighting.


# 8. Ontology and grammar design

Design a machine-readable representation capable of describing
objects, arrangements and spatial rules.

Investigate representations containing:

- Object classes.
- Instances.
- Visual components.
- Relative geometry.
- Coordinate systems.
- Bounding masks.
- Collision shapes.
- Layer ordering.
- Attachment points.
- Interfaces.
- Entrances.
- Directionality.
- Symmetries.
- Permitted transformations.
- Optional components.
- Functional affordances.
- Contextual requirements.
- Hierarchical composition.
- Learned probabilities.
- Hard and soft constraints.

Explore the concept of typed spatial connectors.

Examples:

- Road continuation.
- Road junction.
- Sidewalk continuation.
- Gutter continuation.
- Garden entrance.
- Building entrance.
- Railway continuation.
- Fence endpoint.
- Wall corner.
- Footpath attachment.
- Parking access.

A composition should expose interfaces that allow neighboring
structures to connect correctly.

Develop a grammar language that is:

- Human-readable.
- Machine-executable.
- Inspectable.
- Editable.
- Version-controlled.
- Extensible to additional games.
- Capable of retaining supporting evidence.

Provide worked examples using the recovered assets.


# 9. Architectural generation experiments

Investigate generation at the level of functional urban design.

The system should be able to accept briefs such as:

- A small agricultural village surrounding a central square.
- A cemetery beside a churchyard and residential neighborhood.
- A commercial street with shops and parking.
- An industrial district connected to a railway.
- A desert settlement surrounding an oil installation.
- A town transitioning gradually into countryside.

Only realize features supported by the available graphical vocabulary.

A proposed generation sequence should consider:

1. Environmental context.
2. Settlement purpose.
3. Main circulation routes.
4. Secondary streets.
5. Public spaces and landmarks.
6. Urban blocks.
7. Parcel subdivision.
8. Building placement and orientation.
9. Property boundaries.
10. Entrances and pedestrian circulation.
11. Infrastructure.
12. Landscaping.
13. Decoration.
14. Gameplay integration.

Investigate road network generation that accounts for:

- Destination-driven connectivity.
- Street hierarchy.
- Settlement history and growth.
- Existing obstacles.
- Land-use patterns.
- Intersection geometry.
- Street frontage.
- Plausible road widths.
- Sidewalk continuity.
- Pedestrian access.
- Local architectural vocabulary.

Roads must be geometrically compatible with the tiles available.

Do not assume that smooth mathematical curves are aesthetically
appropriate for an orthogonal pixel-art architectural vocabulary.

The original graphical style should determine the feasible geometry.


# 10. Strict graphical composition mode

Implement a strict experimental mode in which:

- Every rendered graphical element is derived from supplied tiles.
- Every placement preserves the original artistic perspective.
- No new road textures are painted procedurally.
- No arbitrary vector road geometry is superimposed.
- No external artwork is introduced.
- No complete original level is reused as a generated result.
- Every generated cell can be traced to its graphical source.

Allow larger recovered structures to be reused, but measure and
report how much of a generated world is copied directly from
the source maps.

The objective is to learn a productive architectural grammar,
capable of original combinations.

A separate experimental mode may investigate carefully controlled
procedural transformations, with their contribution clearly documented.


# 11. Evaluation methodology

Develop a rigorous evaluation framework.

Successful autonomous gameplay is one evaluation dimension among many.

## 11.1 Reconstruction

- Reconstruct withheld original structures.
- Complete partially masked original maps.
- Predict missing object components.
- Predict missing road and pavement segments.
- Recover hidden architectural relationships.

## 11.2 Generalization

- Leave-one-mission-out validation.
- Hold out complete architectural examples.
- Test on unseen arrangements.
- Avoid leakage from duplicated source regions.
- Compare generated maps to the held-out human designs.

## 11.3 Structural quality

Measure:

- Invalid tile adjacencies.
- Broken contours.
- Incomplete objects.
- Unsupported architectural components.
- Misaligned walls and fences.
- Unconnected entrances.
- Floating decorations.
- Discontinuous pavements.
- Implausible road intersections.
- Invalid semantic relationships.

## 11.4 Architectural coherence

Measure:

- Street frontage coverage.
- Building orientation consistency.
- Parcel usability.
- Road-network topology.
- Intersection degree distributions.
- Block-size distributions.
- Accessibility.
- Building setbacks.
- Density gradients.
- District cohesion.
- Landmark accessibility.
- Pedestrian connectivity.

## 11.5 Aesthetic quality

Investigate measurable proxies for:

- Visual rhythm.
- Repetition and variation.
- Balance.
- Negative space.
- Composition.
- Material coherence.
- Spatial hierarchy.
- Visual complexity.
- Local and global regularity.

Do not assume that optimizing these proxies guarantees beauty.

Include human qualitative evaluation and blinded comparisons.

## 11.6 Novelty

Measure:

- Exact copied regions.
- Largest reused source rectangle.
- Repeated object arrangements.
- Similarity to the nearest original map.
- Diversity between generated maps.
- Structural novelty at multiple scales.

## 11.7 Gameplay

Measure:

- Reachability.
- Navigable area.
- Alternative routes.
- Bottlenecks.
- Cover distribution.
- Sightlines.
- Encounter opportunities.
- Mission objective accessibility.
- Autonomous completion rate.

Preserve the distinction between architectural quality and
gameplay quality.

A navigable but ugly world is an unsuccessful architectural result.

A beautiful but unplayable world is an unsuccessful game result.


# 12. Baselines and ablation studies

Compare the proposed system against:

- Independent random tile placement.
- Simple adjacency-constrained placement.
- Existing Frontier generation.
- Wave Function Collapse.
- Patch-based synthesis.
- Hand-authored hierarchical grammars.
- Learned hierarchical grammars.
- Hybrid symbolic and statistical generation.

Conduct ablation studies removing:

- Semantic knowledge.
- Functional constraints.
- Hierarchical structure.
- Global planning.
- Spatial relationships.
- Aesthetic objectives.
- Learned probabilities.

Determine which components materially improve perceived quality.

Report negative results and failed approaches.


# 13. Research visualization workbench

Develop an interactive investigation environment.

It should support:

- Viewing original levels.
- Inspecting individual tile identities.
- Highlighting inferred objects.
- Viewing object masks.
- Displaying alternative segmentations.
- Visualizing learned relationships.
- Inspecting confidence and supporting evidence.
- Exploring the hierarchical ontology.
- Editing inferred grammar rules.
- Viewing road and pedestrian networks.
- Visualizing parcel boundaries.
- Displaying constraint violations.
- Comparing generated and original maps side by side.
- Comparing successive generation stages.
- Regenerating individual parcels or districts.
- Locking selected structures.
- Recording human corrections.

A human researcher should be able to select a generated object
and ask:

- Why is it here?
- Why does it have this orientation?
- Which rule produced it?
- What source examples support that rule?
- What alternatives were considered?
- Which surrounding structures constrain it?
- What would break if it were moved?

The system should provide meaningful, inspectable answers.


# 14. Engineering requirements

Prefer a modular and reusable implementation.

Suggested components:

- Python for exploratory research and offline analysis.
- NumPy and appropriate image-processing libraries.
- Graph and spatial analysis libraries.
- Constraint solvers.
- JSON or another documented exchange representation.
- Browser-based visualization.
- C, Rust or WebAssembly for performance-critical generation
  and eventual game integration.

Choose technologies according to demonstrated needs.

Keep the research engine independent from the Dogs of War
gameplay engine.

Use a game-specific adapter for asset extraction and decoding.

Preserve the existing working game and workbench as comparison
baselines.

Use deterministic random seeds.

Maintain reproducible experiments, automated tests, benchmark
reports and visual artifacts.

Avoid unnecessary dependencies on hosted services or expensive
training infrastructure.


# 15. Research milestones

Phase A — Literature and methodology

Produce a state-of-the-art research review, identify promising
approaches and formulate falsifiable hypotheses.

Phase B — Dataset archaeology

Recover and validate the actual spatial organization of the
original maps, their tiles, layers and boundary conditions.

Phase C — Structural discovery

Implement multiple object discovery methods and produce a
validated hierarchical object atlas.

Phase D — Ontology induction

Recover spatial, architectural and functional relationships,
including uncertainty and provenance.

Phase E — Grammar induction

Produce executable compositional grammars and evaluate them
through reconstruction of withheld examples.

Phase F — Architectural synthesis

Generate convincing individual structures, parcels and streets
before attempting complete worlds.

Phase G — District synthesis

Generate coherent neighborhoods, industrial compounds, cemeteries,
gardens, commercial areas and settlements.

Phase H — World synthesis

Compose complete, novel and connected worlds.

Phase I — Gameplay integration

Integrate the resulting worlds into the existing free-roaming
engine and benchmark autonomous gameplay.

Phase J — Generalization

Apply the architecture to another independent tile-based dataset
and evaluate how much of the pipeline transfers without modification.


# 16. Required deliverables

Maintain the following artifacts throughout the research:

- RESEARCH.md
- LITERATURE.md
- HYPOTHESES.md
- DATASET.md
- ONTOLOGY.md
- GRAMMAR.md
- ARCHITECTURE.md
- EXPERIMENTS.md
- EVALUATION.md
- LIMITATIONS.md
- HANDOFF.md

Additionally deliver:

- Machine-readable ontology.
- Object and structure atlas.
- Learned spatial relationship database.
- Executable grammar.
- Reproducible research scripts.
- Automated tests.
- Interactive visual workbench.
- Original-versus-generated comparisons.
- Benchmark reports.
- Gallery of generated structures and worlds.
- Portable AI skill for future tile-based game projects.

Maintain clear separation between observed evidence,
inferred knowledge, manually authored rules and experimental results.


# 17. Working principles

Prioritize research depth, visual inspection and experimental
validation over the rapid production of additional maps.

Regularly step back and inspect the complete world at multiple
scales.

Examine individual tiles, complete buildings, streets,
neighborhoods and entire landscapes.

Act as a computational architect, a landscape designer,
a game level designer, a computer vision researcher and a
reverse engineer.

Challenge your own interpretations.

Do not confuse the ability to produce a large quantity of
generated worlds with the ability to produce beautiful worlds.

Do not declare success solely because a program executes,
constraints are satisfied or an autopilot completes a mission.

The ultimate success criterion is that a knowledgeable human
observer recognizes the intentionality, coherence and artistic
quality of the generated environment.

Start by studying the original human-designed examples in depth.

Discover their design language before attempting to reproduce
their design intelligence.
