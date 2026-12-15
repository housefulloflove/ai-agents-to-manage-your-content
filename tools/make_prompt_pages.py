"""Build one copy page per must-use prompt: module-<m>/prompts/<name>/index.html.

Source: tools/prompts.json, a list of {module, lecture, name, title, text, note, source}.
`text` is copied word for word from the course PDF's data block (`source` is its key there).
`note` may link a download it names: [interview.md](../../../) (the address is relative to the page).
When a prompt changes in the PDF, update its text here and run:  python tools/make_prompt_pages.py
"""
import html
import json
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
CODE = re.compile(r"M\dT\d")  # lecture codes never go on a public page or address
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")  # a [text](address) in a note becomes a link, e.g. to the download it names

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}: copy the prompt</title><link rel="stylesheet" href="../../../site.css">
<style>
button.btn{{width:calc(100% - 4px);cursor:pointer}}
.prompt{{background:#2a2a2a;color:#fff;border-radius:14px;padding:1rem 1.1rem;margin:1rem 0 0;font:.95rem/1.55 var(--mono);white-space:pre-wrap;overflow-wrap:anywhere}}
</style></head><body>
<header class="site-head"><div class="wrap"><a href="../../../">Use AI and Agents to Manage Your Content</a></div></header>
<main class="wrap">
<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<p>Open your AI app in your content folder and paste it into a new chat.</p>
{note}<button type="button" class="btn big" id="copy">Copy prompt</button>
<p class="quiet">Or select all the text in the box and copy it.</p>
<pre class="prompt" id="prompt">{text}</pre>
<a class="back" href="../../../">← All course files</a>
<script>
document.getElementById('copy').addEventListener('click', function () {{
  var b = this, p = document.getElementById('prompt');
  function show(t) {{ b.textContent = t; setTimeout(function () {{ b.textContent = 'Copy prompt'; }}, 2500); }}
  function pick() {{ getSelection().selectAllChildren(p); show('Selected: press Ctrl+C (Cmd+C on a Mac)'); }} // no clipboard access
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(p.textContent).then(function () {{ show('Copied'); }}, pick);
  else pick();
}});
</script>
</main>
<footer class="site-foot"><div class="wrap">From the course <em>Use AI and Agents to Manage Your Content</em> on WebVeda · by Naman Hajela</div></footer>
</body></html>
"""


def build(prompts):
    out = []
    for p in prompts:
        missing = [k for k in ("module", "name", "title", "text") if not p.get(k)]
        if missing:
            sys.exit(f"{p.get('name')}: missing {missing}")
        if not re.fullmatch(r"[a-z0-9-]+", p["name"]):
            sys.exit(f"{p['name']}: names are lowercase words joined by '-'")
        e = html.escape
        note = LINK.sub(r'<a href="\2">\1</a>', e(p.get("note", "")))
        page = PAGE.format(
            title=e(p["title"]),
            eyebrow=f"Module {p['module']}, Lecture {p['lecture']}" if p.get("lecture") else f"Module {p['module']}",
            note=f"<p>{note}</p>\n" if note else "",
            text=e(p["text"]),
        )
        path = SITE / f"module-{p['module']}" / "prompts" / p["name"] / "index.html"
        hit = CODE.search(str(path.relative_to(SITE))) or CODE.search(page)
        if hit:
            sys.exit(f"{p['name']}: lecture code {hit.group()} on the page or in its address")
        shown = html.unescape(re.search(r'<pre class="prompt" id="prompt">(.*?)</pre>', page, re.S).group(1))
        assert shown == p["text"], f"{p['name']}: the page text differs from prompts.json"  # what JS-off readers select
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page, encoding="utf-8", newline="\n")
        out.append(path)
    return out


if __name__ == "__main__":
    prompts = json.loads((SITE / "tools" / "prompts.json").read_text(encoding="utf-8"))
    for path in build(prompts):
        print(path.relative_to(SITE).as_posix())
