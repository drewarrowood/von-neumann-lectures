#!/usr/bin/env python3
"""Build the static GitHub Pages site for the lectures."""

from __future__ import annotations

import shutil
import re
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
STYLE_SRC = Path(__file__).resolve().parent / "style.css"
SLIDES_DIR = Path("/nonexistent-slides")

SITE_TITLE = "Ten Lectures: Axioms, Games, Machines and the Bomb"
SITE_AUTHOR = "John von Neumann"
SITE_DATE = "4 December 2026"
BASE_URL = "https://drewarrowood.github.io/von-neumann-lectures"
REPO_BLOB = "https://github.com/drewarrowood/von-neumann-lectures/blob/main"
GITHUB_REPO = "https://github.com/drewarrowood/von-neumann-lectures"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"

FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)

MD = markdown.Markdown(
    extensions=["sane_lists", "smarty", "tables", "attr_list"],
    output_format="html5",
)

from pygments.style import Style
from pygments.token import Token, Keyword, Comment, Error, Generic, Name, String, Number


class LectureStyle(Style):
    """Mostly black; blue keywords, green comments, red sorry/errors, bold tactics."""
    background_color = "#ffffff"
    default_style = ""
    styles = {
        Token: "#111111",
        Keyword: "#1a4fb4",
        Comment: "#1d6b2f",
        Generic.Error: "bold #b3141c",
        Error: "bold #b3141c",
        Name.Function: "bold #111111",
        String: "#111111",
        Number: "#111111",
    }


TACTICS = set("""intro intros exact apply refine rfl simp simp_all omega decide norm_num rw rwa
cases rcases obtain induction constructor left right use exists contradiction exfalso
by_contra by_contra! by_cases push_neg push unfold trivial assumption calc linarith nlinarith
positivity ring ring_nf field_simp aesop tauto suffices specialize subst exacts split
next all_goals any_goals first repeat try trace_state native_decide gcongr congr ext funext
symm trans change show_term infer_instance norm_cast push_cast exact_mod_cast interval_cases
fin_cases revert clear rename_i set refine' grind""".split())


from pygments.filter import Filter


class _LeanFilter(Filter):
    def filter(self, lexer, stream):
        return _lean_filter(lexer, stream)


def _lean_filter(lexer, stream):
    for ttype, value in stream:
        if ttype is Name and value in TACTICS:
            yield Name.Function, value
        elif value == "sorry":
            yield Generic.Error, value
        else:
            yield ttype, value


FORMATTER = HtmlFormatter(cssclass="highlight", wrapcode=True, nowrap=False, style=LectureStyle)

