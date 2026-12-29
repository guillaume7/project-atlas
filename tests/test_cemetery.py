import os
from pathlib import Path
from unittest import TestCase, skipUnless
from atlas.dogs import load
from atlas.cemetery import plans, study, bundle


class CemeteryTests(TestCase):
    def setUp(self):
        maps=[]
        for i,(dx,dy) in enumerate([(2,2),(3,4)]):
            cells=[[226] for _ in range(12*14)]
            for y in range(1,1+3*dy,dy):
                for x in range(2,10,dx):
                    cells[12*y+x].extend([178,116])
                    cells[12*(y+1)+x].extend([117,192])
                if dy==4:
                    for x in range(12):
                        cells[(y+2)*12+x].append(185)
            maps.append(dict(id=str(i),bank=2,origin="original",cells=cells,width=12,height=14))
        self.report=study(maps)

    def test_pairs_and_exclusions(self):
        self.assertEqual(self.report["count"],21)
        self.assertEqual(self.report["exact"],{"midpoint":2,"path":2})
        self.assertEqual(study([dict(bank=2,origin="generated")])["count"],0)

    @skipUnless(os.getenv("DOW_SOURCE"), "requires local workbench import")
    def test_source_parcels(self):
        maps,_=load(Path(os.environ["DOW_SOURCE"]))
        self.report=study(maps)
        self.assertEqual(self.report["count"],32)
        self.assertEqual(self.report["exact"],{"midpoint":4,"path":4})
        data=bundle(maps)
        self.assertEqual(len(data["plans"]),288)
        self.assertEqual(sum(f["paved"] for f in data["frontage"]),4)
        for p in data["plans"]:
            w,h=p["w"],p["h"]
            q=[tuple(p["ports"][0])]
            seen=set(q)
            for x,y in q:
                for u,v in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if not (0<=u<w and 0<=v<h) or (u,v) in seen:
                        continue
                    s=p["cells"][v*w+u]
                    if s and not any(0<t<=125 for t in s):
                        seen.add((u,v))
                        q.append((u,v))
            for x,y in p["stones"]:
                self.assertTrue((x+1,y) in seen or (x-1,y) in seen)
            for x,y in p["doors"]:
                self.assertIn((x,y+1),seen)
                self.assertIn(185,p["cells"][(y+3)*w+x])
            self.assertTrue(all(tuple(port) in seen for port in p["ports"]))

    def test_walk_from_gate(self):
        designs=list(plans(self.report))
        self.assertEqual(len(designs),48)
        for p in designs:
            w,h=p["w"],p["h"]
            free={(i%w,i//w) for i,s in enumerate(p["cells"])
                  if not any(0<t<=125 for t in s)}
            border={pt for pt in free if pt[0] in (0,w-1) or pt[1] in (0,h-1)}
            self.assertEqual(border,set(map(tuple,p["ports"])))
            q=[tuple(p["ports"][0])]
            seen=set(q)
            for x,y in q:
                for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if n in free and n not in seen:
                        seen.add(n)
                        q.append(n)
            self.assertEqual(seen,free)
            for x,y in p["stones"]:
                self.assertIn(116,p["cells"][y*w+x])
                self.assertIn(117,p["cells"][(y+1)*w+x])
                self.assertTrue((x+1,y) in seen or (x-1,y) in seen)

    @skipUnless(os.getenv("DOW_SOURCE"), "requires local workbench import")
    def test_frontage_geometry(self):
        from atlas.relations import survey
        from atlas.residential import survey as measure
        maps,_=load(Path(os.environ["DOW_SOURCE"]))
        data=measure(survey(maps)["objects"],maps)
        self.assertEqual(sorted(b["box"][2] for b in data["buildings"] if b["complete"]),[4,5,6,6,7,7])
        self.assertEqual(data["steps"],{2:2,3:6,5:1})
        self.assertEqual(len(data["shared"]),2)
        self.assertEqual(data["walls"],[dict(strip="1.1",x=3,y=57,length=6)])
