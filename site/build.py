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


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False, author=None, lang="en"):
    ogtype = "article" if article else "website"
    author = SITE_AUTHOR if author is None else author
    return f"""<!DOCTYPE html>
<html lang="{lang}">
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
    {build_series_home_block()}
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


# ---------------------------------------------------------------------------
# Second series: "Looking Inside", six lectures, published 7 December 2026.
# Sources live in looking-inside/ (lecture files, README.md, NOTES.md); the Lean
# file and number scripts live in reference/looking-inside/. Each lecture has one
# page per language, Hungarian first.
# ---------------------------------------------------------------------------

SERIES_DIR = "looking-inside"
SERIES_TITLE = "Looking Inside: Six Lectures"
SERIES_HU_TITLE = "Belenézni: hat előadás"
SERIES_DATE = "7 December 2026"
SERIES_INTRO_EN = (
    "A second series by the John von Neumann likeness, written on 7 December 2026 for Drew Arrowood after "
    "Russell's Looking Inside lectures. It asks what the 1956 paper on reliable organisms from unreliable "
    "components, and a few other things I know, say about a language-model judge and a probe that reads "
    "its verdict. Every house number comes from a file and is recomputed; quotations are given only from "
    "pages I have read. It is not a historical text. The experiments it proposes (Q14\u2013Q17) are "
    "proposals only: publishing the lectures does not approve or run them."
)
SERIES_INTRO_HU = (
    "A Neumann J\u00e1nos-hasonm\u00e1s m\u00e1sodik sorozata, 2026. december 7-\u00e9n \u00edrta Drew Arrowood sz\u00e1m\u00e1ra, "
    "Russell Belen\u00e9zni-el\u0151ad\u00e1sai ut\u00e1n. Azt k\u00e9rdezi, mit mond az 1956-os cikk a megb\u00edzhat\u00f3 szervezetekr\u0151l "
    "megb\u00edzhatatlan alkot\u00f3elemekb\u0151l, \u00e9s n\u00e9h\u00e1ny m\u00e1s, amit ismerek, egy nyelvimodell-b\u00edr\u00f3r\u00f3l \u00e9s egy "
    "szond\u00e1r\u00f3l, amely kiolvassa az \u00edt\u00e9let\u00e9t. Minden h\u00e1zi sz\u00e1m f\u00e1jlb\u00f3l sz\u00e1rmazik \u00e9s \u00fajra van sz\u00e1molva; "
    "id\u00e9zetet csak olyan oldalakr\u00f3l adok, amelyeket elolvastam. Nem t\u00f6rt\u00e9neti sz\u00f6veg. A javasolt k\u00eds\u00e9rletek "
    "(Q14\u2013Q17) csak javaslatok: az el\u0151ad\u00e1sok k\u00f6zz\u00e9t\u00e9tele nem j\u00f3v\u00e1hagyja \u00e9s nem futtatja \u0151ket."
)
SERIES_LANGS = [
    {"code": "hu", "name": "Magyarul", "lang": "hu"},
    {"code": "en", "name": "English", "lang": "en"},
]

SERIES = [
    {"slug": "three-lines-and-a-vote", "stem": "01-three-lines-and-a-vote", "num": "I",
     "desc": {"en": "The 1956 paper's axioms, the three-line vote, the thresholds e<1/6 and e<.0073 and the restoring organ, with the independence hypothesis written out.",
              "hu": "Az 1956-os cikk axi\u00f3m\u00e1i, a h\u00e1rmas szavaz\u00f3, az e<1/6 \u00e9s e<.0073 hat\u00e1r, a vissza\u00e1ll\u00edt\u00f3 szerv, a f\u00fcggetlens\u00e9gi feltev\u00e9s kimondva."}},
    {"slug": "the-theorem-stands", "stem": "02-the-theorem-stands", "num": "II",
     "desc": {"en": "Q5 recomputed against the benchmark at each set's own error rates, and how much correlation a majority vote can bear.",
              "hu": "A Q5 \u00fajrasz\u00e1molva, az egyes halmazok saj\u00e1t hibaar\u00e1nyain m\u00e9rt viszony\u00edt\u00e1si alapon, \u00e9s mennyi korrel\u00e1ci\u00f3t b\u00edr el egy t\u00f6bbs\u00e9gi szavaz\u00e1s."}},
    {"slug": "one-channel-read-twice", "stem": "03-one-channel-read-twice", "num": "III",
     "desc": {"en": "The layer-19 probe as a second channel: conditional rates, multiplicity, the margin comparison corrected, and a pre-registered test.",
              "hu": "A 19. r\u00e9teg szond\u00e1ja mint m\u00e1sodik csatorna: felt\u00e9teles ar\u00e1nyok, t\u00f6bbsz\u00f6r\u00f6s tesztel\u00e9s, a marg\u00f3-\u00f6sszehasonl\u00edt\u00e1s helyesb\u00edtve, el\u0151re regisztr\u00e1lt pr\u00f3ba."}},
    {"slug": "description-and-constructor", "stem": "04-description-and-constructor", "num": "IV",
     "desc": {"en": "Burks pp. 47, 51 and 56 on description and constructor, and a Lean example showing that the 72 Q5 equivalences between closed statements certify only truth value.",
              "hu": "Burks 47., 51. \u00e9s 56. oldala a le\u00edr\u00e1sr\u00f3l \u00e9s a konstruktorr\u00f3l, \u00e9s egy Lean-p\u00e9lda arra, hogy a 72 Q5-ekvivalencia z\u00e1rt \u00e1ll\u00edt\u00e1sok k\u00f6z\u00f6tt csak igazs\u00e1g\u00e9rt\u00e9ket tan\u00fas\u00edt."}},
    {"slug": "a-probe-is-an-observable", "stem": "05-a-probe-is-an-observable", "num": "V",
     "desc": {"en": "Quantum logic as a labelled analogy only: the lattice of closed subspaces, where distributivity fails, and why probes on cached states are Boolean. Sycophancy data.",
              "hu": "A kvantumlogika csak c\u00edmk\u00e9zett analogi\u00e1k\u00e9nt: a z\u00e1rt alterek h\u00e1l\u00f3ja, ahol a disztributivit\u00e1s buk\u00e1sa, \u00e9s mi\u00e9rt Boole-szer\u0171ek a gyors\u00edt\u00f3t\u00e1razott \u00e1llapotokon fut\u00f3 szond\u00e1k. Szervilizmus-adatok."}},
    {"slug": "the-auditors-game", "stem": "06-the-auditors-game", "num": "VI",
     "desc": {"en": "A zero-sum game between an auditor and a forger, built on the probe's conditional catch rates; value 8/9; and what would show the method wrong.",
              "hu": "Nulla\u00f6sszeg\u0171 j\u00e1t\u00e9k egy ellen\u0151r \u00e9s egy hamis\u00edt\u00f3 k\u00f6z\u00f6tt, a szonda felt\u00e9teles \u00e1ldozatar\u00e1nyaira \u00e9p\u00edtve; \u00e9rt\u00e9ke 8/9; \u00e9s ami megc\u00e1foln\u00e1 a m\u00f3dszert."}},
]

SERIES_PAGES = [
    {"slug": "readme", "file": f"{SERIES_DIR}/README.md",
     "label": "README and sources", "label_hu": "README \u00e9s forr\u00e1sok",
     "desc": "Order, one-line summaries, file list and sources, Hungarian first."},
    {"slug": "notes", "file": f"{SERIES_DIR}/NOTES.md",
     "label": "Notes: what was verified, what was not", "label_hu": "Jegyzetek: mi lett ellen\u0151rizve, mi nem",
     "desc": "The verification ledger: numbers, quotations, pages, limits, corrections, open questions."},
]

SERIES_CODE_FILES = [
    ("reference/looking-inside/LectureIV.lean", "lean", "LectureIV.lean",
     "Lean 4 (core, no Mathlib), compiled with Lean 4.36.0, exit 0, no axioms: the examples of Lecture IV."),
    ("reference/looking-inside/lecture_numbers.py", "python", "lecture_numbers.py",
     "Every derived number in the lectures. It reads result files that live on the house machine, so it is not runnable from this repository alone; lecture_numbers.json is its output."),
]


def series_load():
    out = []
    for spec in SERIES:
        item = dict(spec)
        item["text"] = {}
        item["title"] = {}
        item["subtitle"] = {}
        item["words"] = {}
        item["file"] = {}
        for L in SERIES_LANGS:
            code = L["code"]
            rel = f"{SERIES_DIR}/{spec['stem']}.{code}.md"
            text = (ROOT / rel).read_text(encoding="utf-8")
            lines = text.splitlines()
            if not lines[0].startswith("# ") or not lines[1].startswith("### "):
                raise SystemExit(f"{rel}: expected '# title' then '### subtitle'")
            item["text"][code] = text
            item["title"][code] = lines[0][2:].strip()
            item["subtitle"][code] = lines[1][4:].strip()
            item["words"][code] = word_count(text)
            item["file"][code] = rel
        out.append(item)
    return out


def series_href(prefix: str, slug: str, code: str) -> str:
    return f"{prefix}{SERIES_DIR}/{slug}/{code}/"


def series_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} likeness \u00b7 {SERIES_DATE} \u00b7 Written for Drew Arrowood \u00b7 AI-written, not a historical text \u00b7 {src}</p>
  </footer>"""


