import unittest
from atlas.learn import adjacency, components, motifs, relationships, validate
from atlas.grammar import Grammar, MaskGrammar, sites
from atlas.dogs import decode


def observation(rows, name="m"):
    return dict(id=name,origin="original",bank=1,mission=name,width=len(rows[0]),height=len(rows),
                cells=[[100,t] if t>=0 else [100] for row in rows for t in row])


class EvidenceTests(unittest.TestCase):
    def test_stream_orientation_layers_and_specials(self):
        body=bytes(64)+bytes([128,5,4,127,4,241,0,9,0])+bytes(107)+bytes([255])
        m=decode(body,0)
        self.assertEqual(m["cells"][71*12],[214,5,126])
        self.assertEqual(m["cells"][0],[210])
        self.assertEqual(m["specials"],[[0,69,241,0,9]])
        with self.assertRaises(ValueError):
            decode(body[:-1]+bytes([0]),0)

    def test_edges_are_censored_and_empty_is_negative(self):
        trials=adjacency([observation([[1,2],[1,2],[1,-1],[2,1]])])
        rule=next(r for r in relationships(trials) if r["tile"]==1 and r["direction"]=="E")
        self.assertEqual((rule["support"],rule["trials"]),(2,3))
        self.assertEqual(rule["exceptions"],[["m",0,2]])
        self.assertEqual(len(trials[1,"W"]),1)

    def test_generated_and_mixed_evidence_rejected(self):
        m=observation([[1]])
        with self.assertRaises(ValueError):
            validate([dict(m,origin="generated")])
        with self.assertRaises(ValueError):
            Grammar([m,dict(m,id="other",bank=2)])

    def test_mask_is_translation_only_and_hole_is_unread(self):
        m=observation([[1,2,-1,1,2],[3,4,-1,3,4]])
        self.assertEqual(len(list(components(m,None))),2)
        masks=MaskGrammar([m])
        g={(6,6):1,(7,6):2,(6,7):3,(7,7):99}
        self.assertEqual(masks.apply(g,7,7)["tile"],4)
        del g[7,7]
        self.assertEqual(masks.apply(g,7,7)["tile"],4)
        self.assertIsNone(masks.apply({(6,6):4},7,7))

    def test_holdout_duplicate_key_includes_diagonals(self):
        m=observation([[1,2,3],[4,5,6],[7,8,9]])
        g=Grammar([m])
        other=observation([[0,2,3],[4,5,6],[7,8,9]],"test")
        t,cross,ring,ref=next(sites(other))
        self.assertNotIn((t,ring),g.patches)
        self.assertEqual(g.complete(cross)["grammar"],5)
        self.assertEqual(g.complete(cross)["examples"],[("m",1,1)])
