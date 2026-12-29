"""Country headstone observations and a separate, authored parcel grammar."""
from collections import defaultdict, Counter
from itertools import pairwise
from statistics import median_low


def patches(maps):
    """Match both parts even when another overlay shares the cell."""
    for m in maps:
        if m["bank"] != 2 or m["origin"] != "original":
            continue
        w, cells = m["width"], m["cells"]
        rows = defaultdict(list)
        for i, stack in enumerate(cells[:-w]):
            if 116 in stack[1:] and 117 in cells[i+w][1:]:
                rows[i//w].append(i % w)
        groups = []
        for y, xs in sorted(rows.items()):
            if not groups or groups[-1]["columns"] != xs or y-groups[-1]["rows"][-1] > 6:
                groups.append(dict(strip=m["id"], columns=xs, rows=[]))
            groups[-1]["rows"].append(y)
        for group in groups:
            ys, xs = group["rows"], group["columns"]
            paths = [y for y in range(m["height"]) if
                     sum(185 in cells[y*w+x] for x in range(w)) >= w//2]
            group["pathRows"] = [y for y in paths if ys[0] <= y <= ys[-1]+2]
            group["pitch"] = [b-a for a,b in pairwise(xs)]
            group["trials"] = []
            for lo, hidden, hi in zip(ys, ys[1:], ys[2:]):
                # Only flanking rows and surviving path evidence are inputs.
                baseline = (lo+hi)//2
                candidates = [p-2 for p in paths if lo+2 <= p-2 <= hi-2]
                conditioned = candidates[0] if len(candidates)==1 else baseline
                group["trials"].append(dict(actual=hidden, midpoint=baseline, path=conditioned))
            yield group


def study(maps):
    data = list(patches(maps))
    trials = [r for g in data for r in g["trials"]]
    return dict(patches=data, count=sum(len(g["columns"])*len(g["rows"]) for g in data),
                trials=len(trials), exact={k:sum(r[k]==r["actual"] for r in trials)
                for k in ("midpoint","path")})


def plans(report):
    """Infer spacing only. Access, symmetry and plot design are explicit priors."""
    sparse = [g for g in report["patches"] if g["pathRows"]]
    dense = [g for g in report["patches"] if not g["pathRows"]]
    for name, group in (("Aisles", sparse), ("Compact",dense)):
        dx = Counter(p for g in group for p in g["pitch"]).most_common(1)[0][0]
        dy = median_low([b-a for g in group for a,b in pairwise(g["rows"])])
        for rows in range(2,6):
            for pairs in range(1,4):
                for gates in (1,2):
                    yield parcel(name,dx,dy,rows,pairs,gates)


def parcel(name,dx,dy,rows,pairs,gates):
    center = pairs*dx+2
    w,h = 2*center+1, 6+(rows-1)*dy
    cells = [[226+4*(y%2)+x%4] for y in range(h) for x in range(w)]
    def add(x,y,t):
        cells[y*w+x].append(t)
    for x in range(1,w-1):
        if x!=center or gates==1:
            add(x,0,45)
        if x!=center:
            add(x,h-1,45)
    for y in range(1,h-1):
        add(0,y,75)
        add(w-1,y,76)
    for x,y,t in [(0,0,77),(w-1,0,78),(0,h-1,79),(w-1,h-1,80)]:
        add(x,y,t)
    for y in range(0 if gates==2 else 1,h):
        add(center,y,186)
    stones=[]
    for row in range(rows):
        y=2+row*dy
        if dy>=3 or row==rows-1:
            for x in range(1,w-1):
                if x!=center:
                    add(x,y+2,185)
        for side in (-1,1):
            for i in range(pairs):
                x=center+side*(2+i*dx)
                add(x,y,116)
                add(x,y+1,117)
                stones.append([x,y])
                add(x+side,y+(i+row)%2,192 if (row+i)%2 else 199)
    return dict(format="atlas-parcel-v1",bank=1,name="Cemetery · "+name,w=w,h=h,
                cells=cells,stones=stones,rows=rows,pairs=pairs,gates=gates,
                ports=[[center,h-1]]+([[center,0]] if gates==2 else []),
                pitch=[dx,dy])


def frontage(maps):
    """Inspect every country threshold, including non-matches."""
    samples = []
    for m in maps:
        if m["bank"] != 2 or m["origin"] != "original":
            continue
        w = m["width"]
        for i, stack in enumerate(m["cells"]):
            if 22 not in stack[1:]:
                continue
            below = m["cells"][i+w:i+4*w:w]
            samples.append(dict(strip=m["id"], x=i%w, y=i//w, below=below,
                                paved=len(below)==3 and bool({185,186}.intersection(below[2][1:]))))
    return samples


def extend(base, side, residential, cottage, tree):
    """Grow a stepped memorial garden, then optionally attach a street frontage."""
    extra = 5 if side else 0
    left = extra if side=="west" else 0
    w, h = base["w"]+extra, base["h"]+(7 if residential else 0)
    cells = [[] for _ in range(w*h)]
    def set_at(x,y,*layers):
        cells[y*w+x]=[226+4*(y%2)+x%4,*layers]
    def plant(x,y,block,width):
        for i,s in enumerate(block):
            cells[(y+i//width)*w+x+i%width]=s.copy()
    plant(left,0,base["cells"],base["w"])
    south=base["h"]-1
    if side:
        west=side=="west"
        join=left if west else base["w"]-1
        edge=0 if west else w-1
        step=max(2,south//2-1)
        for y in range(step,south+1):
            for x in range(min(edge,join),max(edge,join)+1):
                set_at(x,y,*([45] if y in (step,south) else []))
            set_at(edge,y,75 if west else 76)
        set_at(edge,step,77 if west else 78)
        set_at(edge,south,79 if west else 80)
        set_at(join,step,80 if west else 79)
        x=1 if west else w-3
        plant(x,step+1,tree,2)
        for y in range(step+3,south,2):
            set_at(x,y,192)
            set_at(x+1,y,199)
    ports=[[x+left,y] for x,y in base["ports"]]
    doors=[]
    if residential:
        axis=ports[0][0]
        for y in range(south+1,h):
            for x in range(w):
                set_at(x,y)
            set_at(axis,y,186)
        for x in range(w):
            if x!=axis:
                set_at(x,h-1,185)
        for lo,hi in [(0,axis),(axis+1,w)]:
            if hi-lo<4:
                continue
            x=lo+(hi-lo-4)//2
            plant(x,south+1,cottage,4)
            doors.append([x+2,south+4])
            for j in range(4):
                set_at(x+j,south+5,202)
                set_at(x+j,south+6,203)
            if hi-lo>=8:
                plant(lo,south+4,tree,2)
        ports[0][1]=h-1
    return dict(base,w=w,h=h,cells=cells,ports=ports,doors=doors,side=side,
                residential=residential,stones=[[x+left,y] for x,y in base["stones"]])


def bundle(maps):
    report=study(maps)
    def crop(strip,x,y,w,h):
        m=next(m for m in maps if m["id"]==strip)
        return [m["cells"][(y+j)*m["width"]+x+i] for j in range(h) for i in range(w)]
    cottage=crop("1.2",5,17,4,4)
    tree=crop("1.0",2,40,2,2)
    return dict(**report,frontage=frontage(maps),plans=[
        extend(p,side,residential,cottage,tree)
        for p in plans(report) for side in ("","west","east") for residential in (False,True)])
