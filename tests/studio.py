"""Run from the project root with Python Playwright and Chromium installed."""
import base64
import os
import struct
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_collection(browser, url):
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.add_init_script("""if (!localStorage.getItem('yoshi.state.v1'))
        localStorage.setItem('yoshi.state.v1', JSON.stringify({
        cam:'onebit', mix:5, pins:['colony','gravity'],
        v:{stack:{first:'potato', second:'thread'}}
    }))""")
    page.goto(url)
    expect(page.locator("#hName")).to_have_text("One Bit")
    expect(page.locator("#qMix")).to_have_value("5")
    page.goto(url + "#gravity")
    expect(page.locator("#qMix")).to_have_value("100")
    page.locator("#qMix").press("Home")
    page.goto(url + "#ping")
    expect(page.locator("#qMix")).to_have_value("100")
    page.reload()
    page.goto(url + "#gravity")
    expect(page.locator("#qMix")).to_have_value("0")
    page.goto(url + "#onebit")
    expect(page.locator("#qMix")).to_have_value("5")

    retired = {"colony":"turf", "lifeform":"turf", "pareidolia":"rosette",
               "potato":"vhs", "thread":"tide", "bokeh":"prism"}
    for old, new in retired.items():
        page.goto(url + "#" + old)
        expect(page).to_have_url(url + "#" + new)
        expect(page.locator("#hName")).to_have_text(new, ignore_case=True)
    page.goto(url + "#stack")
    selectors = page.locator("#ctrls select")
    expect(selectors.nth(0)).to_have_value("ink")
    expect(selectors.nth(1)).to_have_value("vhs")
    assert retired.keys().isdisjoint(selectors.locator("option").evaluate_all("opts=>opts.map(o=>o.value)"))
    names = page.locator("#rack button span").all_text_contents()
    assert len(set(names)) == 51 and retired.keys().isdisjoint(n.lower() for n in names)
    page.locator("#railGrid").tap()
    expect(page.locator("#launchGrid .tile")).to_have_count(51)
    expect(page.locator(".tile.pinned")).to_have_count(1)
    expect(page.locator(".tile.pinned")).to_contain_text("Gravity")
    page.locator("#packsToggle").tap()
    for pack, count in [("Oddities",7), ("Chroma",4), ("Press",5), ("Physics",5),
                        ("Time",4), ("Chaos",5), ("Lucky",5)]:
        page.locator("#packGrid strong", has_text=pack).tap()
        expect(page.locator("#rack button")).to_have_count(count)
        if pack == "Chroma":
            expect(page.locator("#rack button").last).to_have_text("Stain")
        page.locator("#railGrid").tap()
    page.locator("#ejectPack").tap()
    expect(page.locator("#rack button")).to_have_count(51)
    # Saving Stain at partial Mix used to overwrite the whole print with the original.
    page.goto(url + "#stain")
    page.set_input_files("#fPick", "assets/studio.webp")
    expect(page.locator("#source")).to_have_text("Photo")
    prints = []
    for amount in [0, 50, 100]:
        page.locator("#qMix").evaluate("""(el, n) => {
            el.value = n;
            el.dispatchEvent(new Event('input', {bubbles:true}));
        }""", amount)
        with page.expect_download(timeout=30000) as download:
            page.locator("#bShot").tap()
        prints.append(download.value.path().read_bytes())
    assert len(set(prints)) == 3
    assert not errors, errors
    page.close()


