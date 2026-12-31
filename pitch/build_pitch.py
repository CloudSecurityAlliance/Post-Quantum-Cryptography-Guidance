#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate pitch/pitch.html (CSA-branded 16:9 slides) from pitch/pitch.md.

pitch.md is the only source for slide text, speaker notes and links. Run this
script after editing it; run with --check to fail when pitch.html is stale.
Standard library only; no network access.

Markdown conventions understood (one slide per "## NN — Title" section):
  <!-- slide: label="..." surface="dark|light|gradient" [cards="figures"] -->
  *Lead sentence.*                         italic paragraph under the title
  - **Label:** text                        one card per bullet
  **Whole-line bold.**                     emphasized paragraph
  Sources / next steps: [a](url) · [b](url) link row
  > **Speaker notes:** text                notes below the slide frame
  anything else                            ordinary paragraph
Inline: **bold**, *italic*, [text](url).
"""
import argparse
import html
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "pitch.md"
TARGET = HERE / "pitch.html"

LIB = "https://cdn.jsdelivr.net/gh/CloudSecurityAlliance/CSA-Component-Library@6ee60c57474807f5bb5abd5fb8b5f2293a510c7b"
LIB_FILES = [
    "tokens/colors.css", "tokens/typography.css", "tokens/spacing.css", "tokens/shadows.css",
    "base/reset.css", "base/utility.css", "base/fixes.css",
    "components/surfaces.css", "components/cards.css", "components/buttons.css",
]
LOGO = {"dark": f"{LIB}/src/assets/logos/csa-logo-white.svg",
        "light": f"{LIB}/src/assets/logos/csa-logo-rgb.svg",
        "gradient": f"{LIB}/src/assets/logos/csa-logo-rgb.svg"}
REPO = "https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance/blob/main/"
NEW_TAB = ' target="_blank" rel="noopener noreferrer"'


LINK = re.compile(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")


def emphasis(text):
    """Escape plain text and convert **bold** and *italic*; soft line breaks become spaces."""
    out = html.escape(re.sub(r"\s*\n\s*", " ", text), quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    return re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", out)


def safe_url(url, where):
    if not re.match(r"https?://[^\s\"'<>]+$", url):
        sys.exit(f"{where}: only absolute http(s) links are allowed, found {url!r}")
    return html.escape(url)


def inline(text, where="pitch.md"):
    """Convert inline Markdown (links, bold, italic) to HTML. Emphasis never touches link targets,
    and leftover asterisks (unbalanced or spanning a link) stop the build rather than leak into the slide."""
    out, pos = [], 0
    for m in LINK.finditer(text):
        out.append(emphasis(text[pos:m.start()]))
        out.append(f'<a href="{safe_url(m.group(2), where)}"{NEW_TAB}>{emphasis(m.group(1))}</a>')
        pos = m.end()
    out.append(emphasis(text[pos:]))
    if "](" in LINK.sub("", text):
        sys.exit(f"{where}: link could not be parsed (nested parentheses in the URL?) in {text[:70]!r}")
    result = "".join(out)
    if "*" in re.sub(r"<[^>]+>", "", result):
        sys.exit(f"{where}: unbalanced or unsupported emphasis in {text[:70]!r}")
    return result


def parse(md):
    head, *parts = re.split(r"^## ", md, flags=re.M)
    title = re.search(r"^# (.+)$", head, flags=re.M).group(1).strip()
    based = re.search(r"^(Based on .+?)\.(?:\s|$)", head, flags=re.M)
    credit = re.search(r'^Credit when you reuse it: "(.+?)"', head, flags=re.M)
    if not (based and credit):
        sys.exit("pitch.md header must keep its 'Based on ...' and 'Credit when you reuse it' lines")
    slides = []
    for part in parts:
        part = re.sub(r"\n---\s*$", "", part.strip())
        heading, _, body = part.partition("\n")
        m = re.match(r"(\d+) — (.+)$", heading.strip())
        if not m:
            sys.exit(f"unexpected slide heading: {heading!r}")
        meta_m = re.search(r"<!--\s*slide:(.*?)-->", body)
        if not meta_m:
            sys.exit(f"slide {m.group(1)} has no <!-- slide: ... --> comment")
        meta = dict(re.findall(r'(\w+)="([^"]*)"', meta_m.group(1)))
        if meta.get("surface") not in LOGO or not meta.get("label"):
            sys.exit(f"slide {m.group(1)} needs label= and surface=dark|light|gradient")
        body = body.replace(meta_m.group(0), "")
        blocks = [b.strip() for b in re.split(r"\n\s*\n", body) if b.strip()]
        slides.append({"num": int(m.group(1)), "title": m.group(2).strip(), "meta": meta, "blocks": blocks})
    return title, based.group(1), credit.group(1), slides


def render_blocks(blocks, figures, where):
    out, notes, cards = [], None, []

    def flush_cards():
        if cards:
            cls = "deck-cards deck-figures" if figures else "deck-cards"
            out.append(f'<div class="{cls}" style="--cols:{len(cards)}">' + "".join(cards) + "</div>")
            cards.clear()

    pieces = []
    for b in blocks:
        # A bullet, the start of a block quote, or the end of one begins a new piece even without a blank line.
        current, prev_quote = [], None
        for line in b.split("\n"):
            line = re.sub(r"^ {1,3}(?=>)", "", line)  # up to three leading spaces before ">" still start a quote
            quote = line.startswith(">")
            if current and (line.startswith("- ") or quote != prev_quote or line.startswith("> **Speaker notes:**")):
                pieces.append("\n".join(current))
                current = []
            current.append(line)
            prev_quote = quote
        pieces.append("\n".join(current))
    for b in pieces:
        if b.startswith("- "):
            labelled = re.fullmatch(r"- \*\*([^*]+?):\*\* (.+)", b, flags=re.S)
            if labelled:
                cards.append(f'<div class="csa-card"><h3>{inline(labelled.group(1), where)}</h3>'
                             f'<p>{inline(labelled.group(2), where)}</p></div>')
            else:
                cards.append(f'<div class="csa-card"><p>{inline(b[2:], where)}</p></div>')
            continue
        flush_cards()
        if b.startswith(">"):
            text = re.sub(r"^>\s?", "", b, flags=re.M)
            if not text.startswith("**Speaker notes:**"):
                sys.exit(f"{where}: block quotes are only supported for '> **Speaker notes:**'")
            if notes is not None:
                sys.exit(f"{where}: more than one speaker-notes block")
            body_text = text[len("**Speaker notes:**"):].strip()
            if "**Speaker notes:**" in body_text:
                sys.exit(f"{where}: more than one speaker-notes marker")
            notes = inline(body_text, where)
        elif b.startswith("Sources / next steps:"):
            rest = b[len("Sources / next steps:"):]
            links = LINK.findall(rest)
            if not links or "](" in LINK.sub("", rest) or LINK.sub("", rest).replace("·", "").strip():
                sys.exit(f"{where}: a 'Sources / next steps:' line may contain only links separated by ' · '")
            out.append('<p class="deck-links">' + " ".join(
                f'<a class="csa-go" href="{safe_url(u, where)}"{NEW_TAB}>{inline(t, where)} ↗</a>' for t, u in links) + "</p>")
        elif re.fullmatch(r"\*\*[^*]+\*\*", b):
            out.append(f'<p class="deck-strong">{inline(b, where)}</p>')
        elif re.fullmatch(r"\*[^*]+\*", b):
            out.append(f'<p class="deck-lead">{inline(b[1:-1], where)}</p>')
        else:
            out.append(f"<p>{inline(b, where)}</p>")
    flush_cards()
    return "".join(out), notes or ""


def build(md):
    title, based, credit, slides = parse(md)
    total = len(slides)
    sections = []
    for i, s in enumerate(slides, 1):
        if s["num"] != i:
            sys.exit(f"slide numbers must run 01..{total:02d}; found {s['num']:02d} at position {i}")
        meta, surface = s["meta"], s["meta"]["surface"]
        tone = ' data-tone="deep"' if surface == "dark" else ""
        tag = "h1" if i == 1 else "h2"
        where = f"pitch.md slide {i:02d}"
        body, notes = render_blocks(s["blocks"], meta.get("cards") == "figures", where)
        credit_html = ""
        if i == total:
            credit_html = (f'<p class="deck-credit">Slide text: {inline(credit, "pitch.md credit line")} CSA styling and logo are only for CSA staff, '
                           f'contractors and volunteers presenting for CSA, or uses CSA has approved in writing; otherwise use the '
                           f'<a href="{REPO}pitch/pitch.md">Markdown version</a> (<a href="{REPO}pitch/README.md#branding-and-rights">CSA branding terms</a>).</p>')
        notes_html = (f'<details class="deck-notes"><summary>Speaker notes</summary><p>{notes}</p></details>' if notes else "")
        sections.append(
            f'<section id="slide-{i}" class="deck-slide{" deck-cover" if i == 1 else ""}" aria-labelledby="title-{i}">'
            f'<div class="deck-frame" data-surface="{surface}"{tone}>'
            f'<div class="deck-body"><span class="csa-kicker{" csa-kicker-blue" if surface == "gradient" else ""}">{i:02d} / {total:02d} &nbsp;·&nbsp; {html.escape(meta["label"])}</span>'
            f'<{tag} class="csa-title" id="title-{i}" tabindex="-1">{inline(s["title"], where)}</{tag}><div class="csa-rule"></div>'
            f"{body}</div>"
            f'<div class="deck-foot"><span>{html.escape(based)}</span>{credit_html}'
            f'<img class="deck-logo" src="{LOGO[surface]}" alt="Cloud Security Alliance" width="160" height="84"></div>'
            f"</div>{notes_html}</section>")
    css_href = "https://cdn.jsdelivr.net/combine/" + ",".join(
        f"gh/CloudSecurityAlliance/CSA-Component-Library@6ee60c57474807f5bb5abd5fb8b5f2293a510c7b/src/{f}" for f in LIB_FILES)
    return TEMPLATE.format(title=html.escape(title), css=css_href, short=html.escape(title.split(" — ")[0]),
                           total=total, slides="\n".join(sections))


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<!-- Generated by pitch/build_pitch.py from pitch/pitch.md; edit the Markdown, not this file. -->
<!-- CSA Component Library and CSA logo: proprietary, linked not copied; authorized CSA use only. See pitch/README.md and licenses/THIRD-PARTY-NOTICES.md. -->
<link rel="stylesheet" href="https://use.typekit.net/tsm2vln.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Red+Hat+Text:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="{css}">
<style>
/* Local 16:9 slide layout; the library has no presentation component. Sizes use container units so text scales with the frame. */
body {{background:var(--n800,#1d2330);margin:0}}
.deck-controls {{position:sticky;top:0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:10px 24px;min-height:56px;box-sizing:border-box}}
.deck-controls[hidden], .deck-slide[hidden] {{display:none!important}}
.deck-controls nav {{display:flex;align-items:center;gap:8px;flex-wrap:wrap}}
.deck-controls button:disabled {{opacity:.45;cursor:default}}
.deck-controls #counter {{color:#fff;font-variant-numeric:tabular-nums;min-width:4.5em;text-align:center}}
.deck-controls button:focus-visible, .deck-slide a:focus-visible, .deck-slide summary:focus-visible {{outline:3px solid var(--o500,#ff7a00);outline-offset:3px}}
main {{display:flex;flex-direction:column;align-items:center;gap:32px;padding:16px 16px 48px}}
.deck-slide {{width:min(calc(100vw - 32px), 1280px);scroll-margin-top:72px;padding:0;margin:0}}
body.deck-single {{height:100svh;display:flex;flex-direction:column;overflow:hidden}}
body.deck-single main {{flex:1;min-height:0;container-type:size;overflow-y:auto;padding:16px}}
body.deck-single .deck-slide {{width:min(calc(100cqw - 32px), calc((100cqh - 44px) * 16 / 9))}}
/* Fallback colors if the library stylesheet fails to load; zero specificity, so the library wins when present. */
:where(.deck-frame) {{background:#fff;color:#2f3a48}}
:where(.deck-frame[data-surface="dark"]) {{background:#102a55;color:#fff}}
:where(.deck-frame[data-surface="gradient"]) {{background:#f3f6fa}}
:where(.deck-controls) {{background:#0c2040;color:#fff}}
.deck-frame {{position:relative;aspect-ratio:16/9;container-type:inline-size;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 8px 32px rgba(0,0,0,.35)}}
.deck-body {{flex:1;display:flex;flex-direction:column;justify-content:center;padding:3.2cqw 4.6cqw 0;min-height:0}}
.deck-frame .csa-kicker {{font-size:max(11px,1.05cqw);letter-spacing:.12em;margin:0 0 .6cqw}}
.deck-frame .csa-title {{font-size:3.5cqw;line-height:1.08;margin:0}}
.deck-frame .csa-title:focus {{outline:none}}
.deck-frame p a {{color:var(--b500);text-decoration:underline;text-underline-offset:.15em}}
[data-surface="dark"] .deck-frame p a, .deck-frame[data-surface="dark"] p a {{color:var(--b300)}}
.deck-cover .csa-title {{font-size:5.6cqw}}
.deck-frame .csa-rule {{margin:1.1cqw 0 1.3cqw;width:4cqw}}
.deck-frame p {{font-size:1.45cqw;line-height:1.38;margin:0 0 .9cqw;max-width:88cqw}}
.deck-frame .deck-lead {{font-size:1.55cqw;font-style:italic}}
.deck-cover .deck-lead {{font-size:2cqw}}
.deck-frame .deck-strong {{font-size:1.5cqw}}
[data-surface="dark"] .deck-strong strong {{color:#fff}}
.deck-cards {{display:grid;grid-template-columns:repeat(var(--cols),1fr);gap:1.4cqw;margin:.6cqw 0 1.3cqw}}
.deck-frame .csa-card {{padding:1.3cqw 1.5cqw;border-radius:.6cqw;margin:0}}
.deck-frame .csa-card h3 {{font-size:1.5cqw;margin:0 0 .5cqw;line-height:1.2}}
.deck-frame .csa-card p {{font-size:max(12px,1.22cqw);margin:0;line-height:1.35}}
.deck-figures .csa-card h3 {{font-size:3cqw;letter-spacing:-.03em;color:var(--b500)}}
.deck-frame .deck-links {{font-size:max(12px,1.15cqw);display:flex;flex-wrap:wrap;gap:.4cqw 1.6cqw;margin-top:.4cqw}}
.deck-frame .deck-links a {{font-size:inherit}}
.deck-foot {{display:flex;align-items:flex-end;gap:2cqw;padding:1cqw 3.4cqw 2cqw 4.6cqw}}
.deck-foot > span {{font-size:max(11px,.9cqw);white-space:nowrap;color:var(--n500,#4a5565)}}
.deck-frame .deck-credit {{font-size:max(10px,.78cqw);line-height:1.35;margin:0;flex:1}}
.deck-frame .deck-foot p.deck-credit a {{color:inherit;text-decoration:underline}}
/* The logo SVG includes its own clear space: the mark is about 74% of the image width, so 135px keeps the mark above the 100px minimum. */
.deck-logo {{display:block;margin-left:auto;width:max(135px,12cqw);height:auto;flex:none}}
[data-surface="dark"] .deck-foot > span {{color:var(--n75)}}
.deck-notes {{margin-top:12px;color:#e8ecf3;font-size:15px;line-height:1.5;max-width:90ch}}
.deck-notes summary {{cursor:pointer;color:#fff}}
.deck-notes p {{margin:.5em 0 0}}
@media (max-width:767px), (max-height:600px) {{
 .deck-controls {{position:static}}
 body.deck-single {{height:auto;display:block;overflow:visible}}
 body.deck-single main {{container-type:normal;overflow:visible}}
 .deck-slide, body.deck-all .deck-slide, body.deck-single .deck-slide {{width:100%}}
 .deck-frame {{aspect-ratio:auto;container-type:normal}}
 .deck-body {{padding:24px 18px 0}}
 .deck-frame .csa-kicker {{font-size:12px}} .deck-frame .csa-title {{font-size:28px}} .deck-cover .csa-title {{font-size:34px}}
 .deck-frame .csa-rule {{margin:12px 0;width:40px}}
 .deck-frame p, .deck-frame .deck-lead, .deck-frame .deck-strong, .deck-cover .deck-lead {{font-size:16px}}
 .deck-cards {{grid-template-columns:1fr;gap:10px;margin:8px 0 14px}}
 .deck-frame .csa-card {{padding:12px 14px;border-radius:6px}} .deck-frame .csa-card h3 {{font-size:16px}} .deck-frame .csa-card p {{font-size:15px}}
 .deck-figures .csa-card h3 {{font-size:26px}}
 .deck-frame .deck-links {{font-size:14px;gap:6px 14px}}
 .deck-foot {{flex-wrap:wrap;padding:16px 18px 18px}} .deck-foot > span {{font-size:12px;white-space:normal}} .deck-frame .deck-credit {{font-size:11px;flex-basis:100%}}
}}
@media print {{
 @page {{size:13.333in 7.5in;margin:0}}
 body, body.deck-single {{background:#fff;height:auto;display:block;overflow:visible}}
 .deck-controls, .deck-notes {{display:none!important}}
 main, body.deck-single main {{display:block;padding:0;container-type:normal;overflow:visible}}
 .deck-slide, .deck-slide[hidden] {{display:block!important;width:13.333in;break-after:page;page-break-after:always}}
 .deck-slide:last-child {{break-after:auto;page-break-after:auto}}
 .deck-frame {{width:13.333in;height:7.5in;aspect-ratio:auto;box-shadow:none;break-inside:avoid;print-color-adjust:exact;-webkit-print-color-adjust:exact}}
}}
</style>
</head>
<body>
<header class="deck-controls" data-surface="dark" data-tone="deep" hidden>
  <span class="csa-kicker-sub">{short}</span>
  <nav aria-label="Slide controls">
    <button type="button" class="csa-btn csa-btn-secondary csa-btn-sm" id="prev" aria-label="Previous slide">← Prev</button>
    <span id="counter" aria-live="polite">1 / {total}</span>
    <button type="button" class="csa-btn csa-btn-primary csa-btn-sm" id="next" aria-label="Next slide">Next →</button>
    <button type="button" class="csa-btn csa-btn-secondary csa-btn-sm" id="all" aria-pressed="false">All slides</button>
    <button type="button" class="csa-btn csa-btn-secondary csa-btn-sm" id="full">Fullscreen</button>
  </nav>
</header>
<main>
{slides}
</main>
<script>
/* SPDX-License-Identifier: MIT
   Copyright (c) 2026 the respective project contributors.
   Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
   THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
   Original presentation navigation. No telemetry, persistence or network requests. */
(() => {{
 const slides=[...document.querySelectorAll('.deck-slide')];
 const controls=document.querySelector('.deck-controls'),main=document.querySelector('main');
 const prev=document.getElementById('prev'),next=document.getElementById('next'),all=document.getElementById('all'),full=document.getElementById('full'),counter=document.getElementById('counter');
 function fromHash(){{const m=/^#slide-([1-9][0-9]*)$/.exec(location.hash);return (m&&Number(m[1])<=slides.length)?Number(m[1])-1:0;}}
 let index=fromHash(), expanded=false;
 function render(focus=false) {{
   document.body.classList.toggle('deck-all',expanded);document.body.classList.toggle('deck-single',!expanded);
   slides.forEach((slide,i)=>slide.hidden=!expanded&&i!==index);
   prev.disabled=expanded||index===0;next.disabled=expanded||index===slides.length-1;
   counter.textContent=expanded?slides.length+' slides':(index+1)+' / '+slides.length;
   all.setAttribute('aria-pressed',String(expanded));
   if(!expanded){{const h='#slide-'+(index+1);if(location.hash!==h){{try{{history.replaceState(null,'',h)}}catch{{}}}}window.scrollTo(0,0);main.scrollTop=0;if(focus)slides[index].querySelector('h1,h2').focus({{preventScroll:true}});}}
 }}
 function go(delta){{if(expanded)return;index=Math.max(0,Math.min(slides.length-1,index+delta));render(true)}}
 prev.addEventListener('click',()=>go(-1));next.addEventListener('click',()=>go(1));
 window.addEventListener('hashchange',()=>{{index=fromHash();if(!expanded)render(true);}});
 all.addEventListener('click',()=>{{expanded=!expanded;render(!expanded);if(expanded)slides[index].scrollIntoView({{block:'start'}});}});
 if(!document.fullscreenEnabled||!document.documentElement.requestFullscreen)full.hidden=true;
 full.addEventListener('click',async()=>{{try{{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}}catch{{}}}});
 document.addEventListener('fullscreenchange',()=>full.textContent=document.fullscreenElement?'Exit fullscreen':'Fullscreen');
 document.addEventListener('keydown',e=>{{if(e.defaultPrevented||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||expanded||e.target.closest('a,button,input,textarea,select,summary,[contenteditable]'))return;
   if(['ArrowRight','PageDown',' '].includes(e.key)){{e.preventDefault();go(1)}}
   else if(['ArrowLeft','PageUp'].includes(e.key)){{e.preventDefault();go(-1)}}
   else if(e.key==='Home'){{e.preventDefault();index=0;render(true)}}
   else if(e.key==='End'){{e.preventDefault();index=slides.length-1;render(true)}}
 }});
 controls.hidden=false;render();
}})();
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if pitch.html is not up to date")
    args = ap.parse_args()
    out = build(SOURCE.read_text(encoding="utf-8"))
    if args.check:
        current = TARGET.read_text(encoding="utf-8") if TARGET.exists() else ""
        if current != out:
            print("pitch/pitch.html is out of date; run python3 pitch/build_pitch.py", file=sys.stderr)
            return 1
        print("pitch/pitch.html is up to date")
        return 0
    TARGET.write_text(out, encoding="utf-8")
    print(f"wrote {TARGET.relative_to(HERE.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
