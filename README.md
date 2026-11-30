# Fiction: Epics, Novels and Poetry

An independent study edition of **Prof. Sarbani Banerjee's IIT Roorkee / NPTEL course**, organized into **18 modules covering all 61 lectures**, with **125 exercises and worked solutions**, 253 lecture-timestamp links and a coverage and correction map for every module.

**[Read the notes](https://az9713.github.io/nptel-fiction-epics-novels-poetry-notes/)** · **[Lecture and timestamp map](https://az9713.github.io/nptel-fiction-epics-novels-poetry-notes/source-map.html)** · **[QA and limitations](QA.md)** · **[Editorial review record](qa/review-editorial-2026-11-30.md)**

[Source playlist](https://www.youtube.com/playlist?list=PLLy_2iUCG87DJq9qEauY-VKfU6LHEhBou) · [Official NPTEL course](https://nptel.ac.in/courses/109107198)

[![Preview of the dark-mode lecture reader](assets/preview.png)](https://az9713.github.io/nptel-fiction-epics-novels-poetry-notes/)

## What the notes add

The recordings supply the topic order. The notes add close readings of the primary passages the lectures discuss, definitions of critical terms at first use, the limits of each critical claim, and reasoned exercises with worked solutions. A timestamp points to related lecture discussion; it does not claim that the lecturer presented every added reading.

The notes keep four kinds of statement apart: what the lecture recording says, what a primary text shows, what a named critic proposes and what the notes construct for teaching. Where the captions or the lecture conflict with an inspected primary text, the module's source map records the correction and its evidence.

| Modules | Topic | Lectures |
|---|---|---|
| 1–3 | Genre and convention, epic and novel, *Don Quixote* | 1–13 |
| 4–7 | Novel and existence, features of the novel, tragedy and comic absurdity, the modern novel | 14–35 |
| 8–12 | The short story: concentrated form, Cortázar, *Bartleby*, framing and ownership of stories, story and novel compared | 36–47 |
| 13–15 | Science fiction: estrangement, cyborgs, knowledge and responsibility | 48–54 |
| 16–17 | Magical realism: contested categories, memory, history and narrative power | 55–59 |
| 18 | The future of fictional writing and translation | 60–61 |

## Source and review limits

The playlist has 62 entries: 61 numbered lectures and one promotional upload, which was excluded. English captions were acquired for all 61 lectures and read sequentially in full. 56 tracks are automatically generated captions; 5 are uploader-supplied tracks, which do not prove human transcription. Video, audio, slides and board work were not inspected.

A separate AI editor, which did not write the notes, read all 18 modules and all 125 worked solutions and made three located repairs ([review record](qa/review-editorial-2026-11-30.md)). It checked 31 caption spans plus 2 single-line search hits, not a complete second reading, and re-opened primary texts only at the passages it lists. It names six groups of facts that it checked from general knowledge only, and critical works known to the course only through the lectures (Frank, Hills, Gerlach, Faris, Lykke, Shiva and others) that it checked for consistent attribution only; it does not give a count of unverified references. This is not human specialist review and not audiovisual review. The [production workflow](WORKFLOW.md) records each pass.

This is an independent educational publication, **not affiliated with, endorsed by, or an official publication of NPTEL, IIT Roorkee or the lecturer**. Course recordings, primary texts, translations and criticism belong to their creators. Recordings, captions, transcripts, primary texts and copies of criticism are not redistributed; the notes link to them and quote briefly.

## Read locally

Download the repository ZIP, extract it and open `index.html`. The reader has no scripts and works offline. External texts and recordings require a connection. Every module links to its Markdown mirror and its coverage and correction map.

Rebuild and verify the public edition with Python 3.11 or later:

```text
python -m pip install -r requirements.txt
python scripts/build_reader.py
python tools/check.py
python -m playwright install chromium
python tools/browser_check.py
```

The HTML module pages are the authored source; `scripts/build_reader.py` writes the Markdown mirrors, `index.html` and `status.json` from them, and `source-map.html` from `COVERAGE.md` and the module source maps. It does not need captions. [Validation records](validation/README.md) describe the review hashes, structure, link, privacy and rebuild checks and the rendered-reader check.

GitHub Pages deploys the checked committed tree through GitHub Actions. Prepared 30 November 2026.