def check_studio(browser, url):
    context = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url)
    page.wait_for_function("document.querySelectorAll('#rack button').length===51")
    assert page.evaluate("document.getElementById('vid').srcObject === null")
    page.evaluate("navigator.serviceWorker.ready.then(() => true)")
    context.set_offline(True)
    page.reload()
    expect(page.locator("#rack button")).to_have_count(51)
    assert page.evaluate("fetch('assets/cameras.webp').then(r=>r.ok)")
    assert page.evaluate("fetch('assets/collection.webp').then(r=>r.ok)")
    assert page.evaluate("fetch('assets/gestures.webp').then(r=>r.ok)")
    assert page.evaluate("fetch('assets/oddities.webp').then(r=>r.ok)")
    assert page.evaluate("fetch('assets/stutter.webp').then(r=>r.ok)")
    assert page.evaluate("fetch('assets/nest.webp').then(r=>r.ok)")
    for camera in ("Melt", "Rush", "Mercury", "Rip"):
        page.goto(url + "#" + camera.lower())
        expect(page.locator("#hName")).to_have_text(camera)
        # Compare small samples from the stage before and after touching it.
        sample = """() => {
            const c = document.createElement('canvas');
            c.width = c.height = 32;
            const x = c.getContext('2d');
            x.drawImage(document.querySelector('#stage'),0,0,32,32);
            return Array.from(x.getImageData(0,0,32,32).data);
        }"""
        before = page.evaluate(sample)
        box = page.locator("#frame").bounding_box()
        page.touchscreen.tap(box["x"]+box["width"]*.7, box["y"]+box["height"]*.25)
        distance = """original => {
            const data = (""" + sample + """)();
            return data.reduce((sum,c,i)=>sum+Math.abs(c-original[i]),0)/data.length;
        }"""
        page.wait_for_function("a => (" + distance + ")(a)>2", arg=before)
        page.locator("#qReset").tap()
        page.wait_for_function("a => (" + distance + ")(a)<1", arg=before)
    page.locator("#advance").tap()
    expect(page.locator("#advance")).to_have_text("Start over")
    page.goto(url + "#melt")
    page.goto(url + "#rip")
    expect(page.locator("#advance")).to_have_text("Freeze print")
    page.goto(url + "#trichrome")
    expect(page.locator("#advance")).to_have_text("Lock red")
    page.locator("#advance").tap()
    expect(page.locator("#advance")).to_have_text("Lock green")
    page.locator("#retake").tap()
    expect(page.locator("#advance")).to_have_text("Lock red")
    page.locator("#qDice").tap()
    page.locator("#quickUndo").tap()
    expect(page.locator("#quickUndo")).to_be_hidden()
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
    page.locator("[data-filter=fresh]").tap()
    expect(page.locator(".tile:visible")).to_have_count(5)
    page.locator("[data-filter=all]").tap()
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
    page.locator("[aria-controls=infoPane]").tap()
    page.locator("#remember").click()
    page.locator("#bClose").click()
    page.set_input_files("#fPick", "icon-192.png")
    expect(page.locator("#source")).to_have_text("Photo")
    with page.expect_download() as download:
        page.locator("#bShot").tap()
    assert download.value.path().read_bytes().startswith(b"\x89PNG")
    page.reload()
    expect(page.locator("#rack button")).to_have_count(51)
    assert page.evaluate("localStorage.getItem('yoshi.thumbs.v1')===null")
    assert page.evaluate("JSON.parse(localStorage.getItem('yoshi.state.v1')).pins.includes('vhs')")
    assert not errors, errors
    context.close()


