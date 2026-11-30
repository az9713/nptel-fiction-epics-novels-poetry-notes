"""Build navigation and Markdown mirrors from authored HTML, not generated prose."""
import html
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent.parent
MODULES = [
    (1, 1, 3, "Genre: convention, action and historical change", "01-genre"),
    (2, 4, 7, "Epic and novel: time, hero and narrative world", "02-epic-novel"),
    (3, 8, 13, "Don Quixote: reading, authority and the making of a novel", "03-novel-commentary"),
    (4, 14, 19, "Novel and existence", "04-novel-existence"),
    (5, 20, 26, "Reading the novel: sequence, character, fantasy and voice", "05-novel-features"),
    (6, 27, 30, "Madame Bovary: desire, language and the distribution of suffering", "06-tragedy-absurdity"),
    (7, 31, 35, "The modern novel", "07-modern-novel"),
    (8, 36, 38, "The short story: concentrated form and incomplete judgment", "08-modern-short-story"),
    (9, 39, 40, "Cortázar: occupied space, displaced voice and the limits of explanation", "09-postmodern-short-story"),
    (10, 41, 41, "Bartleby: refusal, care and the narrator's self-portrait", "10-story-novel"),
    (11, 42, 43, "Framing time and the ownership of stories", "11-framing-stories"),
    (12, 44, 47, "Short story and novel", "12-story-novel-comparison"),
    (13, 48, 49, "Science fiction: estrangement and imagined worlds", "13-science-fiction"),
    (14, 50, 51, "Cyborgs: identity, infrastructure and power", "14-cyborgs"),
    (15, 52, 54, "Science fiction: knowledge and responsibility", "15-science-fiction-ethics"),
    (16, 55, 56, "Magical realism: ordinary worlds and contested categories", "16-magical-realism"),
    (17, 57, 59, "Magical realism: memory, history and narrative power", "17-magical-histories"),
    (18, 60, 61, "The future of fictional writing and translation", "18-future-fiction"),
]
BLOB = "https://github.com/az9713/nptel-fiction-epics-novels-poetry-notes/blob/main/"


def source_map():
    """Render COVERAGE.md and the 18 module source maps as one offline page."""
    import markdown as md

    coverage = (ROOT / "COVERAGE.md").read_text(encoding="utf-8")
    coverage = re.sub(r"\]\(sources/module-(\d\d)-map\.md\)", r"](#module-\1)", coverage)
    for name in ("QA.md", "qa/review-editorial-2026-11-30.md"):
        coverage = coverage.replace("](" + name + ")", "](" + BLOB + name + ")")
    parts = [md.markdown(coverage, extensions=["tables"])]
    for number, first, last, title, slug in MODULES:
        text = (ROOT / "sources" / f"module-{number:02d}-map.md").read_text(encoding="utf-8")
        text = re.sub(r"^#", "##", text, flags=re.M)
        parts.append(f'<section id="module-{number:02d}">\n' + md.markdown(text, extensions=["tables"])
                     + f'\n<p><a href="chapters/{slug}.html">Module {number} notes</a> · '
                     '<a href="#top">Back to the lecture table</a></p>\n</section>')
    body = "\n".join(parts).replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark">'
            '<title>Fiction: Epics, Novels and Poetry — lecture and source map</title>'
            '<link rel="stylesheet" href="assets/reader.css">'
            # Some ledger entries are long unspaced strings; let them wrap on phones.
            '<style>main p,main li{overflow-wrap:break-word}</style></head><body><main id="top">\n'
            '<nav><a href="index.html">Course contents</a></nav>\n' + body + "\n</main></body></html>\n")
    (ROOT / "source-map.html").write_text(page, encoding="utf-8", newline="\n")


