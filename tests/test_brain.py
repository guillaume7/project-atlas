import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from atlas.brain import digest, maintain, save
from atlas.inverse import histories, infer


class InverseTests(unittest.TestCase):
    def test_frontage_turn(self):
        surface=dict(id="t",kind="terrace",bank=2,doorFrontages=1,routes=[
            dict(building="A",points=[[0,0],[0,1],[1,1],[2,1],[2,0]])])
        row,=infer(dict(nodes={"t":surface},edges=[]))["frontages"]
        self.assertFalse(row["shared"])
        self.assertEqual(row["bearings"][0]["directions"],"SEN")

    def test_raw_threshold_context(self):
        from atlas.inverse import threshold_contexts
        strip=dict(bank=2,id="a",width=3,cells=[[0],[119],[0],[22],[1,22],[52],[0],[195],[0]])
        row,=threshold_contexts([strip])
        self.assertEqual((row["north"],row["south"],row["west"],row["east"]),(119,195,22,52))

    def test_orders(self):
        graph=dict(nodes={i:dict(center=[i,0]) for i in range(4)},
                   edges=[dict(source=i,target=i+1,relation="linkedByCentre") for i in range(3)])
        network,=histories(graph)
        self.assertEqual(network["orders"],8)
        self.assertEqual(sorted(network["roots"].values()),[1,1,3,3])

    def test_unknown_axis(self):
        road=dict(kind="road",bank=3,id="a",mission=1,width=4,axis="NS")
        self.assertIsNone(infer(dict(nodes={"a":road},edges=[]))["folds"][0]["predicted"])

    def test_refresh(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"atlas").mkdir()
            (root/"notes").mkdir()
            save(root/"atlas/ontology.json",{})
            source=root/"spatial.json"
            o=dict(id="a",name="A",bank=2,kind="building")
            save(source,dict(objects=[o]))
            self.assertTrue(maintain(root,root)["updated"])
            self.assertFalse(maintain(root,root)["updated"])
            note=root/"notes/hypothesis.json"
            save(note,dict(id="a",snapshot=digest(o),text="Review"))
            saved=note.read_bytes()
            save(source,dict(objects=[]))
            self.assertEqual(maintain(root,root)["stale_notes"],[note.name])
            self.assertEqual(saved,note.read_bytes())
            self.assertEqual(json.loads((root/"memory.json").read_text())["graph"]["nodes"],{})

    def test_walk_detour(self):
        from atlas.inverse import catchments
        points=[[0,0],[0,1],[0,2],[1,2],[2,2],[2,1],[2,0],[3,0]]
        walk=dict(kind="terrace",doorFrontages=2,id="a",mask=points,routes=[
            dict(building="A",points=[[0,-1],[0,0]]),
            dict(building="B",points=[[3,-1],[3,0]])])
        result,=catchments([walk])
        self.assertEqual((result["distance"],result["direct"]),(7,3))
        self.assertEqual(sum(result["votes"].values()),len(points))
        walk["mask"]=points[1:]
        with self.assertRaises(ValueError):
            catchments([walk])
