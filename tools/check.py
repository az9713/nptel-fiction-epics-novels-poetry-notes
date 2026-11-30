"""Check the public tree: review hashes, structure, links, privacy and a clean rebuild."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
# Supplementary dated news recording linked in Module 11. Its duration (438 s) is
# recorded in qa/review-editorial-2026-11-30.md; its metadata file is private.
SUPPLEMENTARY_DURATIONS = {'5TNQygmN0Zs': 438}
MEDIA = {'.mp4', '.mkv', '.webm', '.mov', '.avi', '.m4v', '.mpeg', '.mpg', '.mp3',
         '.m4a', '.wav', '.ogg', '.opus', '.flac', '.aac'}
THIRD_PARTY_DOCS = {'.pdf', '.epub', '.xhtml', '.mobi', '.djvu', '.doc', '.docx', '.azw3'}
CAPTIONS = {'.vtt', '.srt', '.json3', '.ttml', '.srv3'}
PRIVATE_NAMES = {'HANDOFF.md', 'README.txt', 'playlist.json', 'playlist.raw.json',
                 'acquisition-manifest.json'}
# Written without the literal strings so this file does not match itself.
PRIVATE_PATTERNS = [re.compile(p) for p in (
    r'[A-Za-z]:[\\/]+Users[\\/]', r'/[a-z]/Users/', r'(?i)app[d]ata',
    r'gh[pousr]_[A-Za-z0-9]{25,}',
    r'sk-[A-Za-z0-9]{24,}')] + [re.compile('(?i)' + t) for t in [re.escape(t) for t in os.environ.get('PRIVATE_TERMS', '').split(',') if t.strip()]]
REBUILT = ['index.html', 'status.json', 'source-map.html']


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def public_files():
    """Tracked files in a checkout; every file in an extracted archive."""
    if (ROOT / '.git').exists():
        names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8')
        return sorted(n for n in names.split('\0') if n)
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file())


def main():
    failures = []
    files = public_files()
    tracked = set(files)
    status = json.loads((ROOT / 'status.json').read_text('utf-8'))
    manifest = json.loads((ROOT / 'source-manifest.json').read_text('utf-8'))
    durations = {r['video_id']: r['duration'] for r in manifest['lectures']}
    durations.update(SUPPLEMENTARY_DURATIONS)
    numbers = sorted(r['lecture_number'] for r in manifest['lectures'])
    if numbers != list(range(1, 62)):
        failures.append('source manifest does not list lectures 1-61 once each')
    if status.get('status') != 'complete' or status.get('lecture_count') != 61:
        failures.append('status.json is not complete for 61 lectures')
    for key in ('drafted_lectures', 'reviewed_lectures'):
        if sorted(status.get(key, [])) != list(range(1, 62)):
            failures.append(f'status.json {key} is not lectures 1-61')
    chapters = sorted((ROOT / 'chapters').glob('*.html'))
    if len(chapters) != status.get('module_count'):
        failures.append(f'{len(chapters)} module pages, status says {status.get("module_count")}')

    # Separate AI editorial review: every module page and mirror is bound by hash.
    review = json.loads((ROOT / 'qa/review-hashes.json').read_text('utf-8'))
    expected = {p.relative_to(ROOT).as_posix() for c in chapters for p in (c, c.with_suffix('.md'))}
    if {r['path'] for r in review['files']} != expected:
        failures.append('review-hashes.json does not cover every module page and mirror')
    for record in review['files']:
        if digest(ROOT / record['path']) != record['sha256']:
            failures.append(f'review hash is stale: {record["path"]}')
        if digest(ROOT / record['report']) != record['report_sha256']:
            failures.append(f'review report changed: {record["report"]}')
    if digest(ROOT / review['report']) != review['report_sha256']:
        failures.append('review report hash is stale')

    # Public-tree content: no media, captions, third-party documents or private files.
    for name in files:
        path = Path(name)
        suffix = path.suffix.lower()
        if suffix in MEDIA:
            failures.append(f'media file present: {name}')
        if suffix in THIRD_PARTY_DOCS:
            failures.append(f'third-party document file present: {name}')
        if suffix in CAPTIONS or name.endswith('.info.json'):
            failures.append(f'caption or recording metadata present: {name}')
        if path.name in PRIVATE_NAMES or '__pycache__' in path.parts:
            failures.append(f'private working file present: {name}')
        if name.startswith('sources/') and not re.fullmatch(r'sources/module-\d\d-map\.md', name):
            failures.append(f'private source file present: {name}')
        if suffix == '.png':
            continue
        try:
            text = (ROOT / name).read_text('utf-8')
        except UnicodeDecodeError:
            failures.append(f'unexpected binary file: {name}')
            continue
        if '\r' in text:
            failures.append(f'CRLF line ending: {name}')
        for pattern in PRIVATE_PATTERNS:
            if pattern.search(text):
                failures.append(f'personal path or credential pattern in {name}')

    # Every local href/src in a public page or Markdown file resolves to a public file.
    timestamps, external = 0, set()
    soups = {}
    # The index template is checked through the index.html it generates.
    for name in [n for n in files if n.endswith('.html') and n != 'assets/index-template.html']:
        soups[name] = BeautifulSoup((ROOT / name).read_text('utf-8'), 'html.parser')

    def local_target(source, value):
        split = urlsplit(value)
        target = ((ROOT / source).parent / unquote(split.path)).resolve() if split.path else (ROOT / source)
        if not target.is_relative_to(ROOT):
            return None, split
        relative = target.relative_to(ROOT).as_posix()
        if target.is_dir():
            return (relative if any(n.startswith(relative + '/') for n in tracked) else None), split
        return (relative if relative in tracked else None), split

    for name, soup in soups.items():
        if not soup.title or not soup.h1 or not soup.find('meta', attrs={'name': 'viewport'}):
            failures.append(f'{name}: title, h1 or viewport missing')
        ids = [e['id'] for e in soup.select('[id]')]
        if any(count > 1 for count in Counter(ids).values()):
            failures.append(f'{name}: duplicate ids')
        if soup.select('script, iframe, [onclick], [onerror]'):
            failures.append(f'{name}: script or embedded frame')
        for element in soup.select('[href], [src]'):
            value = element.get('href') or element.get('src')
            split = urlsplit(value)
            if split.scheme in ('http', 'https'):
                if element.name != 'a':
                    failures.append(f'{name}: remote runtime resource {value}')
                external.add(value)
                query = parse_qs(split.query)
                if split.netloc.endswith('youtube.com') and 't' in query:
                    timestamps += 1
                    seconds = float(query['t'][0].removesuffix('s'))
                    video = query.get('v', [''])[0]
                    if video not in durations or not 0 <= seconds <= durations[video]:
                        failures.append(f'{name}: timestamp outside recording {value}')
                continue
            if split.scheme:
                failures.append(f'{name}: unexpected URL scheme {value}')
                continue
            relative, split = local_target(name, value)
            if relative is None:
                failures.append(f'{name}: local link leaves or misses the public tree: {value}')
                continue
            if split.fragment and relative in soups and not soups[relative].find(id=unquote(split.fragment)):
                failures.append(f'{name}: missing anchor {value}')
    for name in [n for n in files if n.endswith('.md')]:
        for value in re.findall(r'\]\(([^)\s]+)\)', (ROOT / name).read_text('utf-8')):
            split = urlsplit(value)
            if split.scheme in ('http', 'https', 'mailto'):
                continue
            if split.scheme or local_target(name, value)[0] is None:
                failures.append(f'{name}: local link leaves or misses the public tree: {value}')

    # Clean rebuild and the course's own structure audit, from public inputs only.
    inputs = ['scripts/build_reader.py', 'scripts/audit_structure.py', 'status.json',
              'assets/index-template.html', 'assets/reader.css', 'COVERAGE.md']
    inputs += [p.relative_to(ROOT).as_posix() for p in chapters]
    inputs += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / 'sources').glob('module-*-map.md'))]
    structure = {}
    with tempfile.TemporaryDirectory(prefix='fiction-rebuild-') as folder:
        clean = Path(folder)
        for name in inputs:
            (clean / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, clean / name)
        (clean / 'qa').mkdir()
        env = dict(os.environ, RIGOROUS_EXPLAINER_SCRIPTS=str(clean / 'absent'), PYTHONUTF8='1')
        build = subprocess.run([sys.executable, 'scripts/build_reader.py'], cwd=clean, env=env,
                               capture_output=True, text=True, encoding='utf-8')
        if build.returncode:
            failures.append(f'clean build_reader.py failed: {build.stderr}')
        compared = REBUILT + [p.relative_to(ROOT).with_suffix('.md').as_posix() for p in chapters]
        for name in compared:
            if not (clean / name).exists() or digest(clean / name) != digest(ROOT / name):
                failures.append(f'clean rebuild differs: {name}')
        audit = subprocess.run([sys.executable, 'scripts/audit_structure.py'], cwd=clean, env=env,
                               capture_output=True, text=True, encoding='utf-8')
        try:
            structure = json.loads(audit.stdout)
        except json.JSONDecodeError:
            failures.append(f'audit_structure.py output unreadable: {audit.stderr}')
        if audit.returncode or structure.get('flags'):
            failures.append(f'audit_structure.py flags: {structure.get("flags")}')
        if structure.get('worked_solutions') != status.get('worked_solutions'):
            failures.append(f'{structure.get("worked_solutions")} worked solutions, '
                            f'status says {status.get("worked_solutions")}')
    report = dict(
        status='passed' if not failures else 'failed', failures=failures,
        public_files=len(files), module_pages=len(chapters), lectures=len(numbers),
        worked_solutions=structure.get('worked_solutions'),
        words_including_solutions=structure.get('words_including_solutions'),
        structure_audit=structure.get('external_checks'),
        reviewed_files_bound=len(review['files']), timestamp_links=timestamps,
        external_links=len(external), clean_rebuild_files=compared,
        scope='Mechanical checks of the public tree; not a semantic or audiovisual review.')
    out = ROOT / 'validation/checks.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: report[k] for k in ('status', 'public_files', 'module_pages',
                                           'worked_solutions', 'timestamp_links', 'failures')}))
    return bool(failures)


if __name__ == '__main__':
    raise SystemExit(main())
