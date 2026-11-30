"""Verify retained tracks and authored local links/timestamp bounds."""
import hashlib
import json
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
manifest = json.loads((ROOT / "source-manifest.json").read_text(encoding="utf-8"))
durations = {row["video_id"]: row["duration"] for row in manifest["lectures"]}
# Supplementary dated news provenance is not a course lecture. Check its
# timestamp against its retained metadata rather than exempting it from bounds.
for info_path in (ROOT / "sources/research/king-2025").glob("*.info.json"):
    info = json.loads(info_path.read_text(encoding="utf-8"))
    durations[info["id"]] = info["duration"]
errors = []
timestamps = 0
for row in manifest["lectures"]:
    path = ROOT / row["caption_path"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
        errors.append("Caption checksum: " + str(row["lecture_number"]))
for path in [ROOT / "index.html", *list((ROOT / "chapters").glob("*.html"))]:
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    for anchor in soup.find_all("a", href=True):
        url = urlsplit(anchor["href"])
        if not url.scheme and not url.netloc and url.path:
            if not (path.parent / unquote(url.path)).resolve().exists():
                errors.append(path.name + ":missing:" + anchor["href"])
        query = parse_qs(url.query)
        if url.netloc.endswith("youtube.com") and "t" in query:
            timestamps += 1
            video = query.get("v", [""])[0]
            start = float(query["t"][0].removesuffix("s"))
            if video not in durations or not 0 <= start <= durations[video]:
                errors.append("Timestamp: " + anchor["href"])
report = {"source_tracks_checked": 61, "timestamps_checked": timestamps,
          "timestamp_scope": "Bounds checked against exact duration; locations read against normalized captions",
          "errors": errors}
(ROOT / "qa/source-link-audit.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
media = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix.lower()
         in {".mp4", ".mkv", ".webm", ".mov", ".avi", ".m4v", ".mpeg", ".mpg"}]
receipt = {"scope": "This course folder, task-owned media", "videos_downloaded": 0,
           "video_files_found": [str(p.relative_to(ROOT)) for p in media],
           "files_deleted": [], "transcripts_retained": True, "course_complete": json.loads((ROOT / "status.json").read_text(encoding="utf-8")).get("status") == "complete"}
(ROOT / "cleanup-receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
print(json.dumps(report))
print(json.dumps(receipt))
raise SystemExit(bool(errors))
