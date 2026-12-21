"""Swiping, instant switching, search, the back gesture and effect regressions."""
import base64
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


def check_panels(browser, base):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(base + "#ink")
    expect(page.locator("#bShot")).to_be_enabled()
    for opener, bar, panel in [("#railGrid", "#launchTop", "#launch"), ("#bSetup", "#sheetTop", "#sheet")]:
        on = "() => document.querySelector('%s').classList.contains('on')" % panel
        page.locator(opener).tap()
        page.wait_for_timeout(400)
        box = page.locator(bar).bounding_box()
        x, y = box["x"]+box["width"]*.45, box["y"]+8
        # A slow, short pull springs back. A long one puts the panel away.
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x, y+40, steps=4)
        page.wait_for_timeout(200)
        page.mouse.up()
        page.wait_for_timeout(350)
        assert page.evaluate(on)
        assert abs(page.locator(bar).bounding_box()["y"]-box["y"]) < 1
        page.mouse.move(x, y)
        page.mouse.down()
        page.mouse.move(x, y+180, steps=6)
        page.mouse.up()
        page.wait_for_function("() => !(" + on + ")()")
        page.locator(opener).tap()
        page.wait_for_timeout(400)
        assert abs(page.locator(bar).bounding_box()["y"]-box["y"]) < 1
        page.keyboard.press("Escape")
        assert not page.evaluate(on)

    # Steering a still may render a draft, but letting go restores the detail.
    page.goto(base + "#rip")
    expect(page.locator("#hName")).to_have_text("Rip")
    pixels = "() => document.getElementById('stage').toDataURL()"
    box = page.locator("#frame").bounding_box()
    x, y = box["x"]+box["width"]*.6, box["y"]+box["height"]*.5
    page.mouse.move(x-60, y-40)
    page.mouse.down()
    page.mouse.move(x, y, steps=5)
    page.mouse.up()
    page.wait_for_timeout(400)
    dragged = page.evaluate(pixels)
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.up()
    page.wait_for_timeout(400)
    assert page.evaluate(pixels) == dragged
    assert not errors, errors
    page.close()


def check_effects(browser, base):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    # Mean brightness of the dark left half and the bright right half.
    halves = """() => {
        const c = document.createElement('canvas');
        c.width = 2; c.height = 1;
        const x = c.getContext('2d');
        x.imageSmoothingQuality = 'high';
        x.drawImage(document.getElementById('stage'), 0, 0, 2, 1);
        const d = x.getImageData(0, 0, 2, 1).data;
        return [d[0]+d[1]+d[2], d[4]+d[5]+d[6]];
    }"""
    page.goto(base + "#ascii")
    expect(page.locator("#bShot")).to_be_enabled()
    photo = page.evaluate("""() => {
        const c = document.createElement('canvas');
        c.width = c.height = 400;
        const x = c.getContext('2d');
        x.fillStyle = '#333'; x.fillRect(0, 0, 400, 400);
        x.fillStyle = '#ccc'; x.fillRect(200, 0, 200, 400);
        return c.toDataURL().split(',')[1];
    }""")
    page.set_input_files("#fPick", {"name": "halves.png", "mimeType": "image/png",
                                    "buffer": base64.b64decode(photo)})
    expect(page.locator("#source")).to_have_text("Photo")
    for style in ["Classic", "Block", "Deluxe", "Binary"]:
        page.locator("#ctrls button", has_text=style).evaluate("b => b.click()")
        page.wait_for_timeout(500)
        dark, light = page.evaluate(halves)
        assert light > dark + 15, (style, dark, light)

    # Ribbon opens on the scene, not on an empty black frame.
    page.evaluate("location.hash = 'ribbon'")
    expect(page.locator("#hName")).to_have_text("Ribbon")
    dark, light = page.evaluate(halves)
    assert dark > 90 and light > dark, (dark, light)
    assert not errors, errors
    page.close()


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        base = "http://127.0.0.1:%s/" % server.server_port
        check(browser, base)
        check_panels(browser, base)
        check_effects(browser, base)
        browser.close()
        server.shutdown()
        print("Feel tests passed")
