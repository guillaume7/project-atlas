"""Optional Chromium smoke test. Run python -m atlas on its default port first."""

from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_page(viewport={"width": 1370, "height": 920})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto("http://127.0.0.1:8138/")
    page.wait_for_selector("#instance", timeout=8000)
    print(page.locator("#observations").inner_text()[:250])

    for k in [
        "terrace",
        "garden",
        "road",
        "junction",
        "settlement",
        "frontage",
        "border",
        "crossing",
        "span",
        "building",
    ]:
        page.select_option("#kind", k)
        page.click("#next")
        print(k, page.locator("#title").inner_text())
    page.select_option("#extent", "true")
    page.select_option("#instance", "2.2:0")
    assert "6 with different faces" in page.inner_text("#observations")
    page.locator("#observations button").filter(has_text="11.0").first.click()
    assert page.inner_text("#strip") == "11.0"
    for k in ["flower", "corner", "module", "facade"]:
        page.select_option("#test", k)
        for btn in page.locator("#trials button").all():
            btn.click()
            assert "Withheld" in page.inner_text("#trial")
            page.click("#trial button")
    page.goto("http://127.0.0.1:8138/?object=9.1:15")
    page.wait_for_selector("#instance")
    assert page.inner_text("#title") == "Deck and path"
    assert "2 frontages" in page.inner_text("#observations")
    page.select_option("#kind", "settlement")
    page.select_option("#instance", "9.1:13")
    page.set_viewport_size({"width": 390, "height": 840})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")

    page.click("#open")
    page.wait_for_selector("#where", timeout=6000)
    print(page.url, page.inner_text("#where"))
    assert "9.1" in page.url and page.locator("#strip").input_value() == "9.1"
    assert page.request.get("http://127.0.0.1:8138/.git/config").status == 404
    assert (
        page.request.get(
            "http://127.0.0.1:8138/library/dogs-of-war/manifest.json"
        ).status
        == 404
    )
    assert not errors, errors
    b.close()
