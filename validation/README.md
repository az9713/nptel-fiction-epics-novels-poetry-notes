# Validation records

The records report distinct scopes. The course's own records are in [`../qa/`](../qa/review-hashes.json), [`../QA.md`](../QA.md) and [`../COVERAGE.md`](../COVERAGE.md); this folder holds the publication checks.

Publication checks (this folder, written by `tools/`):

- `checks.json` (`python tools/check.py`): review hashes for all 36 module files, status and manifest coverage of lectures 1–61, a clean rebuild of `index.html`, `status.json`, `source-map.html` and the 18 Markdown mirrors from public inputs, `scripts/audit_structure.py` run on that rebuild, every local link and anchor, timestamp bounds, and a scan of the public tree for media, caption files, third-party document files, private working files, CRLF line endings and personal-path or credential patterns.
- `browser.json` (`python tools/browser_check.py`): every reader page (index, source map and 18 modules) at 1440 and 390 pixels in Chromium, offline from files: console and page errors, failed local requests, remote requests, page overflow, duplicate ids, broken images, every worked-solution disclosure opened from its control, and a 24-pixel text check on module 5.

Course records (`qa/`):

- `review-editorial-2026-11-30.md` and `review-hashes.json`: separate AI editorial review findings, three repairs and file digests. After publication packaging, each file keeps its reviewed digest as `reviewed_sha256` beside its current `sha256`, with the change in `post_review_change`. This is not human specialist certification or audiovisual review.
- `full-course-static-structure.json` and `modules-*-static-structure.json`, `modules-06-07-semantic-structure.json`: section links, prose and TeX checkers, Markdown link parity, nested anchors, word and solution counts and file digests. `full-course-static-structure.json` and `modules-16-18-static-structure.json` were regenerated at packaging; the other batch receipts are historical.
- `module-*-browser-audit.json`, `modules-*-browser-audit.json`, `module-0*-final-render.json`, `final-index-browser-audit.json`, `latest-render-check.json`, `browser-receipts-index.json`: offline Edge render checks at 1280 and 390 pixels per writing batch. Their screenshots are not published.
- `source-link-audit.json`: 61 private caption hashes and 254 timestamp bounds, from `scripts/audit_sources.py` with the private captions present.
- `final-completion-receipt.json`: completion receipt written before the exercise top-up and the editorial review. Its counts (123 solutions, 82,951 words) and `assistant_self_review` label are superseded by `status.json` and the review record.

Mechanical checks cannot establish that an interpretation is correct. Caption reading cannot certify what the recordings show.
