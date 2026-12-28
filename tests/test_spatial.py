import json
import os
from pathlib import Path
import unittest

from atlas.dogs import load
from atlas.relations import predict, survey
from atlas.spatial import analyze, Observation, terraces, gardens


def strip(rows, bank=2, name="0.0"):
    return dict(
        id=name,
        origin="original",
        mission=int(name.split(".")[0]),
        bank=bank,
        width=len(rows[0]),
        height=len(rows),
        cells=[[226, t] if t else [226] for row in rows for t in row],
    )


class SpatialTests(unittest.TestCase):
    def test_adjacent_caps_preserve_crop(self):
        m = strip(
            [
                [89, 90, 91] * 2 + [89, 90],
                [92, 93, 94] * 2 + [92, 93],
                [96, 97, 98] * 2 + [96, 97],
            ],
            1,
        )
        objects = analyze([m])
        self.assertEqual(
            [r["complete"] for r in objects if r["kind"] == "building"],
            [True, True, False],
        )
        self.assertEqual(objects[-1]["gaps"], [0, 0])

    def test_wide_straight_is_not_a_junction(self):
        objects = analyze([strip([[t] * 8 for t in [131, 165, 142, 142, 166, 130]])])
        self.assertEqual([(r["kind"], r["width"]) for r in objects], [("road", 4)])

    def test_corner_selection_independent_of_outer_tile(self):
        rows = [[0] * 5 for _ in range(5)]
        for i in range(5):
            rows[2][i] = rows[i][2] = 142
        for t in [0, 137, 45]:
            rows[4][4] = t
            a = survey([strip(rows)])
            trial = next(r for r in a["tests"]["corner"] if r["context"] == "SE")
            self.assertEqual(trial["actual"], t or -1)
            self.assertEqual(trial["outcome"], "unseen")

    def test_never_join_strips(self):
        a, b = [
            strip([[89, 90, 91], [92, 93, 94], [96, 97, 98]], 1, name)
            for name in ("0.0", "0.1")
        ]
        self.assertEqual(len(analyze([a, b])), 2)
        with self.assertRaises(ValueError):
            survey([dict(a, origin="generated")])

    def test_leave_entire_mission_out_and_abstain(self):
        rows = [
            dict(mission=m, bank=b, context=t, actual=a, ref=[str(m), 0, 1])
            for m, b, t, a in [
                (1, 2, 3, 9),
                (1, 2, 3, 9),
                (2, 2, 3, 8),
                (2, 2, 7, 9),
                (1, 3, 7, 9),
            ]
        ]
        report = predict(rows)
        self.assertEqual(report["covered"], 3)
        self.assertEqual(rows[0]["prediction"], 8)
        self.assertEqual(rows[2]["support"], 2)
        self.assertIsNone(rows[3]["prediction"])
        self.assertIsNone(rows[4]["prediction"])

    def test_visible_deck_cannot_cross_covered_cell(self):
        o = Observation(strip([[49], [194], [195], [185]]))
        o.add("building", "Candidate", [(0, 0)], doors=[(0, 0)], complete=False)
        terraces(o)
        self.assertEqual(
            o.objects.pop()["routes"][0]["points"], [(0, i) for i in range(4)]
        )
        o.cells[0, 2].append(45)
        terraces(o)
        self.assertEqual(len(o.objects), 1)

    def test_unknown_garden_boundary_is_censored(self):
        for cap in (True, False):
            rows = [[45] * 5, [75, 0, 0, 0, 76], [75, 0, 192, 0, 76], [75, 0, 0, 0, 76]]
            if cap:
                rows.append([45] * 5)
            o = Observation(strip(rows))
            gardens(o)
            self.assertEqual(o.objects[0]["complete"], cap)
            self.assertEqual(o.objects[0]["zones"]["core"]["planted"], 1)

    @unittest.skipUnless(os.getenv("DOW_SOURCE"), "requires local workbench import")
    def test_owned_corpus(self):
        folder = Path(os.environ["DOW_SOURCE"])
        maps, banks = load(folder)
        self.assertEqual(len(banks), 3)
        visual = json.loads((folder / "visual.json").read_text())
        for m in maps:
            section = visual["missions"][m["mission"]]["sections"][m["section"]]
            self.assertEqual(len(section), 108)
            for i, block in enumerate(section):
                stacks = [[210 + block["tile"] * 8 + j] for j in range(8)]
                for o in block["overlays"]:
                    stacks[o["x"] // 16 + 4 * (o["y"] // 16)].append(o["tile"])
                for j, stack in enumerate(stacks):
                    x, y = i % 3 * 4 + j % 4, 70 - i // 3 * 2 + j // 4
                    self.assertEqual(m["cells"][y * 12 + x], stack)
        evidence = survey(maps)
        expected = Path(__file__).resolve().parents[1] / "atlas/spatial-summary.json"
        self.assertEqual(evidence["summary"], json.loads(expected.read_text()))
        index = {r["id"]: r for r in evidence["objects"]}
        for r in index.values():
            for key in r.get("buildings", []):
                self.assertEqual(r["strip"], index[key]["strip"])
            for key in r.get("links", {}).values():
                self.assertIn(r["id"], index[key]["links"].values())
        for rows in evidence["tests"].values():
            for trial in rows:
                for ref in trial["witnesses"]:
                    self.assertNotEqual(int(ref[0].split(".")[0]), trial["mission"])
