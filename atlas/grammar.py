"""Empirical, bank-local grammar for one missing foreground symbol."""
from collections import Counter, defaultdict
from .learn import DIRECTIONS, grid, validate


def sites(m):
    g = grid(m)
    for (x,y),t in g.items():
        if x==0 or y==0 or x==m["width"]-1 or y==m["height"]-1:
            continue
        cross = tuple(g[x+dx,y+dy] for dx,dy in DIRECTIONS.values())
        ring = cross + tuple(g[x+dx,y+dy] for dx in (-1,1) for dy in (-1,1))
        yield t,cross,ring,(m["id"],x,y)


class Grammar:
    def __init__(self, maps):
        validate(maps)
        if len({m["bank"] for m in maps})!=1:
            raise ValueError("one training bank required")
        self.unigram = Counter()
        self.pairs = defaultdict(Counter)
        self.crosses = defaultdict(Counter)
        self.proof = defaultdict(list)
        self.patches = set()
        for m in maps:
            for t,cross,ring,ref in sites(m):
                self.patches.add((t,ring))
                if t<0:
                    continue
                self.unigram[t]+=1
                for d,b in enumerate(cross):
                    self.pairs[d,b][t]+=1
                self.crosses[cross][t]+=1
                self.proof[cross,t].append(ref)

    def complete(self,cross):
        """A missing overlay is known to exist. Return alternatives and evidence."""
        if not self.unigram:
            raise ValueError("no interior overlay in training fold")
        prior = self.unigram.most_common(1)[0][0]
        votes = Counter()
        for d,b in enumerate(cross):
            dist = self.pairs.get((d,b))
            if dist:
                for t,n in dist.items():
                    votes[t] += (n / (dist.total()+2))
        pair = votes.most_common(1)[0][0] if votes else prior
        exact = self.crosses.get(cross)
        choice = exact.most_common(1)[0][0] if exact else pair
        return dict(frequency=prior, adjacency=pair, grammar=choice,
                    method="cross" if exact else "backoff",
                    alternatives=(exact or votes).most_common(4),
                    examples=self.proof.get((cross,choice),[])[:6])


class MaskGrammar:
    """Treat every part in a recurring mask as a possible hole.

    Use witnessed parts only. A hole outside the observation is never tested.
    """
    def __init__(self,maps):
        from .learn import adjacency, relationships, motifs
        validate(maps)
        if len({m["bank"] for m in maps}) != 1:
            raise ValueError("one training bank required")
        self.index = defaultdict(list)
        for obj in motifs(maps,list(relationships(adjacency(maps)))):
            mask = obj["mask"]
            if len(mask)<3 or len(mask)>48:
                continue
            for x,y,t in mask:
                context = tuple((u-x,v-y,k) for u,v,k in mask if (u,v)!=(x,y))
                anchor = min(context,key=lambda p:abs(p[0])+abs(p[1]))
                self.index[anchor].append((context,t,obj,x,y))

    def apply(self,g,x,y):
        candidates = []
        for dx,dy in DIRECTIONS.values():
            for context,t,obj,u,v in self.index.get((dx,dy,g.get((x+dx,y+dy))),()):
                if all(g.get((x+i,y+j))==k for i,j,k in context):
                    candidates.append((len(context),obj["support"],t,u,v,obj))
        if not candidates:
            return None
        candidates.sort(key=lambda c:(-c[0],-c[1],c[2]))
        size,n,t,u,v,obj = candidates[0]
        return dict(tile=t,parts=size+1,support=n,method=list(obj["methods"]),
                    examples=[[s,a+u,b+v] for s,a,b in obj["occurrences"][:6]],
                    alternatives=sorted({c[2] for c in candidates if c[2]!=t}))
