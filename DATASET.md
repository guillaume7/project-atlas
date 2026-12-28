# Original evidence and geography

The profile selects one disk SHA-256. The loader keeps ten sectors of each eleven-sector track-side on a fixed head. Recovery uses the relocated stage base 0x2be4 for code addresses. All hexadecimal code sites below are stage offsets. The generated manifest binds transfers to their disk location, length and digest. [Prior tracing](https://github.com/guillaume7/amiga-assets-workbench/blob/main/references/dow-assets.md) documents the consumers.

## What the stream establishes

The mission row at 0xdf46 selects a bank, small graphic and layout. Slots 8 and 10 point to OFS blocks belonging to header 881. Ten usable slots remain. Strip IDs use zero-based slot.section. The 28-byte mission header precedes the body. The first four big-endian words are terrain pointers. At 0x6530–0x6538 the code indexes them and adds 64. The table beginning at body byte 8 supplies seven event pointers. Section order must follow pointers. In slot 6 the first pair is 1592 then 22.

The northbound setup at 0x651a advances terrain and event state. The horizontal setup at 0x1bc6 advances event state and alternates the sign of a scroll step. The port uses north, west, north, east, north, west, north. The exact horizontal terrain and geographic joins remain unresolved. The port's repeated crossing texture is excluded. No adjacent memory ranges or event transitions become spatial edges.

Each terrain stream has 108 blocks and an end marker. For block i, the top-left display position is (4 × (i mod 3), 70 − 2 × floor(i/3)). Each base expands into eight 16-pixel squares without flipping the rows within it. Placement low bits index the 4 × 2 block. Special commands 241–244 retain their operands separately. The ATLAS reader checks hashes and decodes the transfers independently of the gallery. The integration test compares every stack against the gallery decoder.

## Corpus audit

| Bank | Slots | Strips | Used identities / 258 |
|---|---|---:|---:|
| 1 · desert | 5, 7 | 8 | 207 |
| 2 · country | 0, 1, 6, 9 | 16 | 245 |
| 3 · town | 2, 3, 4, 11 | 16 | 239 |

All 40 grids of layered cells differ. The 34,560 cells contain 21,599 ground-only stacks, 11,918 with one overlay and 1,043 with two. There are 14,004 overlay placements and six special command records. IDs 0–209 are overlay slots, with zero used as a stream terminator. IDs 210–257 index the eight parts of each of six base sheets. Bank and tile together define identity. A mission palette may change displayed colors.

All 30 nonfinal strips start with 14–16 display rows without overlays. Final strips range from 2 to 18. This is a strong boundary effect. Scroll staging is a plausible explanation, pending capture. Keep those rows visible, censor external neighbors and avoid learning a universal rule that settlements require a wide empty northern margin. No rotations, mirroring or synthetic seam completion are used.

Open the local originals contact sheet at native scale. Rows are missions in slot order and columns are pointer order. Gutters indicate unknown joins. In 9.0 examine (2,49), then (0,63). In 2.0 compare the long vehicle at (7,38) with repeated roadway markings. In 5.0 inspect the layered roof and vegetation around (2,20). These are qualitative probes selected after viewing the maps.