def markdown(node):
    if isinstance(node, NavigableString):
        return str(node)
    name = node.name
    if name in {"nav", "footer", "script", "style"} or "toc" in node.get("class", []):
        return ""
    content = "".join(markdown(child) for child in node.children)
    if name in {"h1", "h2", "h3", "h4"}:
        return "\n\n" + "#" * int(name[1]) + " " + content.strip() + "\n\n"
    if name in {"p", "section", "div", "details", "blockquote", "table"}:
        return "\n\n" + content.strip() + "\n\n"
    if name == "a":
        return f"[{content.strip()}]({node.get('href', '')})"
    if name in {"b", "strong", "summary"}:
        return "**" + content.strip() + "**"
    if name in {"em", "i", "cite", "dfn"}:
        return "*" + content.strip() + "*"
    if name == "li":
        return "\n- " + content.strip() + "\n"
    if name == "tr":
        return "\n| " + " | ".join(markdown(c).strip() for c in node.find_all(["th", "td"], recursive=False)) + " |\n"
    if name == "thead":
        first = node.find("tr")
        width = len(first.find_all("th", recursive=False)) if first else 0
        return content + "| " + " | ".join(["---"] * width) + " |\n"
    if name == "br":
        return "\n"
    return content


def main():
    cards = []
    drafted = []
    for number, first, last, title, slug in MODULES:
        path = ROOT / "chapters" / (slug + ".html")
        label = f"Lectures {first}–{last}" if first != last else f"Lecture {first}"
        if path.exists():
            soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
            text = markdown(soup.main)
            text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
            path.with_suffix(".md").write_text(text, encoding="utf-8", newline="\n")
            cards.append(f'<article class="card"><p class="tag">Module {number} · {label}</p><h2><a href="chapters/{slug}.html">{html.escape(title)}</a></h2><p>Authored notes · examples and worked exercises.</p></article>')
            drafted.extend(range(first, last + 1))
        else:
            cards.append(f'<article class="card pending"><p class="tag">Planned module {number} · {label}</p><h2>{html.escape(title)}</h2><p>Source text acquired. Notes pending.</p></article>')
    state = json.loads((ROOT / "status.json").read_text(encoding="utf-8"))
    complete = set(drafted) == set(range(1, 62)) and set(state.get("reviewed_lectures", [])) == set(range(1, 62))
    coverage_message = ("<b>Course notes complete.</b> All 61 lectures are covered in 18 authored modules, with worked readings, exercises and source maps. Each module had the author's self-review and a separate AI editorial review; neither is independent specialist or audiovisual review. Captions and primary-source access boundaries remain explicit." if complete else "<b>Final review in progress.</b> All 61 lectures have retained sources. " + str(len(drafted)) + " lectures are represented in authored modules; reviewed coverage is recorded in the status file.")
    template = (ROOT / "assets/index-template.html").read_text(encoding="utf-8")
    (ROOT / "index.html").write_text(template.replace("<!--CARDS-->", "\n".join(cards)).replace("<!--COUNT-->", str(len(drafted))).replace("<!--COVERAGE-->", coverage_message), encoding="utf-8", newline="\n")
    status_path = ROOT / "status.json"
    state = json.loads(status_path.read_text(encoding="utf-8")) if status_path.exists() else {}
    state.update(title="Fiction: Epics, Novels and Poetry", lecture_count=61,
                 acquired_count=61, drafted_lectures=drafted,
                 reviewed_lectures=state.get("reviewed_lectures", []),
                 reader="index.html", status="complete" if complete else "in_progress",
                 review_type=state.get("review_type", "assistant_self_review"),
                 limitations=state.get("limitations", ["Generated captions require correction; endpoint timing is not a completeness audit.",
                              "No independent specialist or complete audiovisual review has been performed."]))
    status_path.write_text(json.dumps(state, indent=2), encoding="utf-8", newline="\n")
    source_map()
    print(json.dumps({"drafted_lectures": drafted, "modules_authored": len([c for c in cards if 'Authored notes' in c])}))


if __name__ == "__main__":
    main()
