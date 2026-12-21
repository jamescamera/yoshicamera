"""Swiping, instant switching, search and the back gesture."""
import os
from http.server import ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import expect, sync_playwright
from studio import Handler


def check(browser, base):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.add_init_script("""if (window.CloseWatcher) {
        const Real = CloseWatcher;
        window.CloseWatcher = class extends Real {
            constructor() { super(); window.lastWatcher = this; }
        };
    }""")
    page.goto(base + "#ink")
    name, peek = page.locator("#hName"), page.locator("#peek")
    expect(name).to_have_text("Ink")
    expect(page.locator("#bShot")).to_be_enabled()

    # A slow drag previews the next camera and can be taken back.
    page.mouse.move(280, 250)
    page.mouse.down()
    page.mouse.move(200, 250, steps=4)
    expect(peek).to_have_class("on")
    page.mouse.move(120, 250, steps=4)
    expect(peek).to_have_class("on armed")
    expect(peek).to_have_text("Facet")
    page.mouse.move(270, 250, steps=4)
    page.wait_for_timeout(350)
    page.mouse.up()
    expect(name).to_have_text("Ink")
    page.mouse.move(280, 250)
    page.mouse.down()
    page.mouse.move(120, 250, steps=4)
    page.mouse.up()
    expect(name).to_have_text("Facet")
    page.wait_for_function("getComputedStyle(document.getElementById('stage')).translate.startsWith('0px')")

    # Quick steps are named at once, and other controls act on that camera.
    page.goto(base + "#gamut")
    assert page.evaluate("""() => {
        for (let i=0; i<3; i++) document.getElementById('next').click();
        const seen = document.getElementById('hName').textContent;
        document.getElementById('qDice').click();
        return [seen, document.getElementById('camName').textContent];
    }""") == ["Ping", "Ping"]

    # Resizing wipes the canvas. It must be painted again before it is shown.
    assert page.evaluate("""() => {
        window.dispatchEvent(new Event('resize'));
        const c = document.createElement('canvas');
        c.width = c.height = 8;
        const x = c.getContext('2d');
        x.drawImage(document.getElementById('stage'), 0, 0, 8, 8);
        return x.getImageData(0, 0, 8, 8).data.some((v, i) => i%4 < 3 && v);
    }""")

    page.locator("#railGrid").tap()
    page.locator("#search").fill("ink")
    page.locator("#search").press("Enter")
    expect(name).to_have_text("Ink")

    if page.evaluate("!!window.lastWatcher"):
        for opener, panel, state in [("#railGrid", "#launch", "on"), ("#bSetup", "#sheet", "on"),
                                     ("#expand", "body", "expanded")]:
            page.locator(opener).tap()
            assert state in page.locator(panel).get_attribute("class").split()
            page.evaluate("window.lastWatcher.requestClose()")
            assert state not in page.locator(panel).get_attribute("class").split()
    assert not errors, errors
    page.close()


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        check(browser, "http://127.0.0.1:%s/" % server.server_port)
        browser.close()
        server.shutdown()
        print("Feel tests passed")