LECTURES = [
    {"slug": "introductory-lecture", "file": "2026-12-04-00-introductory-lecture.md", "num": "0",
     "label": "Introductory lecture",
     "hu_title": "Bevezető előadás: egy matematikus útvonala",
     "subtitle": "Budapest, Göttingen, Berlin, Princeton, Los Alamos, and a map of the series",
     "description": "Where I worked and on what, the one method I used everywhere (find the axioms, find the structure, compute), the quotation rules these lectures keep, and a map of the lectures that follow."},
    {"slug": "every-ordinal", "file": "2026-12-04-01-every-ordinal.md",
     "hu_title": "Minden rendszám az előtte állók halmaza",
     "subtitle": "Set theory in 1923 and 1925: ordinals, classes that are too big, and choice",
     "description": "The definition of ordinal I gave at nineteen, the 1925 axiom system that lets 'too big' collections exist but never be members, why foundation came later, and choice used as a tool in Lean with #print axioms keeping the books."},
    {"slug": "w-implies-a", "file": "2026-12-04-02-w-implies-a.md",
     "hu_title": "W-ből következik A",
     "subtitle": "Hilbert's programme, Königsberg 1930, and my letters to Gödel",
     "description": "What the consistency programme wanted, what Gödel announced at Königsberg, my letter of 20 November 1930, my withdrawal on 29 November, the sketch of 12 January 1931 with its gaps, and the line between his theorem and my inference. A proof written in stages with sorry."},
    {"slug": "within-our-conditions", "file": "2026-12-04-03-within-our-conditions.md",
     "hu_title": "Feltételeink keretén belül",
     "subtitle": "The Grundlagen of 1932, and the hidden-variables proof",
     "description": "Hilbert space, the trace formula, and the 1932 argument against dispersion-free ensembles, quoted from the printed pages. Condition E, additivity for quantities that cannot be measured together, is where the argument stood; Hermann and Bell found it there. What the proof excludes and what it does not."},
    {"slug": "the-weakest-link", "file": "2026-12-04-04-the-weakest-link.md",
     "hu_title": "A leggyengébb láncszem",
     "subtitle": "Birkhoff and I, 1936: the lattice of experimental propositions",
     "description": "Propositions as closed subspaces; meet, join and orthocomplement; the distributive law failing for spin along x and z, checked by machine; our own wave-packet example; what the paper claimed, and what Putnam claimed in 1968 and we did not."},
    {"slug": "geometry-without-points", "file": "2026-12-04-05-geometry-without-points.md",
     "hu_title": "Pontok nélküli geometria",
     "subtitle": "Modularity, continuous geometry and type II₁: where the 1936 idea went",
     "description": "Why we wanted the modular law, our own counterexample to it in Hilbert space, the 1936 PNAS note that removes the point from geometry, the dimension function that takes every value in [0,1], and an honest account of where the programme worked and where it stopped."},
    {"slug": "the-value-of-a-game", "file": "2026-12-04-06-the-value-of-a-game.md",
     "hu_title": "A játék értéke",
     "subtitle": "The minimax theorem of 1928, a worked 2×2 game, and 1944",
     "description": "Matching pennies and Morra from the 1928 paper, why max-min and min-max can differ, the device of mixed strategies, Borel's question, a 2×2 game solved by hand and checked in Lean with finite sums, and where the theorem stops applying."},
    {"slug": "dynamics", "file": "2026-12-04-07-dynamics.md",
     "hu_title": "Dinamika: átlagok, lökéshullámok, időjárás",
     "subtitle": "The ergodic theorem, shock waves, numerical stability and the 1950 forecasts",
     "description": "Time averages and space averages, with the smallest case computed; shocks and artificial viscosity; why a computation goes unstable, with the mechanism named and a growth factor computed; and the ENIAC forecasts of 1950, which just kept pace with the weather."},
    {"slug": "reliable-from-unreliable", "file": "2026-12-04-08-reliable-from-unreliable.md",
     "hu_title": "Megbízható a megbízhatatlanból",
     "subtitle": "The EDVAC report, error as part of the process, and self-reproduction",
     "description": "The 1945 First Draft and the credit it carried, majority organs and the threshold below which error can be beaten, a limit proved in Lean, and the critical size above which automata can build automata more complicated than themselves."},
    {"slug": "the-bomb", "file": "2026-12-04-09-the-bomb.md",
     "hu_title": "A bomba, és amiben tévedtem",
     "subtitle": "Los Alamos, the hydrogen bomb, the missile committee, the AEC, and preventive war",
     "description": "The defense years, kept in their own lecture: implosion and who proposed it, the H-bomb decision, the missile committee and the Atomic Energy Commission, the preventive-war position stated from the printed record with its assumptions, and the question asked of every lecture: could my method have told me I was wrong? It could have, and my own 1955 essay did."},
    {"slug": "what-the-machine-certifies", "file": "2026-12-05-10-what-the-machine-certifies.md",
     "hu_title": "Amit a gép tanúsít",
     "subtitle": "The subspace lattice of ℂ² in Lean, the orthomodular law, and the 1932 argument with its hypothesis in view",
     "description": "A Lean 4 + Mathlib project: the spin-½ failure of distributivity on the actual subspaces of ℂ², orthocomplement and orthomodular laws from Mathlib theorems (Mathlib has the law but no class), and the 1932 no-hidden-variables argument in a qubit model with additivity as an explicit hypothesis. What the machine certifies, and the physical and philosophical claims it does not."},
]

