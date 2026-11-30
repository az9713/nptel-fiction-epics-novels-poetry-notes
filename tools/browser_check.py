"""Check the rendered offline reader at desktop and mobile widths."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MEASURE = """() => ({
  pageOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
  duplicateIds: [...document.querySelectorAll('[id]')].map(e => e.id)
    .filter((id, i, all) => all.indexOf(id) !== i),
  brokenImages: [...document.images].filter(i => !(i.complete && i.naturalWidth > 0)).length,
  details: document.querySelectorAll('details').length,
  title: document.title
})"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base-url')
    parser.add_argument('--chrome')
    args = parser.parse_args()
    paths = [ROOT / 'index.html', ROOT / 'source-map.html'] + sorted((ROOT / 'chapters').glob('*.html'))
    failures, rows = [], []
    screenshots = ROOT / 'validation/screenshots'
    screenshots.mkdir(parents=True, exist_ok=True)

    def target(path):
        name = path.relative_to(ROOT).as_posix()
        if args.base_url:
            return args.base_url.rstrip('/') + '/' + name
        return path.as_uri()

    def local(url):
        return url.startswith(('file:', 'data:', 'blob:')) or bool(
            args.base_url and url.startswith(args.base_url.rstrip('/')))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chrome,
                                    ignore_default_args=['--hide-scrollbars'])
        for width, height in ((1440, 1000), (390, 844)):
            context = browser.new_context(viewport=dict(width=width, height=height),
                                          color_scheme='dark')
            page = context.new_page()
            events = []
            page.on('pageerror', lambda error: events.append(f'page error: {error}'))
            page.on('console', lambda message: message.type == 'error' and events.append(
                f'console error: {message.text}'))
            page.on('requestfailed', lambda request: local(request.url) and events.append(
                f'failed local request: {request.url} {request.failure}'))

            def route(request_route):
                if local(request_route.request.url):
                    request_route.continue_()
                else:
                    events.append(f'remote request: {request_route.request.url}')
                    request_route.abort()

            page.route('**/*', route)
            for path in paths:
                name = path.relative_to(ROOT).as_posix()
                before = len(events)
                response = page.goto(target(path), wait_until='load')
                if args.base_url and response and not response.ok:
                    failures.append(f'{name}: HTTP {response.status}')
                result = page.evaluate(MEASURE)
                # Every worked solution must open and close from its summary control.
                page.evaluate("() => document.querySelectorAll('details').forEach(d => { d.open = false; })")
                summaries = page.locator('details > summary')
                opened = 0
                for index in range(summaries.count()):
                    summaries.nth(index).click()
                    opened += page.evaluate(
                        '(i) => document.querySelectorAll("details > summary")[i].parentElement.open', index)
                closed = 0
                if summaries.count():
                    summaries.first.click()
                    closed = int(not page.evaluate(
                        '() => document.querySelector("details > summary").parentElement.open'))
                result.update(page=name, width=width, solutionsOpened=opened,
                              firstSolutionClosed=bool(closed),
                              events=events[before:])
                rows.append(result)
                if result['pageOverflow'] or result['duplicateIds'] or result['brokenImages']:
                    failures.append(f'{name} at {width}px: layout {result}')
                if opened != result['details'] or (result['details'] and not closed):
                    failures.append(f'{name} at {width}px: solution disclosure failed')
                if result['events']:
                    failures.append(f'{name} at {width}px: {result["events"]}')
                if name in ('index.html', 'chapters/01-genre.html', 'chapters/16-magical-realism.html'):
                    page.screenshot(path=str(screenshots / f'{path.stem}-{width}.png'))
            context.close()
        # Large text exposes overflow hidden at the default size; module 5 has a wide table.
        context = browser.new_context(viewport=dict(width=390, height=844), color_scheme='dark')
        page = context.new_page()
        page.goto(target(ROOT / 'chapters/05-novel-features.html'), wait_until='load')
        page.add_style_tag(content='body{font-size:24px!important}')
        large_text = page.evaluate(MEASURE)
        if large_text['pageOverflow']:
            failures.append(f'large text overflow: {large_text}')
        context.close()
        browser.close()
    report = dict(status='passed' if not failures else 'failed',
                  context='live' if args.base_url else 'offline file reader',
                  pages=len(paths), page_viewport_checks=len(rows),
                  solutions_opened=sum(r['solutionsOpened'] for r in rows),
                  failures=failures, large_text_check=large_text, results=rows)
    output = ROOT / 'validation' / ('browser-live.json' if args.base_url else 'browser.json')
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'pages', 'page_viewport_checks',
                                           'solutions_opened', 'failures')}))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
