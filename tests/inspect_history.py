"""Optional local browser smoke test for the settlement era selector."""
from playwright.sync_api import sync_playwright


def run():
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        page=browser.new_page(viewport={"width":1320,"height":1080})
        page.set_default_timeout(5000)
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto("http://127.0.0.1:8001/frontier.html?map=town&seed=1&era=3")
        page.wait_for_selector("#evolve")
        for bank in ("2","1"):
            page.select_option("#world",bank)
            page.check("#traces")
            for era in ("1","2","3"):
                page.select_option("#epoch",era)
                page.click("#evolve")
                assert "development events" in page.inner_text("#record")
                assert page.input_value("#epoch")==era
            page.screenshot(path=f".local/routes-{bank}.png")
            page.click("#undo")
            assert page.input_value("#epoch")=="2"
        assert not errors,errors
        browser.close()


if __name__=="__main__":
    run()
