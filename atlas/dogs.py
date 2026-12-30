"""Decode the verified vertical terrain streams in display coordinates."""
import json
from hashlib import sha256
from pathlib import Path
import struct
from PIL import Image

REVISION = "ec22d991ded8f03fd56e04dad60d728ef2cab1cc12cac68314507838342882bc"


def pixels(data, tile):
    """16px square from four interleaved plane words. Return palette indices."""
    if tile < 210:
        offset, stride = 6172 + 128 * tile, 8
    else:
        sheet, part = divmod(tile - 210, 8)
        offset, stride = 28 + sheet * 1024 + (part // 4) * 512 + (part % 4) * 8, 32
    return bytes(sum(((data[offset + y*stride + 2*p + x//8] >> (7-x%8)) & 1) << p
                     for p in range(4)) for y in range(16) for x in range(16))


def decode(body, start):
    cells, offsets, commands = [None]*864, [], []
    cursor = start + 64
    for i in range(108):
        offsets.append(cursor)
        op = body[cursor]
        cursor += 1
        if op & 127 >= 6:
            raise ValueError("invalid terrain base")
        x, y = i%3*4, 70 - 2*(i//3)
        def index(j):
            return (y+j//4)*12+x+j%4
        for j in range(8):
            cells[index(j)] = [210 + (op & 127)*8 + j]
        if op & 128:
            while body[cursor]:
                code, place = body[cursor:cursor+2]
                if 241 <= code <= 244:
                    commands.append([i, cursor, *body[cursor:cursor+3]])
                    cursor += 3
                    continue
                tile = code - int(code > 125)
                if tile >= 210:
                    raise ValueError("unknown overlay")
                cells[index(place & 7)].append(tile)
                cursor += 2
            cursor += 1
    if body[cursor] != 255:
        raise ValueError("missing terrain end marker")
    return dict(cells=cells, offsets=offsets, specials=commands, end=cursor)


def load(folder):
    manifest = json.loads((folder / "manifest.json").read_text())
    if manifest["disk_sha256"] != REVISION:
        raise ValueError("unrecognized Dogs of War disk")
    records = {r["file"]:r for r in manifest["resources"]}
    def verified(file):
        data = (folder / file).read_bytes()
        if sha256(data).hexdigest() != records[file]["sha256"]:
            raise ValueError("modified recovery file " + file)
        return data
    maps, banks = [], {}
    for bank in range(1,4):
        data = verified(f"graphics-{bank}.bin")
        banks[bank] = [pixels(data,t) for t in range(258)]
    for slot in range(12):
        name = f"mission-{slot:02}.bin"
        r = records[name]
        if "declared_body_bytes" not in r:
            continue
        body = verified(name)[28:28+r["declared_body_bytes"]]
        pointers = struct.unpack_from(">11H",body)
        for leg, start in enumerate(pointers[:4]):
            maps.append(dict(id=f"{slot}.{leg}", mission=slot, section=leg, bank=int(r["background"][9]),
                             width=12, height=72, source=name, source_sha256=r["sha256"],
                             origin="original", pointer=start, eventPointers=pointers[4:],
                             **decode(body,start)))
    if len(maps) != 40:
        raise ValueError("incomplete mission corpus")
    return maps, banks


def contact(folder, maps, banks, out):
    visual = json.loads((folder / "visual.json").read_text())
    sheet = Image.new("RGB",(4*196,10*1156),"#192322")
    for n, m in enumerate(maps):
        palette = [bytes.fromhex(c[1:]) for c in visual["missions"][m["mission"]]["palette"]]
        tiles = []
        for t, pixel in enumerate(banks[m["bank"]]):
            img = Image.frombytes("P",(16,16),pixel)
            img.putpalette(b"".join(palette))
            tiles.append((img.convert("RGB"),
                          Image.frombytes("L",(16,16),bytes(255 if v else 0 for v in pixel))))
        for i, stack in enumerate(m["cells"]):
            at = (196*(n%4)+16*(i%12),1156*(n//4)+16*(i//12))
            for layer, tile in enumerate(stack):
                img, mask = tiles[tile]
                sheet.paste(img, at, mask if layer else None)
    sheet.save(out / "originals.png")


def build(folder, out):
    out.mkdir(parents=True,exist_ok=True)
    from .learn import discover
    maps, banks = load(folder)
    result = discover(maps, banks)
    for m in maps:
        m["emptyTopRows"] = next((i//m["width"] for i,stack in enumerate(m["cells"])
                                  if len(stack)>1),m["height"])
    result.update(revision=REVISION, maps=maps,
                  bankSources={i:sha256((folder / f"graphics-{i}.bin").read_bytes()).hexdigest()
                               for i in banks})
    (out / "atlas.json").write_text(json.dumps(result,separators=(",",":"))+"\n")
    from .evaluate import benchmark
    report,examples = benchmark(maps)
    for name,value in [("benchmark",report),("completions",examples)]:
        (out / (name+".json")).write_text(json.dumps(value,indent=2)+"\n")
    from .relations import survey
    spatial = survey(maps)
    from .inverse import infer
    from .morphology import build as morphology
    graph = morphology(spatial["objects"])
    spatial["morphology"] = {k:v for k,v in graph.items() if k!="nodes"}
    (out / "spatial.json").write_text(json.dumps(spatial,separators=(",",":"))+"\n")
    (out / "spatial-summary.json").write_text(json.dumps(spatial["summary"],indent=2)+"\n")
    from .cemetery import bundle
    from .residential import survey as residential
    parcels = bundle(maps)
    growth = infer(graph)
    for plan in parcels["plans"]:
        plan["offsets"] = graph["offsets"]
        plan["networks"] = growth["networks"]
    parcels["residential"] = residential(spatial["objects"], maps)
    (out / "cemetery.json").write_text(json.dumps(parcels,separators=(",",":")))
    contact(folder,maps,banks,out)
    return result


if __name__ == "__main__":
    import sys
    build(Path(sys.argv[1]), Path(".local"))
