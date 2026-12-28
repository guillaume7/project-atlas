# A graph of competing explanations

[The machine-readable vocabulary](atlas/ontology.json) distinguishes implemented levels from proposed ones. Membership is many-to-many. A tile may be part of a vehicle, a rectangular patch and a contact component. The proposed parcel graph allows a shared wall to belong to two parcels as well as a street frontage.

Each local atlas records disk and bank digests, mission digests, pointer order, block byte offsets, original cell stacks and commands. An evidence reference is [strip ID, x, y]. To recover a mission file offset add 28 to the block offset. In a mask, add each relative coordinate to an occurrence anchor. Its visible overlay must match. Recover underlying layers from the original stack. IDs are local to one atlas build. For persistent annotation use revision, bank, coordinates and mask geometry.

* **A** covers indexed pixels, bank IDs, ordered layers, source offsets and coordinates.
* **B** covers counts, empirical conditional probabilities, recurrent masks and repeat intervals. A mask's support is the union of distinct anchors across detectors. Method counts overlap. A recurring fragment can be a poor object.
* **C** covers names assigned by visual inspection and saved corrections. The initial mask learner never imports those labels. The spatial detector uses explicitly selected visual role families and keeps local user notes separate.
* **D** includes assumptions such as an entrance needing a route. No such functional rule is established by pixel adjacency.
* **E** covers explicit choices such as translation only and unknown borders.
* **F** includes proposed variant links, functional interpretations and boundary explanations.

## Assemblies and plots

Each spatial observation has a strip-local footprint, axis-aligned bounds, bank, mission and touched edges. A complete flag describes visible extent under that detector. It says nothing about semantic or functional certainty. A template comparison separates the top symbol, nonempty backing overlays and ground. A town frontage can share its backing with another frontage while every visible panel changes.

The [spatial grammar](SPATIAL.md) stores competing memberships. A house can align with its neighbour, border a planted region, face a nearby path and share a continuous exposed deck with a different neighbour. These relations are measured separately. Only a reciprocal, continuous road centre line yields a junction link. No edge authorises movement. The wider district and world remain unobserved.

## Worked case

Country overlay 116 is followed south by 117 in all 32 eligible observations, with the reverse also true. This produces a 1 × 2 mask in two missions. In section 9.0 the first three rows start at y = 49, 53 and 58. Their anchors are three columns apart. Lower down the rows begin at 63, 65 and 67, with pitch two and a surrounding boundary. Treat these as two candidate assemblies. An aisle requirement is still a prior. The shared motif alone cannot decide which arrangement is appropriate.

Rules expose support, denominator, direction, confidence, entropy, all positive references and up to six exceptions. Confidence is an empirical rate under the given conditioning, never the probability that a semantic label is right. Candidate masks use support and mission breadth instead of an invented calibrated confidence. Retrieve counterexamples by scanning the same bank for partial matches. Missing interfaces, collision shapes and affordances remain unknown.