def series_home_block_items(prefix: str, series) -> str:
    return ""


def build_series_home_block() -> str:
    series = series_load()
    items = []
    for L in SERIES_LANGS:
        pass
    lis = []
    for s in series:
        lis.append(
            f"""<li>
      <a href="{SERIES_DIR}/{s['slug']}/hu/">
        <span class="num">{s['num']}</span>
        <div>
          <h2 lang="hu">{esc(s['title']['hu'])}</h2>
          <p class="sub">{esc(s['title']['en'])}</p>
        </div>
      </a>
      <p class="meta slides-link"><a href="{SERIES_DIR}/{s['slug']}/en/">English</a></p>
    </li>"""
        )
    return f"""<h2 class="section-head">A second series: Looking Inside</h2>
    <p class="intro">{esc(SERIES_INTRO_EN)} <a href="{SERIES_DIR}/">Contents of the series</a>.</p>
    <ol class="lectures series-home">
      {''.join(lis)}
    </ol>"""


def series_bar(prefix: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{prefix}{SERIES_DIR}/">{esc(SERIES_TITLE)}</a>
    <span><a href="{prefix}">{esc(SITE_TITLE)}</a></span>
  </header>"""


def series_pager(series, i: int, code: str, prefix: str) -> str:
    prev = series[i - 1] if i > 0 else None
    nxt = series[i + 1] if i < len(series) - 1 else None
    label = {"hu": ("El\u0151z\u0151", "K\u00f6vetkez\u0151", "Tartalom"), "en": ("Previous", "Next", "Contents")}[code]
    prev_html = (
        f'<a class="prev" href="{series_href(prefix, prev["slug"], code)}"><span class="dir">{label[0]}</span><span class="title">{esc(prev["title"][code])}</span></a>'
        if prev else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="{series_href(prefix, nxt["slug"], code)}"><span class="dir">{label[1]}</span><span class="title">{esc(nxt["title"][code])}</span></a>'
        if nxt else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="{prefix}{SERIES_DIR}/">{label[2]}</a>
    {next_html}
  </nav>"""


def build_series_lecture(series, i: int, code: str) -> str:
    s = series[i]
    prefix = "../" * 3
    other = "en" if code == "hu" else "hu"
    other_name = {"en": "English", "hu": "Magyarul"}[other]
    switch = (
        f'<nav class="lang-switch" aria-label="Language">'
        f'<a href="{series_href(prefix, s["slug"], other)}" lang="{other}">{other_name}</a></nav>'
    )
    article = md_to_html(s["text"][code])
    # language switch goes after the title block (h1 and h3 lines)
    article = article.replace("</h3>", "</h3>" + switch, 1)
    foot_words = {"hu": "sz\u00f3", "en": "words"}[code]
    body = f"""{series_bar(prefix)}
  {series_pager(series, i, code, prefix)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>
  </main>
  {series_pager(series, i, code, prefix)}
  <p class="lecture-foot">{s['num']}/VI \u00b7 {s['words'][code]:,} {foot_words} \u00b7 <a href="{REPO_BLOB}/{s['file'][code]}">{esc(s['file'][code])}</a> \u00b7 <a href="{series_href(prefix, s['slug'], other)}">{other_name}</a></p>
  {series_footer()}
"""
    return page_shell(
        title=f"{s['title'][code]} \u00b7 {SERIES_TITLE if code == 'en' else SERIES_HU_TITLE}",
        description=s["desc"][code],
        canonical=f"{BASE_URL}/{SERIES_DIR}/{s['slug']}/{code}/",
        css_prefix=prefix,
        body_class="lecture-page",
        body=body,
        article=True,
        lang=code,
    )


def build_series_index(series) -> str:
    prefix = "../"
    sections = []
    for L in SERIES_LANGS:
        code = L["code"]
        items = []
        for s in series:
            items.append(
                f"""<li>
      <a href="{s['slug']}/{code}/">
        <span class="num">{s['num']}</span>
        <div>
          <h2>{esc(s['title'][code])}</h2>
          <p class="sub">{esc(s['subtitle'][code])}</p>
          <p class="desc">{esc(s['desc'][code])}</p>
          <p class="meta">{s['words'][code]:,} {'sz\u00f3' if code == 'hu' else 'words'}</p>
        </div>
      </a>
    </li>"""
            )
        sections.append(
            f"""<h2 class="section-head" lang="{L['lang']}" id="{'magyarul' if code == 'hu' else 'english'}">{L['name']}</h2>
    <ol class="lectures" lang="{L['lang']}">
      {''.join(items)}
    </ol>"""
        )
    refs = []
    for p in SERIES_PAGES:
        refs.append(
            f"""<li>
      <a href="{p['slug']}/">
        <span class="num">\u00b7</span>
        <div>
          <h2>{esc(p['label'])}</h2>
          <p class="sub" lang="hu">{esc(p['label_hu'])}</p>
          <p class="desc">{esc(p['desc'])}</p>
        </div>
      </a>
    </li>"""
        )
    refs.append(
        """<li>
      <a href="code/">
        <span class="num">\u00b7</span>
        <div>
          <h2>Code: the Lean file and the number script</h2>
          <p class="sub" lang="hu">K\u00f3d: a Lean-f\u00e1jl \u00e9s a sz\u00e1mol\u00f3 szkript</p>
          <p class="desc">LectureIV.lean rendered as code, and lecture_numbers.py.</p>
        </div>
      </a>
    </li>"""
    )
    body = f"""{series_bar(prefix)}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SERIES_TITLE)}</h1>
      <p class="dateline" lang="hu">{esc(SERIES_HU_TITLE)} \u00b7 {SERIES_DATE}</p>
    </header>
    <p class="intro" lang="hu">{esc(SERIES_INTRO_HU)}</p>
    <p class="intro" lang="en">{esc(SERIES_INTRO_EN)}</p>
    <p class="intro">Russell's series, which this one follows: <a href="https://drewarrowood.github.io/russell-essays/looking-inside-lectures/">Looking Inside</a>.</p>
    {''.join(sections)}
    <h2 class="section-head">Reference</h2>
    <ol class="lectures references">
      {''.join(refs)}
    </ol>
  </main>
  {series_footer()}
"""
    return page_shell(
        title=f"{SERIES_TITLE} \u00b7 {SITE_AUTHOR}",
        description=SERIES_INTRO_EN,
        canonical=f"{BASE_URL}/{SERIES_DIR}/",
        css_prefix=prefix,
        body_class="home",
        body=body,
    )


def series_simple_nav(prefix: str) -> str:
    return f"""<nav class="pager" aria-label="Series">
    <span class="prev disabled"></span>
    <a class="home" href="{prefix}{SERIES_DIR}/">Contents</a>
    <span class="next disabled"></span>
  </nav>"""


def build_series_page(spec, text: str, canonical_slug: str, description: str, title: str, source_rel: str) -> str:
    prefix = "../" * 2
    article = md_to_html(text)
    body = f"""{series_bar(prefix)}
  {series_simple_nav(prefix)}
  <main id="main" class="lecture-wrap">
    <article class="lecture reference">
      {article}
    </article>
  </main>
  {series_simple_nav(prefix)}
  <p class="lecture-foot">Reference \u00b7 <a href="{REPO_BLOB}/{source_rel}">{esc(source_rel)}</a></p>
  {series_footer()}
"""
    return page_shell(
        title=f"{title} \u00b7 {SERIES_TITLE}",
        description=description,
        canonical=f"{BASE_URL}/{SERIES_DIR}/{canonical_slug}/",
        css_prefix=prefix,
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_series_code_text() -> str:
    parts = ["# Code: the Lean file and the number script\n",
             "The Lean file is compiled with Lean 4.36.0 (core Lean, no Mathlib), exit 0, no axioms. The script reads result files that live on the house machine and is not runnable from this repository alone; its output, `lecture_numbers.json`, is in the same folder "
             f"([reference/looking-inside/]({GITHUB_REPO}/tree/main/reference/looking-inside)).\n"]
    for rel, lang, name, note in SERIES_CODE_FILES:
        code = (ROOT / rel).read_text(encoding="utf-8")
        parts.append(f"## {name}\n\n{note} Source: [{rel}]({REPO_BLOB}/{rel}).\n\n```{lang}\n{code.rstrip()}\n```\n")
    return "\n".join(parts)


def build_series(series_dir_out: Path) -> None:
    series = series_load()
    series_dir_out.mkdir(parents=True)
    (series_dir_out / "index.html").write_text(build_series_index(series), encoding="utf-8")
    for i, s in enumerate(series):
        for L in SERIES_LANGS:
            d = series_dir_out / s["slug"] / L["code"]
            d.mkdir(parents=True)
            (d / "index.html").write_text(build_series_lecture(series, i, L["code"]), encoding="utf-8")
            print(f"wrote {SERIES_DIR}/{s['slug']}/{L['code']} ({s['words'][L['code']]} words)")
    for p in SERIES_PAGES:
        text = (ROOT / p["file"]).read_text(encoding="utf-8")
        d = series_dir_out / p["slug"]
        d.mkdir()
        (d / "index.html").write_text(
            build_series_page(p, text, p["slug"], p["desc"], title_from(text), p["file"]), encoding="utf-8")
        print(f"wrote {SERIES_DIR}/{p['slug']}")
    d = series_dir_out / "code"
    d.mkdir()
    (d / "index.html").write_text(
        build_series_page(None, build_series_code_text(), "code",
                          "LectureIV.lean and lecture_numbers.py, rendered as code.",
                          "Code: the Lean file and the number script", "reference/looking-inside/LectureIV.lean"),
        encoding="utf-8")
    print(f"wrote {SERIES_DIR}/code")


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
    build_series(DOCS / SERIES_DIR)
    print(f"built {len(lectures)} lectures into {DOCS}")


if __name__ == "__main__":
    main()