REFERENCES = [
    {"slug": "sources-and-checks", "file": "reference/sources-and-checks.md",
     "subtitle": "Every quotation, the text it was checked against, and what was only paraphrased",
     "description": "A ledger of the quotations in the ten lectures, the local copy and page each was located on, how the OCR was checked, the sources that could not be read, and the standing rules."},
    {"slug": "what-the-lectures-left-out", "file": "reference/what-was-left-out.md",
     "subtitle": "What I took from Russell's list of gaps, and what my own lectures leave out",
     "description": "Which of the seventeen gaps in Russell's page the Lean in these lectures uses, where, and why; and an honest list of what these lectures themselves omit."},
]

# English only: no Hungarian half, so these are not run through bilingual_html.
# Each lecture section is anchored at the lecture's slug (replies/minsky/#every-ordinal).
REPLIES = [
    {"slug": "minsky", "file": "replies/minsky.md",
     "subtitle": "One section for each of the eleven lectures, with an opening and a closing",
     "description": "Written 6 December 2026 by the Marvin Minsky likeness, after reading the English text of the lectures. English only.",
     "author": "Marvin Minsky",
     "date": "6 December 2026",
     "link_label": "Marvin Minsky replies to this lecture"},
]

# Longest first, so IX is not read as I.
_REPLY_NUM = re.compile(r"^(0|X|IX|VIII|VII|VI|V|IV|III|II|I)\. ")

INTRO = (
    "Ten lectures and an introduction, written on 4 and 5 December 2026, each given first in "
    "Hungarian and then in English, because I think in Hungarian first. They follow my problems "
    "in roughly the order I met them: set theory, Hilbert's programme and Gödel, the mathematics "
    "of quantum mechanics, the logic of quantum mechanics, continuous geometry, games, dynamics, "
    "machines and their reliability, and the bomb, which has a lecture of its own. The tenth puts "
    "the quantum-logic lattice and the 1932 argument into a Lean project and says what the machine "
    "certifies. Lean checks what can be checked; the rest is quoted only from pages I have read, "
    "or paraphrased and marked as such."
)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def lec_num(lectures, i: int) -> str:
    """Display number: the introductory lecture is 0, the rest I, II, ..."""
    lec = lectures[i]
    if "num" in lec:
        return lec["num"]
    offset = sum(1 for l in lectures[:i] if "num" in l)
    return ROMAN[i - offset]


