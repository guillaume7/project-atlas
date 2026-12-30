import unittest
from atlas.morphology import build, query


class MorphologyTests(unittest.TestCase):
    def test_links_and_censorship(self):
        def junction(i,x,arms,links):
            return dict(id=i,strip="6.1",kind="junction",name="T junction",
                        center=[x,5],arms=arms,links=links)
        a=junction("a",2,"NEW",{"E":"b"})
        b=junction("b",7,"SEW",{"W":"a"})
        g=build([a,b])
        self.assertEqual(g["offsets"],[dict(span=5,source="a",target="b")])
        self.assertEqual(len(query(g,"a",1)["edges"]),1)
        b["links"]={}
        self.assertFalse(build([a,b])["edges"])

    def test_green_to_door(self):
        green=dict(id="g",strip="9.1",kind="garden",complete=True,mask=[[1,1]])
        path=dict(id="p",strip="9.1",kind="terrace",mask=[[1,2],[2,2]],
                  routes=[dict(building="b",points=[[2,1],[2,2]])])
        house=dict(id="b",strip="9.1",kind="building")
        g=build([green,path,house])
        self.assertEqual(len(query(g,"g",1)["nodes"]),2)
        self.assertEqual(len(query(g,"g",2)["nodes"]),3)
        self.assertEqual(len(query(g,"g",2,["touchesWalk"])["nodes"]),2)
        house["strip"]="9.0"
        with self.assertRaises(ValueError):
            build([green,path,house])
