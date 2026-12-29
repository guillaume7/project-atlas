"""Recompute the evidence bundle and optionally serve its local inspector."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from .dogs import build

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT.parent / "amiga-assets-workbench/.local/library/dogs-of-war"
OUT = ROOT / ".local"


class Viewer(SimpleHTTPRequestHandler):
    def __init__(self,*args,files,**kwargs):
        self.files=files
        super().__init__(*args,**kwargs)

    def send_head(self):
        if self.headers.get("Host") not in {f"{host}:{self.server.server_port}" for host in ("127.0.0.1","localhost")}:
            return self.send_error(403)
        if urlsplit(self.path).path not in self.files:
            return self.send_error(404)
        return super().send_head()

    def translate_path(self,path):
        return str(self.files[urlsplit(path).path])

    def end_headers(self):
        self.send_header("Cross-Origin-Resource-Policy","same-origin")
        self.send_header("Cache-Control","no-store")
        super().end_headers()


def serve(source,port):
    web=ROOT/"web"
    files={"/"+p.name:p for p in web.iterdir() if p.suffix in {".js",".css",".html"} and not p.is_symlink()}
    files["/"]=web/"spatial.html"
    for folder,names in [(source,["graphics-1.bin","graphics-2.bin","graphics-3.bin","visual.json"]),
                         (OUT,["originals.png","atlas.json","benchmark.json","completions.json","spatial.json","cemetery.json"])]:
        for name in names:
            files["/library/dogs-of-war/"+name]=folder/name
    with ThreadingHTTPServer(("127.0.0.1",port),partial(Viewer,files=files)) as server:
        print(f"ATLAS at http://127.0.0.1:{server.server_port}/",flush=True)
        server.serve_forever()


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=DEFAULT)
    parser.add_argument("--port",type=int,default=8138)
    parser.add_argument("--build-only",action="store_true")
    args=parser.parse_args()
    if not (args.source/"manifest.json").is_file():
        parser.error("Import Dogs of War in Amiga Assets Workbench first or supply --source.")
    build(args.source,OUT)
    if not args.build_only:
        serve(args.source,args.port)
