"""Optional local integration test with ATLAS and Frontier running."""
from pathlib import Path
from tempfile import TemporaryDirectory
import base64
import json
import re
from playwright.sync_api import sync_playwright


def run():
    with sync_playwright() as pw, TemporaryDirectory() as folder:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width":1280,"height":920})
        page.set_default_timeout(5000)
        page.on("pageerror", lambda e: print(e))
        page.goto("http://127.0.0.1:8138/?object=9.1:6")
        page.get_by_text("→ touchesWalk · 9.1:15",exact=False).click()
        page.wait_for_url("**/?object=9.1:15")
        page.goto("http://127.0.0.1:8138/cemetery.html")
        page.wait_for_selector("#save")
        print(page.inner_text("#status"))
        page.screenshot(path=".local/cemetery.png")
        page.select_option("#rows","2")
        page.select_option("#pairs","1")
        with page.expect_download() as download:
            page.click("#save")
        path = Path(folder)/"parcel.json"
        download.value.save_as(path)
        stamp = json.loads(path.read_text())
        page.goto("http://127.0.0.1:8001/frontier.html?map=orchard&seed=1")
        page.wait_for_function("document.querySelector('#world').value==='1'")
        page.set_input_files("#import",path)
        page.wait_for_function("document.querySelector('#message').textContent.includes('stamp ready')")
        def export():
            with page.expect_download() as d:
                page.click("#export")
            return json.loads(d.value.path().read_text())["worlds"][1]["cells"]
        before=export()
        page.click("#fit")
        message=page.inner_text("#message")
        print(message)
        x,y=map(int,re.search(r"at (\d+), (\d+)",message).groups())
        page.click("#applyFit")
        page.screenshot(path=".local/frontage.png")
        after=export()
        assert before!=after, page.inner_text("#message")
        assert all(after[(y+i//stamp['w'])*60+x+i%stamp['w']]==s for i,s in enumerate(stamp['cells']) if s)
        assert all(after[(y+i//stamp['w'])*60+x+i%stamp['w']]==before[(y+i//stamp['w'])*60+x+i%stamp['w']] for i,s in enumerate(stamp['cells']) if not s)
        page.click("#undo")
        assert before==export()
        page.click("details summary")
        page.fill("#seed","7")
        for stage in ("1","2"):
            page.select_option("#growth",stage)
            page.click("#district")
            page.click("#undo")
            assert before==export()
        page.select_option("#growth","3")
        page.click("#district")
        assert "New neighborhood" in page.inner_text("#message")
        Path(".local/neighborhood.png").write_bytes(base64.b64decode(page.eval_on_selector("#map","c=>c.toDataURL().split(',')[1]")))
        page.click("#undo")
        assert before==export()
        print("Frontier stamp and undo verified")
        page.select_option("#world","2")
        page.fill("#seed","7")
        for stage in ("1","2","3"):
            page.select_option("#phase",stage)
            page.click("#town")
            assert "Market town" in page.inner_text("#message")
            Path(".local/town"+stage+".png").write_bytes(base64.b64decode(
                page.eval_on_selector("#map","c=>c.toDataURL().split(',')[1]")))
        browser.close()


if __name__=="__main__":
    run()
