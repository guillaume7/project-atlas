"""Render tile-only Frontier maps from the local country and town banks."""
from pathlib import Path
import json
from PIL import Image
from .dogs import load
from .brain import SOURCE,LOCAL


def render(folder=SOURCE,out=LOCAL,name="urban-campaign",prefix="urban"):
    maps,banks=load(folder)
    visual=json.loads((folder/"visual.json").read_text())
    for world in json.loads((out/f"{name}.json").read_text())["worlds"]:
        if world.get("roads"):
            continue
        bank=world["bank"]+1
        mission=next(m["mission"] for m in maps if m["bank"]==bank)
        palette=b"".join(bytes.fromhex(c[1:]) for c in visual["missions"][mission]["palette"])
        tile=[]
        for data in banks[bank]:
            im=Image.frombytes("P",(16,16),data)
            im.putpalette(palette)
            tile.append((im.convert("RGB"),Image.frombytes("L",(16,16),bytes(255 if v else 0 for v in data))))
        canvas=Image.new("RGB",(960,928))
        for i,stack in enumerate(world["cells"]):
            for layer,t in enumerate(stack):
                img,mask=tile[t]
                canvas.paste(img,((i%60)*16,(i//60)*16),mask if layer else None)
        canvas.save(out/f"{prefix}-{bank}.png")


if __name__=="__main__":
    render()
