"""Browser tests for the four experimental cameras and shutter inputs."""
import base64
import os
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer
from playwright.sync_api import expect, sync_playwright
from studio import Handler
from darkroom import download, size


def check(browser, base):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(base + "#heist")
    expect(page.locator("#hName")).to_have_text("Heist")
    page.evaluate("navigator.serviceWorker.ready.then(() => true)")
    assert page.evaluate("fetch('assets/oddities.webp').then(x => x.ok)")
    page.locator("#railGrid").tap()
    page.locator("[data-filter=fresh]").tap()
    assert page.locator(".tile:visible b").all_inner_texts() == ["Heist", "Ping", "Scrawl", "Hunt"]
    page.locator("#packsToggle").tap()
    page.locator("#packGrid strong", has_text="Oddities").tap()
    expect(page.locator("#rack button")).to_have_count(4)

    # An opaque donor with a unique colour at every position. Change the
    # subject through the native-camera file input after banking this image.
    payload = page.evaluate("""() => {
      const c=document.createElement('canvas'); c.width=192; c.height=192;
      const g=c.getContext('2d'), im=g.createImageData(192,192);
      for(let i=0;i<192*192;i++) im.data.set([i%192,Math.floor(i/192),100,255],4*i);
      g.putImageData(im,0,0);
      return c.toDataURL().split(',')[1];
    }""")
    page.set_input_files("#fPick", {"name": "donor.png", "mimeType": "image/png",
                                    "buffer": base64.b64decode(payload)})
    expect(page.locator("#toast")).to_contain_text("donor")
    page.locator("#advance").tap()
    expect(page.locator("#advance")).to_have_text("Start over")
    page.locator("#bSetup").tap()
    page.locator("[aria-controls=sourcePane]").tap()
    with page.expect_file_chooser() as chooser:
        page.locator("#phoneShot").tap()
    assert chooser.value.element.get_attribute("capture") == "environment"
    chooser.value.set_files("icon-192.png")
    expect(page.locator("#toast")).to_contain_text("icon-192")
    expect(page.locator("#advance")).to_have_text("Start over")
    heist = download(page, "#bShot")
    assert size(heist) == (192, 192)
    assert page.evaluate("""async png => {
      const im=new Image(); im.src='data:image/png;base64,'+png; await im.decode();
      const c=document.createElement('canvas');c.width=c.height=192;
      const g=c.getContext('2d');g.drawImage(im,0,0);
      const data=g.getImageData(0,0,192,192).data, seen=new Set();
      let changed=0;
      for(let i=0;i<data.length;i+=4){
        if(data[i]>=192 || data[i+1]>=192 || data[i+2]!==100 || data[i+3]!==255) return false;
        const j=data[i]+192*data[i+1]; seen.add(j);
        if(j!==i/4) changed++;
      }
      return seen.size===192*192 && changed>35000;
    }""", base64.b64encode(heist).decode())

    page.locator("#next").tap()
    expect(page.locator("#hName")).to_have_text("Ping")
    before = download(page, "#bShot")
    box = page.locator("#frame").bounding_box()
    page.touchscreen.tap(box["x"]+100, box["y"]+130)
    after = download(page, "#bShot")
    assert size(after) == (192, 192) and before != after
    page.locator("#next").tap()
    expect(page.locator("#hName")).to_have_text("Scrawl")
    initial = download(page, "#bShot")
    page.mouse.move(box["x"]+80, box["y"]+100)
    page.mouse.down()
    page.mouse.move(box["x"]+165, box["y"]+215, steps=8)
    page.mouse.move(box["x"]+260, box["y"]+70, steps=8)
    page.mouse.up()
    expect(page.locator("#advance")).to_have_text("Clear ink")
    assert download(page, "#bShot") != initial
    page.locator("#retake").tap()
    assert download(page, "#bShot") == initial
    page.locator("#next").tap()
    expect(page.locator("#hName")).to_have_text("Hunt")
    page.locator("#advance").tap()
    expect(page.locator("#huntLens")).to_be_visible()
    for x, y in ((75, 100), (180, 135), (120, 209)):
        page.touchscreen.tap(box["x"]+x, box["y"]+y)
    page.wait_for_function("parseInt(document.querySelector('#advance').textContent)>0")
    page.locator("#advance").tap()
    expect(page.locator("#huntLens")).to_be_hidden()
    assert size(download(page, "#bShot")) == (192, 192)
    page.locator("#retake").tap()
    expect(page.locator("#huntLens")).to_be_visible()
    page.locator("#next").tap()
    expect(page.locator("#huntLens")).to_be_hidden()
    expect(page.locator("#hName")).to_have_text("Heist")
    expect(page.locator("#advance")).to_have_text("Steal pixels")

    # Simulate events delivered to a page. Physical buttons may be reserved by the OS.
    page.evaluate("""() => {
      window.clicks=0; bShot.addEventListener('click',()=>window.clicks++);
      window.key=(key,repeat=false)=>document.body.dispatchEvent(
        new KeyboardEvent('keydown',{bubbles:true,cancelable:true,key,repeat}));
    }""")
    assert page.evaluate("key('AudioVolumeUp')")
    page.locator("#bSetup").tap()
    page.locator("[aria-controls=sourcePane]").tap()
    page.locator("#armKeys").tap()
    assert page.evaluate("key('AudioVolumeDown')")
    page.locator("#bClose").tap()
    assert page.evaluate("clicks") == 0
    with page.expect_download():
        page.evaluate("key('AudioVolumeDown'); key('AudioVolumeDown',true)")
    with page.expect_download():
        page.keyboard.press("Enter")
    assert page.evaluate("clicks") == 2
    page.locator("#bLab").tap()
    assert page.evaluate("key('AudioVolumeUp')") and page.evaluate("clicks") == 2
    page.locator("#labClose").tap()
    assert not errors, errors
    page.close()


if __name__ == "__main__":
    assert Path("index.html").is_file()
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        check(browser, "http://127.0.0.1:%s/" % server.server_port)
        browser.close()
        server.shutdown()
        print("Oddities and shutter tests passed")
