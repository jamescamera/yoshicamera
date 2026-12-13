"""Run from the project root with Python Playwright and Chromium installed."""
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_studio(browser, url):
    context = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url)
    page.wait_for_function("document.querySelectorAll('#rack button').length===41")
    assert page.evaluate("document.getElementById('vid').srcObject === null")
    page.evaluate("navigator.serviceWorker.ready.then(() => true)")
    context.set_offline(True)
    page.reload()
    expect(page.locator("#rack button")).to_have_count(41)
    assert page.evaluate("fetch('assets/cameras.webp').then(r=>r.ok)")
    context.set_offline(False)

    for w, h in [(320,568), (390,844), (844,390), (1366,865), (390,844)]:
        page.set_viewport_size({"width":w, "height":h})
        page.wait_for_function("""() => {
          const box = id => document.getElementById(id).getBoundingClientRect();
          return box('stage').width > 160 && box('stage').bottom <= box('panel').top+1 ||
            box('stage').height > 200 && box('stage').right <= box('panel').left+1;
        }""")
        assert page.evaluate("document.getElementById('bShot').getBoundingClientRect().bottom<=innerHeight+1")

    page.evaluate("""() => { navigator.mediaDevices.getUserMedia = async () => {
        throw new DOMException('Denied', 'NotAllowedError');
    }; }""")
    page.locator("#bStart").tap()
    expect(page.locator("#toast")).to_contain_text("blocked")
    expect(page.locator("#source")).to_have_text("Sample")
    expect(page.locator("#bShot")).to_be_enabled()
    page.locator("#railGrid").tap()
    page.fill("#search","VHS")
    expect(page.locator(".tile:visible")).to_have_count(1)
    page.locator(".tile:visible").tap()
    page.locator("#pin").tap()
    page.locator("#railGrid").tap()
    page.locator("[data-filter=pinned]").tap()
    expect(page.locator(".tile:visible")).to_have_count(1)
    page.keyboard.press("Escape")
    page.locator("#expand").tap()
    expect(page.locator("#bShot")).to_be_visible()
    page.keyboard.press("Escape")
    page.locator("#compare").hover()
    page.mouse.down()
    expect(page.locator("#original")).to_be_visible()
    page.mouse.up()
    expect(page.locator("#original")).to_be_hidden()
    page.locator("#qHold").click()
    page.locator("#next").click()
    expect(page.locator("#qHold")).to_have_text("Hold")
    page.locator("#bSetup").click()
    page.locator("#remember").click()
    page.locator("#bClose").click()
    page.set_input_files("#fPick", "icon-192.png")
    expect(page.locator("#source")).to_have_text("Photo")
    with page.expect_download() as download:
        page.locator("#bShot").tap()
    assert download.value.path().read_bytes().startswith(b"\x89PNG")
    page.reload()
    expect(page.locator("#rack button")).to_have_count(41)
    assert page.evaluate("localStorage.getItem('yoshi.thumbs.v1')===null")
    assert page.evaluate("JSON.parse(localStorage.getItem('yoshi.state.v1')).pins.includes('vhs')")
    assert not errors, errors
    context.close()


if __name__ == "__main__":
    assert Path("index.html").exists()
    with ThreadingHTTPServer(("127.0.0.1",0), Handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        check_studio(browser, "http://127.0.0.1:%s/" % server.server_port)
        browser.close()
        server.shutdown()
        print("Studio smoke tests passed")
