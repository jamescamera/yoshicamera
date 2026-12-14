"""Run from the project root with the same Chromium setup as studio.py."""
import os
import struct
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer

from playwright.sync_api import expect, sync_playwright
from studio import Handler


def download(page, selector):
    with page.expect_download(timeout=30000) as d:
        page.locator(selector).tap()
    return d.value.path().read_bytes()


def size(png):
    assert png.startswith(b"\x89PNG")
    return struct.unpack(">II", png[16:24])


def test_lab(browser, url):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url)
    expect(page.locator("#rack button")).to_have_count(54)
    page.locator("#railGrid").tap()
    page.locator("#packsToggle").tap()
    expect(page.locator("#packGrid strong")).to_have_count(7)
    page.locator("#packGrid strong", has_text="Physics").tap()
    expect(page.locator("#rack button")).to_have_count(5)
    expect(page.locator("#hName")).to_have_text("Gravity")
    page.locator("#prev").tap()
    expect(page.locator("#hName")).to_have_text("Rosette")
    page.keyboard.press("ArrowRight")
    expect(page.locator("#hName")).to_have_text("Gravity")
    page.locator("#dialPick").tap()
    expect(page.locator("#dialPick")).to_contain_text("Threshold")
    wheel = page.locator("#qOne")
    pos = wheel.bounding_box()
    initial = int(wheel.input_value())
    x, y = pos["x"] + 60, pos["y"] + 16
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x + 20, y, steps=5)
    page.mouse.up()
    assert int(wheel.input_value()) > initial
    page.locator("#railGrid").tap()
    page.locator("#ejectPack").tap()
    expect(page.locator("#rack button")).to_have_count(54)
    page.locator("#bLab").tap()
    expect(page.locator("#labGrid button:enabled")).to_have_count(12)
    assert size(download(page, "#labAction")) == (1200, 1760)
    page.keyboard.press("ArrowRight")
    expect(page.locator("#hName")).to_have_text("Gravity")
    for w, h in [(320, 568), (844, 390), (1366, 865), (390, 844)]:
        page.set_viewport_size({"width": w, "height": h})
        expect(page.locator("#labPrimary")).to_be_in_viewport()
        assert page.evaluate("labBody.scrollWidth <= labBody.clientWidth + 1")
    page.locator("#labSecondary").tap()
    for n in (1, 2):
        page.locator("#labGrid button").nth(n).tap()
    page.locator("#labPrimary").tap()
    expect(page.locator("#hName")).to_have_text("Stack")
    expect(page.locator("#hSub")).to_contain_text("Gravity → Mercury")
    saved = download(page, "#bShot")
    assert size(saved) == (1024, 1024)
    expect(page.locator("#bLab em")).to_have_text("1")
    page.locator("#bLab").tap()
    page.locator("#labGrid button").tap()
    page.locator("#labZoom").tap()
    expect(page.locator("#labMount")).to_have_class("actual")
    assert download(page, "#labPrimary") == saved
    page.locator("#labSource").tap()
    original = download(page, "#labPrimary")
    assert size(original) == (1024, 1024) and original != saved
    page.locator("#labRedo").tap()
    expect(page.locator("#labGrid button:enabled")).to_have_count(12)
    page.locator("#labGrid button").first.tap()
    page.locator("#labPrimary").tap()
    expect(page.locator("#hName")).to_have_text("Gamut")
    page.set_input_files("#fPick", "icon-192.png")
    expect(page.locator("#stage")).to_be_visible()
    expect(page.locator("#toast")).to_contain_text("192×192")
    assert size(download(page, "#bShot")) == (192, 192)
    expect(page.locator("#bLab em")).to_have_text("2")
    page.locator("#bLab").tap()
    page.locator("#labGrid button").first.tap()
    page.locator("#labSource").tap()
    assert download(page, "#labPrimary") == Path("icon-192.png").read_bytes()
    page.locator("#labAction").tap()
    expect(page.locator("#labGrid button")).to_have_count(1)
    with page.expect_file_chooser() as picker:
        page.locator("#labSecondary").tap()
    picker.value.set_files("icon-512.png")
    expect(page.locator("#labCaption")).to_contain_text("512 × 512")
    expect(page.locator("#labGrid button:enabled")).to_have_count(12)
    page.locator("#labGrid button").nth(1).tap()
    page.locator("#labPrimary").tap()
    expect(page.locator("#hName")).to_have_text("Gravity")
    assert size(download(page, "#bShot")) == (512, 512)
    page.reload()
    expect(page.locator("#bLab em")).to_be_hidden()
    assert not errors, errors
    page.close()


def test_studio(browser, url):
    # A synthetic Android phone with 8 GB of memory and an 11 MP lens.
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True,
                            user_agent="Mozilla/5.0 (Linux; Android 15) Chrome/142.0 Mobile")
    page.add_init_script("""Object.defineProperty(navigator,'deviceMemory',{value:8});""")
    page.goto(url + "#melt")
    expect(page.locator("#hName")).to_have_text("Melt")
    page.evaluate("""() => {
      const preview = document.createElement('canvas');
      preview.width=960; preview.height=720;
      const ctx=preview.getContext('2d');
      setInterval(()=>ctx.fillRect(0,0,960,720),100);
      navigator.mediaDevices.getUserMedia=async()=>preview.captureStream(10);
      window.ImageCapture=class {
        async takePhoto(){
          const c=document.createElement('canvas');
          c.width=3840;c.height=2880;
          const x=c.getContext('2d');
          x.fillStyle='orange';x.fillRect(0,0,c.width,c.height);
          return new Promise(resolve=>c.toBlob(resolve,'image/jpeg',.95));
        }
      }
    }""")
    page.locator("#bStart").tap()
    expect(page.locator("#source")).to_have_text("Live")
    page.locator("#bSetup").tap()
    page.locator("[aria-controls=savePane]").tap()
    expect(page.locator("#qualityInfo")).to_contain_text("8.5 MP")
    page.locator("#quality").tap()
    expect(page.locator("#qualityInfo")).to_contain_text("12 MP")
    page.locator("#bClose").tap()
    page.set_viewport_size({"width": 390, "height": 760})
    page.wait_for_timeout(200)
    width, height = size(download(page, "#bShot"))
    assert height == 2880 and width*height > 8500000, (width, height)
    expect(page.locator("#bLab em")).to_have_text("1")
    page.locator("#bLab").tap()
    page.locator("#labGrid button").tap()
    page.locator("#labSource").tap()
    expect(page.locator("#labCaption")).to_contain_text("3840 × 2880")
    assert download(page, "#labPrimary").startswith(b"\xff\xd8")
    page.close()


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        base = "http://127.0.0.1:%s/" % server.server_port
        test_lab(browser, base)
        test_studio(browser, base)
        browser.close()
        server.shutdown()
        print("Darkroom and Studio tests passed")
