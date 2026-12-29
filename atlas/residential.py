"""Measure frontage separately from legal plot ownership."""
from collections import Counter


def survey(objects, maps):
    buildings = [o for o in objects if o["bank"] == 2 and o["kind"] == "building"]
    routes = [r for o in objects if o["kind"] == "terrace" and o["bank"] == 2
              for r in o["routes"]]
    groups = [o for o in objects if o["kind"] == "terrace" and o["bank"] == 2
              and o["doorFrontages"] >= 2]
    # Require a full straight segment with visible corners at BOTH ends.
    spans = []
    for m in maps:
        if m["bank"] != 2 or m["origin"] != "original":
            continue
        w = m["width"]
        for y in range(m["height"]):
            line = [s[-1] for s in m["cells"][y*w:(y+1)*w]]
            for x, tile in enumerate(line):
                if tile not in (77,79):
                    continue
                end = x+1
                while end < w and line[end] == 45:
                    end += 1
                if end > x+1 and end < w and line[end] == tile+1:
                    spans.append(dict(strip=m["id"], x=x, y=y, length=end-x+1))
    records = []
    for b in buildings:
        traces = [r["points"] for r in routes if r["building"] == b["id"]]
        records.append(dict(strip=b["strip"], box=b["box"], complete=b["complete"],
                            name=b["name"], doors=b["doors"], traces=traces))
    return dict(buildings=records, walls=spans, shared=[dict(strip=o["strip"],
                buildings=o["buildings"], doors=o["doorFrontages"]) for o in groups],
                steps=dict(Counter(len(r["points"])-1 for r in routes)))
