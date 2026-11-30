"""Check local reader pages offline at desktop/mobile sizes."""
import functools
import http.server
import json
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = ROOT.parent
OUT = ROOT / "qa"
OUT.mkdir(exist_ok=True)


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(
    ("127.0.0.1", 0), functools.partial(Handler, directory=str(WORKSPACE))
)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"
records = []
with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge")
    for relative in sys.argv[1:] or ["index.html"]:
        for width in [1280, 390]:
            page = browser.new_page(viewport={"width": width, "height": 1000})
            errors = []
            remote = []

            def route_request(route):
                if route.request.url.startswith((base, "data:", "blob:")):
                    route.continue_()
                else:
                    remote.append(route.request.url)
                    route.abort()

            page.route("**/*", route_request)
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(base + ROOT.name + "/" + relative, wait_until="networkidle")
            page.evaluate("async () => {await document.fonts.ready;}")
            data = page.evaluate("""() => ({
              words: document.body.innerText.split(/\\s+/).length,
              documentWidth: document.documentElement.scrollWidth,
              duplicates: [...document.querySelectorAll('[id]')].map(e=>e.id)
                .filter((id,i,all)=>all.indexOf(id)!==i),
              brokenImages: [...document.images].filter(e=>!e.naturalWidth).length,
              details: document.querySelectorAll('details').length
            })""")
            data.update(page=relative, width=width, pageErrors=errors,
                        remoteRequests=remote,
                        overflow=data["documentWidth"] > width + 1)
            stem = relative.replace("/", "-").removesuffix(".html") + f"-{width}"
            page.screenshot(path=str(OUT / (stem + "-top.png")))
            page.evaluate("scrollTo(0, document.body.scrollHeight/2)")
            page.screenshot(path=str(OUT / (stem + "-middle.png")))
            page.evaluate("scrollTo(0, document.body.scrollHeight)")
            page.screenshot(path=str(OUT / (stem + "-end.png")))
            records.append(data)
            page.close()
    browser.close()
server.shutdown()
report = {"scope": "Mechanical offline reader checks; no semantic guarantee", "records": records}
(OUT / "latest-render-check.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
raise SystemExit(any(r["overflow"] or r["pageErrors"] or r["duplicates"] or
                     r["brokenImages"] or r["remoteRequests"] for r in records))