def check_adjust(browser, url):
    context = browser.new_context(viewport={"width": 382, "height": 877}, has_touch=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url + "#onebit")
    expect(page.locator("#hName")).to_have_text("One Bit")
    before = page.locator("#stage").bounding_box()
    page.locator("#bSetup").tap()
    assert before == page.locator("#stage").bounding_box()
    for w,h in [(320,568), (382,877), (844,390), (1366,865), (390,844)]:
        page.set_viewport_size({"width":w, "height":h})
        page.wait_for_function("""() => {
            const box = id => document.getElementById(id).getBoundingClientRect();
            const p = box('stage'), s = box('sheet');
            return s.width > 240 && s.height > 180 &&
              (p.bottom <= s.top || p.right <= s.left) &&
              s.bottom <= innerHeight+1 && s.right <= innerWidth+1;
        }""")
    page.locator("#compare").hover()
    page.mouse.down()
    expect(page.locator("#original")).to_be_visible()
    page.mouse.up()
    for name in ("sourcePane", "savePane", "infoPane", "lookPane"):
        page.locator("[aria-controls="+name+"]").tap()
        expect(page.locator("#"+name)).to_be_visible()
    page.locator("#ctrls input").first.press("ArrowRight")
    expect(page.locator("#sheet")).to_have_css("opacity","1")
    page.locator("#bClose").tap()
    page.locator("#qMix").press("Home")
    page.goto(url + "#gamut")
    expect(page.locator("#qMix")).to_have_value("100")
    page.locator("#bSetup").tap()
    expect(page.locator("#ctrls .on").first).to_have_text("Classic")
    # Use a small imported fixture to inspect every colour in the actual PNG.
    page.locator("#bClose").tap()
    page.set_input_files("#fPick", "icon-192.png")
    expect(page.locator("#source")).to_have_text("Photo")
    page.locator("#bSetup").tap()
    chroma = []
    for name in ("Classic", "Vivid", "Electric"):
        page.locator("#ctrls").get_by_text(name, exact=True).tap()
        with page.expect_download() as download:
            page.locator("#sheetShot").tap()
        data = download.value.path().read_bytes()
        assert data.startswith(b"\x89PNG")
        distinct, spread = page.evaluate("""async encoded => {
            const im = new Image();
            im.src = 'data:image/png;base64,' + encoded;
            await im.decode();
            const canvas = document.createElement('canvas');
            canvas.width = im.width;
            canvas.height = im.height;
            const ctx = canvas.getContext('2d');
            ctx.drawImage(im,0,0);
            const d = ctx.getImageData(0,0,im.width,im.height).data;
            let total = 0;
            for(let i=0;i<d.length;i+=4) {
                total += Math.max(d[i],d[i+1],d[i+2])-Math.min(d[i],d[i+1],d[i+2]);
            }
            return [new Set(new Uint32Array(d.buffer)).size, total/(d.length/4)];
        }""", base64.b64encode(data).decode())
        assert distinct == 192*192, (name,distinct)
        chroma.append(spread)
    assert chroma[0] < chroma[1] < chroma[2], chroma
    # Even the coarsest live grid must keep the original file dimensions.
    page.get_by_label("Preview grid", exact=True).press("Home")
    # Hold the encoder past the moment when the viewfinder should clear.
    page.evaluate("""() => {
        const original = HTMLCanvasElement.prototype.toBlob;
        HTMLCanvasElement.prototype.toBlob = function(cb, ...args) {
            HTMLCanvasElement.prototype.toBlob = original;
            original.call(this, blob => {window.releasePrint = () => cb(blob)}, ...args);
        };
    }""")
    with page.expect_download() as downloaded:
        page.locator("#sheetShot").tap()
        page.wait_for_function("typeof window.releasePrint === 'function'")
        expect(page.locator("#proofName")).to_have_text("Gamut")
        expect(page.locator("#proofText")).to_have_text("Developing")
        page.wait_for_function("""() => {
            const rect = id => document.getElementById(id).getBoundingClientRect();
            const paper = rect('proofPaper'), slot = rect('printer');
            return paper.top > rect('viewer').top &&
                paper.width < slot.width*.84 &&
                Math.abs((paper.left+paper.right)-(slot.left+slot.right)) < 2 &&
                Math.abs(paper.bottom-slot.top-9) < 1;
        }""", timeout=1800)
        expect(page.locator("#proof")).to_be_hidden(timeout=1700)
        expect(page.locator("#saveLamp")).to_be_visible()
        page.set_viewport_size({"width":844, "height":390})
        expect(page.locator("#saveLamp")).to_be_in_viewport()
        page.set_viewport_size({"width":390, "height":844})
        page.evaluate("window.releasePrint()")
    data = downloaded.value.path().read_bytes()
    assert data.startswith(b"\x89PNG")
    assert struct.unpack(">II", data[16:24]) == (192,192)
    expect(page.locator("#saveLamp")).to_be_hidden()
    expect(page.locator("#proof")).to_be_hidden()
    page.get_by_label("Mix %", exact=True).press("ArrowLeft")
    page.locator("#bClose").tap()
    expect(page.locator("#qMix")).to_have_value("99")
    page.goto(url + "#onebit")
    expect(page.locator("#qMix")).to_have_value("0")
    assert not errors, errors
    context.close()