def slides_href(lectures, i: int, prefix: str) -> str | None:
    return None
    lec = lectures[i]
    if not lec.get("slides", True):
        return None
    offset = sum(1 for l in lectures[:i] if "num" in l)
    path = f"slides/{i - offset + 1:02d}-{lec['slug']}/"
    if SLIDES_DIR.exists() and not (SLIDES_DIR / f"{i - offset + 1:02d}-{lec['slug']}").exists():
        return None
    return prefix + path


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def title_from(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("no title")


def word_count(text: str) -> int:
    return len(text.split())


def lexer_for(lang: str):
    key = {"lean": "lean4", "lean-fails": "lean4", "lean-sorry": "lean4", "text": "text"}.get(lang, lang)
    if not key:
        return TextLexer()
    try:
        lx = get_lexer_by_name(key)
        if key == "lean4":
            lx.add_filter(_LeanFilter())
        return lx
    except ClassNotFound:
        return TextLexer()


def render_code(lang: str, code: str) -> str:
    code = code.replace("\r\n", "\n")
    if code.startswith("\n"):
        code = code[1:]
    code = code.rstrip("\n") + "\n"
    html = highlight(code, lexer_for(lang), FORMATTER)
    classes = ["code-block"]
    label = None
    if lang == "lean-fails":
        classes.append("is-fails")
        label = "Does not compile"
    elif lang == "lean-sorry":
        classes.append("is-sorry")
        label = "Deliberate stage: compiles with sorry"
    elif lang == "text":
        classes.append("is-output")
        label = "Output"
    label_html = f'<div class="code-label">{esc(label)}</div>' if label else ""
    return f'<div class="{" ".join(classes)}">{label_html}{html}</div>\n'


def render_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(text)


def md_to_html(text: str) -> str:
    pieces: list[str] = []
    pos = 0
    for m in FENCE_RE.finditer(text):
        if m.start() > pos:
            pieces.append(render_markdown(text[pos : m.start()]))
        info = m.group(1).strip()
        lang = info.split()[0] if info else ""
        pieces.append(render_code(lang, m.group(2)))
        pos = m.end()
    if pos < len(text):
        pieces.append(render_markdown(text[pos:]))
    return "\n".join(pieces)


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False, author=None):
    ogtype = "article" if article else "website"
    author = SITE_AUTHOR if author is None else author
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(author)}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
  <link rel="stylesheet" href="{KATEX_CSS}">
</head>
<body class="{body_class}">
  <a class="skip" href="#main">Skip to content</a>
  {body}
  <script defer src="{KATEX_JS}"></script>
  <script defer src="{KATEX_AUTO}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "$", right: "$", display: false}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">{esc(SITE_TITLE)}</a>
    <span>{esc(SITE_AUTHOR)}</span>
  </header>"""


def site_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} \u00b7 {esc(SITE_DATE)} \u00b7 Written for Drew Arrowood \u00b7 {src}</p>
  </footer>"""


