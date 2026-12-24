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
    }""") == ["Stutter", "Stutter"]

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


def check_noon(browser, base):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    halves = """() => {
        const c = document.createElement('canvas');
        c.width = 40; c.height = 40;
        const x = c.getContext('2d');
        x.imageSmoothingQuality = 'high';
        x.drawImage(document.getElementById('stage'), 0, 0, 40, 40);
        const mean = at => { const d = x.getImageData(at, 4, 12, 32).data; let s = 0;
            for (let i=0; i<d.length; i+=4) s += d[i]+d[i+1]+d[i+2]; return s/(d.length*.75); };
        return [mean(4), mean(24)];
    }"""
    make = """right => {
        const c = document.createElement('canvas');
        c.width = c.height = 480;
        const x = c.getContext('2d');
        x.fillStyle = '#eee'; x.fillRect(0, 0, 480, 480);
        x.fillStyle = '#222'; x.fillRect(right?240:0, 0, 240, 480);
        return c.toDataURL().split(',')[1];
    }"""
    def load(right):
        page.set_input_files("#fPick", {"name": "half.png", "mimeType": "image/png",
                                        "buffer": base64.b64decode(page.evaluate(make, right))})
        expect(page.locator("#source")).to_have_text("Photo")
        page.wait_for_timeout(300)
    def sun(where):
        box = page.locator("#frame").bounding_box()
        page.touchscreen.tap(box["x"]+box["width"]*where, box["y"]+box["height"]*.4)
        page.wait_for_timeout(250)
        return page.evaluate(halves)

    page.goto(base + "#noon")
    expect(page.locator("#bShot")).to_be_enabled()
    load(False)
    left, right = page.evaluate(halves)
    assert right > left+60, (left, right)
    page.locator("#advance").tap()
    expect(page.locator("#hSub")).to_contain_text("pm")
    load(True)
    page.wait_for_timeout(1200)
    # One sheet: evening is the new photo, morning the kept one, noon neither.
    left, right = sun(.88)
    assert left > right+60, (left, right)
    left, right = sun(.12)
    assert right > left+60, (left, right)
    with page.expect_download(timeout=30000) as download:
        page.locator("#bShot").tap()
    assert download.value.path().read_bytes().startswith(b"\x89PNG")
    page.wait_for_timeout(300)
    left, right = sun(.5)
    assert abs(left-right) < 3 and left > 225, (left, right)
    expect(page.locator("#hSub")).to_contain_text("12:00 pm")
    # A day moves by itself, even over a still photo.
    page.locator("#ctrls button", has_text="A day").evaluate("b => b.click()")
    first = page.locator("#hSub").text_content()
    page.wait_for_function("t => document.getElementById('hSub').textContent !== t", arg=first)
    assert not errors, errors
    page.close()


def check_nest(browser, base):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(base + "#nest")
    expect(page.locator("#bShot")).to_be_enabled()
    page.wait_for_timeout(300)
    pixels = "() => document.getElementById('stage').toDataURL()"
    readout = page.locator("#hSub")
    whole = page.evaluate(pixels)
    expect(readout).to_contain_text("1,296 of itself")
    box = page.locator("#frame").bounding_box()
    at = lambda x, y: (box["x"]+box["width"]*x, box["y"]+box["height"]*y)

    # One tap falls one level, and the tile it lands on is the same picture.
    page.touchscreen.tap(*at(.3, .6))
    page.wait_for_function("was => document.getElementById('stage').toDataURL() !== was", arg=whole)
    page.wait_for_function("was => document.getElementById('stage').toDataURL() === was", arg=whole)
    expect(readout).to_contain_text("1 deep")
    page.wait_for_timeout(400)
    assert page.evaluate(pixels) == whole

    # Dragging down climbs back out, through the start and beyond it.
    for depth in ["1,296 of itself", "1 out"]:
        page.mouse.move(*at(.5, .15))
        page.mouse.down()
        page.mouse.move(*at(.5, .8), steps=12)
        page.mouse.up()
        expect(readout).to_contain_text(depth)
        page.wait_for_timeout(300)
    page.wait_for_function("was => document.getElementById('stage').toDataURL() === was", arg=whole)
    page.locator("#qReset").tap()
    expect(readout).to_contain_text("1,296 of itself")
    assert page.evaluate(pixels) == whole

    # Forever moves by itself, even over a still photo, and can be saved mid-fall.
    page.locator("#ctrls button", has_text="Forever").evaluate("b => b.click()")
    page.wait_for_function("parseInt(document.getElementById('hSub').textContent) === 2", timeout=60000)
    with page.expect_download(timeout=30000) as download:
        page.locator("#bShot").tap()
    assert download.value.path().read_bytes().startswith(b"\x89PNG")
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
        check_noon(browser, base)
        check_nest(browser, base)
        check_effects(browser, base)
        browser.close()
        server.shutdown()
        print("Feel tests passed")