def check_live_pixels(browser, url):
    # Small phone viewport with a controlled 4:3 video feed. Exercise the
    # fallback available even on browsers without a hardware still API.
    context = browser.new_context(viewport={"width": 390, "height": 844},
                                  user_agent="Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile",
                                  has_touch=True, device_scale_factor=3)
    page = context.new_page()
    page.add_init_script("Object.defineProperty(navigator, 'deviceMemory', {value:8})")
    page.goto(url + "#onebit")
    expect(page.locator("#hName")).to_have_text("One Bit")
    page.evaluate("""() => {
        window.ImageCapture = undefined;
        navigator.mediaDevices.getUserMedia = async ({video}) => {
            window.requestedWidth = video.width.ideal;
            const c = document.createElement('canvas');
            c.width = 1280;
            c.height = 960;
            const ctx = c.getContext('2d');
            const paint = () => {
                ctx.fillStyle = 'white';
                ctx.fillRect(0,0,640,960);
                ctx.fillStyle = 'black';
                ctx.fillRect(640,0,640,960);
            };
            paint();
            setInterval(paint, 80);
            return c.captureStream(12);
        };
    }""")
    page.locator("#bStart").tap()
    expect(page.locator("#source")).to_have_text("Live")
    assert page.evaluate("window.requestedWidth") >= 1600
    for camera in ("Gamut", "One Bit", "ASCII Deluxe", "Tide", "Melt", "Rush", "Mercury", "Rip",
                   "Heist", "Ping", "Scrawl", "Hunt", "Stutter"):
        page.locator("#rack").get_by_text(camera, exact=True).tap()
        with page.expect_download() as download:
            page.locator("#bShot").tap()
        data = download.value.path().read_bytes()
        header = data[:24]
        assert header.startswith(b"\x89PNG")
        w, h = struct.unpack(">II", header[16:24])
        if camera != "Tide":
            assert max(w,h) <= 1280 and min(w,h) == 960, (w,h)
            # A skipped preview frame must never produce a transparent still.
            assert page.evaluate("""async encoded => {
                const image = new Image();
                image.src = 'data:image/png;base64,' + encoded;
                await image.decode();
                const ctx = document.createElement('canvas').getContext('2d');
                ctx.drawImage(image, 0, 0, 1, 1);
                return ctx.getImageData(0,0,1,1).data[3] > 0;
            }""", base64.b64encode(data).decode())
        else:
            assert w * h >= 375000, (w,h)
            assert [w,h] == page.locator("#stage").evaluate("c => [c.width,c.height]")
    # A larger 4:3 photo should be used. A 16:9 photo would change the crop.
    page.evaluate("""() => {
        window.ImageCapture = class {
            async getPhotoCapabilities() {
                return {imageWidth:{max:3264}, imageHeight:{max:2448}};
            }
            async takePhoto(opts) {
                window.photoOptions = opts;
                if (window.rejectOptions && opts) throw new Error("unsupported");
                if (window.rejectOptions) {
                    // Simulate a slow lens delivering just past the old timeout.
                    await new Promise(resolve => setTimeout(resolve, 2700));
                    return window.highResStill;
                }
                const c = document.createElement('canvas');
                c.width = window.stillWidth || 2560;
                c.height = window.stillHeight;
                const x=c.getContext('2d');
                x.fillRect(0,0,c.width,c.height);
                x.fillStyle='white';
                for(let i=0;i<c.width;i+=2) x.fillRect(i,0,1,32);
                const blob = await new Promise(resolve => c.toBlob(resolve));
                if (c.width === 3264) window.highResStill = blob;
                return blob;
            }
        };
    }""")
    page.locator("#rack").get_by_text("One Bit", exact=True).tap()
    for height in (1920, 1440):
        page.evaluate("h => window.stillHeight = h", height)
        with page.expect_download() as download:
            page.locator("#bShot").tap()
        with download.value.path().open("rb") as png:
            w, h = struct.unpack(">II", png.read(24)[16:24])
        if height == 1920:
            assert 960 < h <= height, (w,h)
        else:
            assert h == 960, (w,h)
    # Verify a detailed sensor shot survives the crop and the background sort.
    page.goto(url + "#gamut")
    page.evaluate("window.stillWidth = 3264; window.stillHeight = 2448")
    with page.expect_download(timeout=30000) as download:
        page.locator("#bShot").tap()
    assert page.evaluate("window.photoOptions") == {"imageWidth":3264, "imageHeight":2448}
    with download.value.path().open("rb") as png:
        w, h = struct.unpack(">II", png.read(24)[16:24])
    assert w*h > 3400000 and h == 2448, (w,h)
    page.goto(url + "#melt")
    page.evaluate("window.rejectOptions = true")
    with page.expect_download() as download:
        page.locator("#bShot").tap()
    data = download.value.path().read_bytes()
    size = struct.unpack(">II", data[16:24])
    assert size == (w,h), (size,(w,h),page.locator("#toast").text_content())
    # Melt leaves the upper edge untouched. At native size the two
    # neighbouring columns should be black and white, never both grey.
    assert page.evaluate("""async encoded => {
        const image = new Image();
        image.src = 'data:image/png;base64,' + encoded;
        await image.decode();
        const c = document.createElement('canvas').getContext('2d');
        c.drawImage(image, 0, 0);
        const pixels = c.getImageData(0,0,2,1).data;
        return Math.abs(pixels[0]-pixels[4]) > 245;
    }""", base64.b64encode(data).decode())
    context.close()


if __name__ == "__main__":
    assert Path("index.html").exists()
    with ThreadingHTTPServer(("127.0.0.1",0), Handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        check_collection(browser, "http://127.0.0.1:%s/" % server.server_port)
        check_studio(browser, "http://127.0.0.1:%s/" % server.server_port)
        check_adjust(browser, "http://127.0.0.1:%s/" % server.server_port)
        check_live_pixels(browser, "http://127.0.0.1:%s/" % server.server_port)
        browser.close()
        server.shutdown()
        print("Studio smoke tests passed")