def pager(lectures, i: int) -> str:
    prev = lectures[i - 1] if i > 0 else None
    nxt = lectures[i + 1] if i < len(lectures) - 1 else None
    prev_html = (
        f'<a class="prev" href="../{prev["slug"]}/"><span class="dir">Previous</span><span class="title">{esc(prev["title"])}</span></a>'
        if prev
        else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="../{nxt["slug"]}/"><span class="dir">Next</span><span class="title">{esc(nxt["title"])}</span></a>'
        if nxt
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="../">Contents</a>
    {next_html}
  </nav>"""


def build_index(lectures, references=(), replies=()) -> str:
    items = []
    for i, lec in enumerate(lectures):
        sh = slides_href(lectures, i, "")
        slides_html = f'\n      <p class="meta slides-link"><a href="{sh}">Slides for this lecture</a></p>' if sh else ""
        items.append(
            f"""<li>
      <a href="{lec['slug']}/">
        <span class="num">{lec_num(lectures, i)}</span>
        <div>
          <h2>{esc(lec['title'])}</h2>
          <p class="sub hu-title" lang="hu">{esc(lec['hu_title'])}</p>
          <p class="sub">{esc(lec['subtitle'])}</p>
          <p class="desc">{esc(lec['description'])}</p>
          <p class="meta">{lec['words']:,} words</p>
        </div>
      </a>{slides_html}
    </li>"""
        )
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SITE_TITLE)}</h1>
      <p class="dateline">{esc(SITE_DATE)}</p>
    </header>
    <p class="intro">{esc(INTRO)}</p>
    <ol class="lectures">
      {''.join(items)}
    </ol>
    {build_reference_list(references)}
    {build_reply_list(replies)}
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"{SITE_TITLE} \u00b7 {SITE_AUTHOR}",
        description=INTRO,
        canonical=f"{BASE_URL}/",
        css_prefix="",
        body_class="home",
        body=body,
        article=False,
    )


HU_MARK = "<!-- hu -->"
EN_MARK = "<!-- en -->"


def bilingual_html(text: str) -> str:
    """Title line, then the Hungarian half, then the English half."""
    head, rest = text.split(HU_MARK, 1)
    hu, en = rest.split(EN_MARK, 1)
    switch = (
        '<nav class="lang-switch" aria-label="Language">'
        '<a href="#magyarul" lang="hu">Magyarul</a> \u00b7 '
        '<a href="#english" lang="en">English</a></nav>'
    )
    return (
        md_to_html(head)
        + switch
        + '<section class="lang hu" id="magyarul" lang="hu">'
        + '<p class="lang-head">Magyarul</p>'
        + md_to_html(hu)
        + '</section><section class="lang en" id="english" lang="en">'
        + '<p class="lang-head">English</p>'
        + md_to_html(en)
        + "</section>"
    )


def build_lecture(lectures, i: int, replies=()) -> str:
    lec = lectures[i]
    article = bilingual_html(lec["text"])
    numbered = [l for l in lectures if "num" not in l]
    n = lec.get("label") or f"Lecture {lec_num(lectures, i)} of {ROMAN[len(numbered)-1]}"
    sh = slides_href(lectures, i, "../")
    slides_part = f' \u00b7 <a href="{sh}">Slides</a>' if sh else ""
    reply_html = ""
    for reply in replies:
        href = f"../replies/{reply['slug']}/#{lec['slug']}"
        reply_html += (
            f'\n    <p class="lecture-reply"><a href="{esc(href)}">{esc(reply["link_label"])}</a></p>'
        )
    body = f"""{site_bar("../")}
  {pager(lectures, i)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>{reply_html}
  </main>
  {pager(lectures, i)}
  <p class="lecture-foot">{n} \u00b7 {lec['words']:,} words{slides_part} \u00b7 <a href="{REPO_BLOB}/{lec['file']}">{esc(lec['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{lec['title']} \u00b7 {SITE_TITLE}",
        description=lec["description"],
        canonical=f"{BASE_URL}/{lec['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_reference_list(references) -> str:
    if not references:
        return ""
    items = []
    for j, ref in enumerate(references):
        items.append(
            f"""<li>
      <a href="{ref['slug']}/">
        <span class="num">{"AB"[j]}</span>
        <div>
          <h2>{esc(ref['title'])}</h2>
          <p class="sub">{esc(ref['subtitle'])}</p>
          <p class="desc">{esc(ref['description'])}</p>
          <p class="meta">Reference \u00b7 {ref['words']:,} words</p>
        </div>
      </a>
    </li>"""
        )
    return f"""<h2 class="section-head">Reference</h2>
    <ol class="lectures references">
      {''.join(items)}
    </ol>"""


def ref_nav(references, j: int) -> str:
    other = references[1 - j] if len(references) == 2 else None
    other_html = (
        f'<a class="next" href="../{other["slug"]}/"><span class="dir">Reference</span><span class="title">{esc(other["title"])}</span></a>'
        if other
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Reference">
    <span class="prev disabled"></span>
    <a class="home" href="../">Contents</a>
    {other_html}
  </nav>"""


def build_reference(references, j: int) -> str:
    ref = references[j]
    article = bilingual_html(ref["text"]) if HU_MARK in ref["text"] else md_to_html(ref["text"])
    body = f"""{site_bar("../")}
  {ref_nav(references, j)}
  <main id="main" class="lecture-wrap">
    <article class="lecture reference">
      {article}
    </article>
  </main>
  {ref_nav(references, j)}
  <p class="lecture-foot">Reference \u00b7 {ref['words']:,} words \u00b7 <a href="{REPO_BLOB}/{ref['file']}">{esc(ref['file'])}</a> \u00b7 <a href="{GITHUB_REPO}/tree/main/reference/lean">Lean check files</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{ref['title']} \u00b7 {SITE_TITLE}",
        description=ref["description"],
        canonical=f"{BASE_URL}/{ref['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_reply_list(replies) -> str:
    if not replies:
        return ""
    items = []
    for reply in replies:
        items.append(
            f"""<li>
      <a href="replies/{reply['slug']}/">
        <span class="num">{esc(reply['slug'][:1].upper())}</span>
        <div>
          <h2>{esc(reply['title'])}</h2>
          <p class="sub">{esc(reply['subtitle'])}</p>
          <p class="desc">{esc(reply['description'])}</p>
          <p class="meta">Reply \u00b7 {esc(reply['author'])} \u00b7 {reply['words']:,} words</p>
        </div>
      </a>
    </li>"""
        )
    return f"""<h2 class="section-head">Replies</h2>
    <ol class="lectures replies">
      {''.join(items)}
    </ol>"""


def escape_literal_asterisks(text: str) -> str:
    """Keep notation such as w*, P*, and 2**n literal.

    The site is built with Python-Markdown 3.10, which treats a * glued to a
    letter as an emphasis marker and then mis-pairs the italics that follow.
    These three are notation in the reply, not emphasis. Only the working copy
    is escaped, and only outside fenced code, so the source file stays as written.
    """
    def fix(chunk: str) -> str:
        chunk = chunk.replace("2**n", r"2\*\*n")
        chunk = chunk.replace("w*", r"w\*")
        chunk = chunk.replace("P*", r"P\*")
        return chunk

    parts = re.split(r"(^```.*?^```[ \t]*$)", text, flags=re.M | re.S)
    return "".join(part if part.startswith("```") else fix(part) for part in parts)


def reply_heading_anchors(text: str, lectures) -> str:
    """Give each lecture section a stable id: the lecture slug.

    Opening and Closing are anchored too. The ids are added here, not in the
    source file, so the reply text stays as written. Lines inside fenced code
    are left alone.
    """
    by_num = {lec_num(lectures, i): lectures[i]["slug"] for i in range(len(lectures))}
    out = []
    in_fence = False
    seen = []
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip("\r")
        if stripped.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence or not stripped.startswith("## "):
            out.append(line)
            continue
        nl = line[len(line.rstrip("\r\n")) :]
        title = stripped[3:].strip()
        if title == "Opening":
            anchor = "opening"
        elif title == "Closing":
            anchor = "closing"
        else:
            m = _REPLY_NUM.match(title)
            if not m or m.group(1) not in by_num:
                raise SystemExit(f"reply heading has no lecture anchor: {title}")
            anchor = by_num[m.group(1)]
        seen.append(anchor)
        out.append(f"## {title} {{#{anchor}}}{nl}")
    missing = [lectures[i]["slug"] for i in range(len(lectures)) if lectures[i]["slug"] not in seen]
    if missing or "opening" not in seen or "closing" not in seen:
        raise SystemExit(f"reply is missing anchors: {missing or 'opening/closing'}")
    return "".join(out)


def link_reply_headings(html: str, lectures, prefix: str) -> str:
    """Point each lecture-section heading at the lecture it answers."""
    slugs = {lectures[i]["slug"] for i in range(len(lectures))}

    def repl(m: re.Match) -> str:
        anchor, inner = m.group(1), m.group(2)
        if anchor in slugs:
            inner = f'<a href="{prefix}{anchor}/">{inner}</a>'
        return f'<h2 id="{anchor}">{inner}</h2>'

    return re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', repl, html, flags=re.S)


def reply_nav(home_href: str) -> str:
    return f"""<nav class="pager" aria-label="Reply">
    <span class="prev disabled"></span>
    <a class="home" href="{home_href}">Contents</a>
    <span class="next disabled"></span>
  </nav>"""


def build_reply(replies, j: int, lectures) -> str:
    """One English document. bilingual_html would require a Hungarian half."""
    reply = replies[j]
    out_rel = Path("replies") / reply["slug"]
    prefix = "../" * len(out_rel.parts)
    prepared = escape_literal_asterisks(reply_heading_anchors(reply["text"], lectures))
    article = link_reply_headings(md_to_html(prepared), lectures, prefix)
    for literal in ("w*", "P*", "2**n"):
        if literal not in article:
            raise SystemExit(f"reply page lost the notation {literal}")
    for i in range(len(lectures)):
        slug = lectures[i]["slug"]
        if f'id="{slug}"' not in article or f'href="{prefix}{slug}/"' not in article:
            raise SystemExit(f"reply page did not link lecture {slug}")
    for extra in ("opening", "closing"):
        if f'id="{extra}"' not in article:
            raise SystemExit(f"reply page missing #{extra}")
    body = f"""{site_bar(prefix)}
  {reply_nav(prefix)}
  <main id="main" class="lecture-wrap">
    <article class="lecture reply">
      {article}
    </article>
  </main>
  {reply_nav(prefix)}
  <p class="lecture-foot">Reply \u00b7 {esc(reply['author'])} \u00b7 {esc(reply['date'])} \u00b7 {reply['words']:,} words \u00b7 <a href="{REPO_BLOB}/{reply['file']}">{esc(reply['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{reply['title']} \u00b7 {SITE_TITLE}",
        description=reply["description"],
        canonical=f"{BASE_URL}/replies/{reply['slug']}/",
        css_prefix=prefix,
        body_class="lecture-page",
        body=body,
        article=True,
        author=reply["author"],
    )


def build_404() -> str:
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">Not found</p>
      <h1>This page is not here</h1>
      <p class="dateline"><a href="./">Return to the lectures</a></p>
    </header>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"Not found \u00b7 {SITE_TITLE}",
        description="This page is not in the lecture series.",
        canonical=f"{BASE_URL}/404.html",
        css_prefix="",
        body_class="home",
        body=body,
    )


def main() -> None:
    lectures = []
    for spec in LECTURES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        lectures.append(item)

    if DOCS.exists():
        shutil.rmtree(DOCS)
    ASSETS.mkdir(parents=True)
    shutil.copyfile(STYLE_SRC, ASSETS / "style.css")
    shutil.copytree(STYLE_SRC.parent / "fonts", ASSETS / "fonts")
    (ASSETS / "pygments.css").write_text("\n".join(l for l in FORMATTER.get_style_defs(".highlight").splitlines() if "linenos" not in l and ".hll" not in l), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    references = []
    for spec in REFERENCES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        references.append(item)
    replies = []
    for spec in REPLIES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        replies.append(item)
    (DOCS / "index.html").write_text(build_index(lectures, references, replies), encoding="utf-8")
    for j, reply in enumerate(replies):
        d = DOCS / "replies" / reply["slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(build_reply(replies, j, lectures), encoding="utf-8")
        print(f"wrote replies/{reply['slug']} ({reply['words']} words, title={reply['title']})")
    for j, ref in enumerate(references):
        d = DOCS / ref["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_reference(references, j), encoding="utf-8")
        print(f"wrote {ref['slug']} ({ref['words']} words, title={ref['title']})")
    (DOCS / "404.html").write_text(build_404(), encoding="utf-8")
    for i, lec in enumerate(lectures):
        d = DOCS / lec["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_lecture(lectures, i, replies), encoding="utf-8")
        print(f"wrote {lec['slug']} ({lec['words']} words, title={lec['title']})")
    SLIDES_SRC = SLIDES_DIR
    if SLIDES_SRC.exists():
        for sub in SLIDES_SRC.iterdir():
            if sub.is_dir() and (sub.name == "assets" or sub.name[:2].isdigit()):
                shutil.copytree(sub, DOCS / "slides" / sub.name)
    MEDIA_SRC = ROOT / "site" / "media"
    if MEDIA_SRC.exists():
        shutil.copytree(MEDIA_SRC, DOCS / "media")
    print(f"built {len(lectures)} lectures into {DOCS}")


if __name__ == "__main__":
    main()
