"""Normalize preserved caption text without changing the archived source."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
manifest = json.loads((ROOT / "sources/acquisition-manifest.json").read_text(encoding="utf-8"))
out = ROOT / "sources/normalized"
out.mkdir(exist_ok=True)
records = []
for lecture in manifest["lectures"]:
    number = lecture["lecture_number"]
    raw = ROOT / lecture["caption_path"]
    data = json.loads(raw.read_text(encoding="utf-8"))
    segments = []
    for event in data.get("events", []):
        text = "".join(seg.get("utf8", "") for seg in event.get("segs", []))
        text = " ".join(text.split())
        if text:
            segments.append({"start": event.get("tStartMs", 0) / 1000,
                             "end": (event.get("tStartMs", 0) + event.get("dDurationMs", 0)) / 1000,
                             "text": text})
    result = dict(lecture)
    result["track_class"] = "generated" if not lecture.get("available_manual_english_tracks") else "uploader_supplied_not_proof_of_human_authorship"
    result["segments"] = len(segments)
    result["caption_end_seconds"] = max(s["end"] for s in segments)
    result["endpoint_fraction"] = round(result["caption_end_seconds"] / lecture["duration"], 5)
    result["normalized_path"] = f"sources/normalized/lecture-{number:02d}.json"
    (out / f"lecture-{number:02d}.json").write_text(json.dumps(segments, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [f"# Lecture {number}: {lecture['title']}", ""]
    lines.extend(f"[{int(s['start'])//60:02d}:{int(s['start'])%60:02d}] {s['text']}" for s in segments)
    (out / f"lecture-{number:02d}.txt").write_text("\n".join(lines), encoding="utf-8")
    records.append(result)
source = {"title": "Fiction: Epics, Novels and Poetry", "lecturer": "Prof. Sarbani Banerjee", "course_url": "https://nptel.ac.in/courses/109107198", "lecture_count": 61,
          "caption_note": "Generated captions require correction against primary texts. Endpoint fraction measures timing span only, not transcript completeness or accuracy.", "lectures": records}
(ROOT / "source-manifest.json").write_text(json.dumps(source, ensure_ascii=False, indent=2), encoding="utf-8")
print("Normalized", len(records), "lectures")
