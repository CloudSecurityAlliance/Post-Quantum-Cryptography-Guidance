# SPDX-License-Identifier: MIT
"""Generate pqc-reasons-to-wait.svg: python3 pqc-reasons-to-wait.py pqc-reasons-to-wait.svg
Dates come from data/history/events.md and docs/csa-pqc-timeline.md; see pqc-reasons-to-wait.md."""
import sys
from datetime import date
from xml.sax.saxutils import escape as esc

W, H = 1060, 900
X0, X1, Y0, Y1 = 40, 1020, 2014, 2027
PX = (X1 - X0) / (Y1 - Y0)
NAVY, GREY, GRID = "#0C2040", "#59626F", "#899CAC"
RED, REDF = "#CB002B", "#FCE7E8"
GREEN = "#008757"
AMBER, AMBERF = "#B07A00", "#FFF3CF"
AMBERT = "#7A5300"  # darker amber for text contrast
BLUEF = "#DCE6F0"


def x(d):
    y, m, dd = (list(map(int, d.split("-"))) + [1, 1])[:3]
    start = date(y, 1, 1)
    frac = (date(y, m, dd) - start).days / (date(y + 1, 1, 1) - start).days
    return round(X0 + (y + frac - Y0) * PX, 1)


out = []
a = out.append


def text(tx, ty, s, size=12, weight=None, fill=None, anchor=None, style=None, deco=None):
    attrs = f'x="{tx}" y="{ty}" font-size="{size}"'
    if weight:
        attrs += f' font-weight="{weight}"'
    if fill:
        attrs += f' fill="{fill}"'
    if anchor:
        attrs += f' text-anchor="{anchor}"'
    if style:
        attrs += f' font-style="{style}"'
    if deco:
        attrs += f' text-decoration="{deco}"'
    a(f"<text {attrs}>{esc(s)}</text>")


TITLE = "The reasons to wait, and what answered them"
DESC = (
    "The case for starting a move to post-quantum cryptography has stayed the same: vulnerable encrypted data captured "
    "today can be decrypted later, and migration takes years. What changed is what organizations can act on. "
    "Timeline from 2014 to 2026 of five reasons an organization might give for waiting, paraphrased by this project. "
    "Four are shown as bars ending at a dated milestone addressing them. "
    "We're waiting for a production tool to enable it by default: Google ran a Chrome Canary experiment in 2016, and in April 2022 OpenSSH 9.0 "
    "enabled a hybrid post-quantum key exchange by default; Signal (2023) and Apple (2024) then announced support, and the "
    "IETF published hybrid key exchange for TLS 1.3 as RFC 10024 in August 2026. "
    "NIST hasn't picked its algorithms yet: NIST called for algorithms in December 2016, announced 69 first-round candidates "
    "in December 2017, named finalists in July 2020 and picked its first four competition algorithms in July 2022. "
    "The competition's first standards aren't final: drafts in August 2023; FIPS 203, 204 and 205 final in August 2024. "
    "There's no deadline: in 2022 National Security Memorandum 10 set a goal of 2035 and NSA's CNSA 2.0 followed; in "
    "December 2024 NSA reported required dates for national security systems; in June 2026 Executive Order 14412 required key "
    "establishment by 2030 and signatures by 2031 for US federal high value assets and high impact systems, excluding "
    "national security systems. These federal requirements set no common deadline for other organizations. "
    "The fifth reason, we don't know where our cryptography is, continues past 2026: no outside event removes it, only an "
    "inventory of your own systems. "
    "Side note: the estimated quantum machine for breaking RSA-2048 fell from 20 million noisy qubits in eight hours "
    "(2019 estimate) to under one million in under a week (2025 estimate); these are paper estimates and no such machine exists. "
    "A band along the bottom shows CSA's quantum-safe work alongside, 12 years from its working group charter opened for "
    "comment in October 2014 to December 2026: 2015, data captured now can be decrypted later; 2017, start now and manage it "
    "as a risk; 2019, the X + Y > Z test, inventory and crypto-agility; 2021, a project plan; 2024, a mapping to the Cloud "
    "Controls Matrix; August 2026, key management; December 2026, start with one critical service within 30 days. "
    "The band shows what CSA published and when, not that it caused the events above. Some CSA examples later dated: papers "
    "up to 2021 listed SIKE and Rainbow among candidates, though a 2021 paper warned candidates might be dropped; SIKE was "
    "broken in 2022 and an attack on Rainbow recovered keys for its smallest second-round parameters; CSA sources have "
    "differed on quantum key distribution. A University of Waterloo researcher presented X + Y > Z at an ETSI workshop in "
    "2013. Draft. See the companion source notes."
)

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">')
a(f'<title id="title">{esc(TITLE)}</title>')
a(f'<desc id="desc">{esc(DESC)}</desc>')
a('<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
  f'<rect width="7" height="7" fill="{REDF}"/><line x1="0" y1="0" x2="0" y2="7" stroke="#FFFFFF" stroke-width="4"/></pattern>'
  f'<linearGradient id="fadein" x1="0" x2="1"><stop offset="0" stop-color="{REDF}" stop-opacity="0"/>'
  f'<stop offset="1" stop-color="{REDF}"/></linearGradient>'
  f'<linearGradient id="fadeamber" x1="0" x2="1"><stop offset="0" stop-color="{AMBERF}" stop-opacity="0"/>'
  f'<stop offset="1" stop-color="{AMBERF}"/></linearGradient></defs>')
a(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
a(f'<g font-family="Arial,sans-serif" fill="{NAVY}">')

text(24, 38, TITLE, 30, "700")
text(24, 65, "Post-quantum cryptography, 2014 to 2026. The case for starting hasn’t changed: data captured now can be decrypted later, and migration takes years.", 15)
text(24, 87, "What changed is what organizations can act on.", 16, "700")
text(1036, 37, "DRAFT · DEC 2026", 12, "700", GREY, "end")

# Year axis
AXIS_Y, GRID_TOP, GRID_BOT = 124, 132, 792
for yr in range(Y0, Y1 + 1):
    gx = x(f"{yr}-01-01")
    text(gx, AXIS_Y, str(yr), 12, anchor="middle", fill=GREY)
    a(f'<path d="M{gx} {GRID_TOP} V{GRID_BOT}" stroke="{GRID}" opacity=".35"/>')

BAR_H = 20


def tick(tx, by, label, anchor="start"):
    a(f'<circle cx="{tx}" cy="{by + BAR_H / 2}" r="4" fill="#FFFFFF" stroke="{GREY}" stroke-width="1.5"/>')
    text(tx if anchor != "start" else tx - 4, by + BAR_H + 16, label, 11, fill=GREY, anchor=anchor)


def gone(gx, by):
    cy = by + BAR_H / 2
    a(f'<circle cx="{gx}" cy="{cy}" r="11" fill="{GREEN}"/>')
    a(f'<path d="M{gx - 5} {cy} l4 4 l7 -8" fill="none" stroke="#FFFFFF" stroke-width="2.6" '
      'stroke-linecap="round" stroke-linejoin="round"/>')


def reason(row_y, label, end):
    """Label above the bar; bar from the left edge of the displayed period to the dated milestone."""
    text(X0, row_y, label, 17, "700", GREY)
    by = row_y + 10
    ex = x(end)
    a(f'<rect x="{X0}" y="{by}" width="{x("2015-06-01") - X0}" height="{BAR_H}" fill="url(#fadein)"/>')
    a(f'<rect x="{x("2015-06-01")}" y="{by}" width="{ex - x("2015-06-01")}" height="{BAR_H}" fill="{REDF}"/>')
    return by, ex


ROW = 92
r1 = 168

# 1. Not switched on in everyday tools
by, ex = reason(r1, "“We’re waiting for a production tool to enable it by default.”", "2022-04-08")
tick(x("2016-07-07"), by, "2016: Chrome Canary experiment")
gone(ex, by)
text(ex + 18, by + 9, "Apr 2022: OpenSSH 9.0 enables a hybrid", 13, "700")
text(ex + 18, by + 25, "post-quantum key exchange by default", 13, "700")
text(ex + 18, by + 41, "then Signal (2023) and Apple (2024) announce support;", 11, fill=GREY)
text(ex + 18, by + 55, "IETF: hybrid key exchange for TLS 1.3, RFC 10024 (2026)", 11, fill=GREY)

# 2. NIST hasn't picked
r2 = r1 + ROW
by, ex = reason(r2, "“NIST hasn’t picked its algorithms yet.”", "2022-07-05")
tick(x("2016-12-20"), by, "Dec 2016: NIST call")
tick(x("2017-12-21"), by, "")
text(x("2017-12-21") - 4, by + BAR_H + 30, "2017: 69 candidates", 11, fill=GREY)
tick(x("2020-07-22"), by, "2020: finalists")
gone(ex, by)
text(ex + 18, by + 9, "Jul 2022: NIST picks its first", 13, "700")
text(ex + 18, by + 25, "four competition algorithms", 13, "700")
text(ex + 18, by + 41, "Kyber, Dilithium, Falcon, SPHINCS+", 11, fill=GREY)

# 3. NIST's standards aren't final
r3 = r2 + ROW
by, ex = reason(r3, "“The competition’s first standards aren’t final.”", "2024-08-13")
tick(x("2023-08-24"), by, "2023: drafts", anchor="end")
gone(ex, by)
text(ex + 18, by + 9, "Aug 2024: FIPS 203,", 13, "700")
text(ex + 18, by + 25, "204 and 205 final", 13, "700")

# 4. No deadline: goals and planning from 2022 (hatched), required dates for some systems later
r4 = r3 + ROW
by, ex = reason(r4, "“There’s no deadline.”", "2026-06-22")
g1, g2, g3 = x("2022-05-04"), x("2022-09-07"), x("2024-12-15")
a(f'<rect x="{g1}" y="{by}" width="{ex - g1}" height="{BAR_H}" fill="url(#hatch)"/>')
tick(g1, by, "")
tick(g2, by, "")
tick(g3, by, "")
text(g1 + 4, by + BAR_H + 16, "2022: goal of 2035 (NSM-10, May);", 11, fill=GREY, anchor="end")
text(g1 + 4, by + BAR_H + 30, "NSA CNSA 2.0 (Sep)", 11, fill=GREY, anchor="end")
text(g3, by + BAR_H + 16, "Dec 2024: NSA reports required", 11, fill=GREY, anchor="middle")
text(g3, by + BAR_H + 30, "dates for national security systems", 11, fill=GREY, anchor="middle")
gone(ex, by)
text(1036, r4 - 16, "Jun 2026: EO 14412, for federal high value assets and high impact systems:", 13, "700", anchor="end")
text(1036, r4, "key establishment by 2030, signatures by 2031; excludes national security systems", 11,
     fill=GREY, anchor="end")

# 5. The one that remains
r5 = r4 + ROW + 6
text(X0, r5, "“We don’t know where our cryptography is.”", 17, "700", AMBERT)
by = r5 + 10
a(f'<rect x="{X0}" y="{by}" width="{x("2015-06-01") - X0}" height="{BAR_H}" fill="url(#fadeamber)"/>')
a(f'<path d="M{x("2015-06-01")} {by} H{X1 + 8} l12 {BAR_H / 2} l-12 {BAR_H / 2} H{x("2015-06-01")} Z" '
  f'fill="{AMBERF}" stroke="{AMBER}" stroke-width="1.2"/>')
text(1036, r5, "Still here. No outside event removes it:", 13, "700", AMBERT, "end")
text(1036, by + BAR_H + 17, "it takes an inventory of your own systems.", 13, "700", AMBERT, "end")

# Side note: R06
ny = r5 + 76
a(f'<rect x="{X0}" y="{ny - 18}" width="{X1 - X0}" height="44" rx="4" fill="#F4F6F8"/>')
text(X0 + 12, ny, "Meanwhile, the estimated machine shrank.", 13, "700")
text(X0 + 12, ny + 17, "Breaking RSA-2048: 20 million noisy qubits in eight hours (2019 estimate), then under one million "
     "in under a week (2025). Paper estimates; no such machine exists.", 12, fill=GREY)

# CSA band
cy = ny + 110
text(X0, cy - 52, "CSA’s quantum-safe work, alongside: 12 years, October 2014 to December 2026", 17, "700")
bx0, bx1 = x("2014-10-24"), x("2026-12-04")
a(f'<rect x="{bx0}" y="{cy}" width="{bx1 - bx0}" height="14" rx="7" fill="{BLUEF}"/>')
marks = [
    ("2014-10-24", "2014: Working group|charter for comment", "up", "start"),
    ("2015-05-19", "2015: Data captured now can be decrypted later", "down", "start"),
    ("2017-03-13", "2017: Start now; manage it as a risk", "up", "start"),
    ("2019-05-23", "2019: X + Y > Z; inventory; crypto-agility", "down", "start"),
    ("2021-10-19", "2021: A project plan", "up", "start"),
    ("2024-07-30", "2024: Mapped to the Cloud Controls Matrix", "down", "middle"),
    ("2026-08-19", None, "up", None),
    ("2026-12-04", "Aug 2026: Key management|Dec: start with one critical|service within 30 days", "up", "end"),
]
for d, label, pos, anchor in marks:
    mx = x(d)
    a(f'<circle cx="{mx}" cy="{cy + 7}" r="6" fill="{NAVY}" stroke="#FFFFFF" stroke-width="2"/>')
    if label is None:
        continue
    if pos == "up":
        a(f'<path d="M{mx} {cy - 1} V{cy - 12}" stroke="{NAVY}"/>')
        tx = mx - 4 if anchor == "start" else (mx + 4 if anchor == "end" else mx)
        lines = label.split("|")
        for k, ln in enumerate(lines):
            text(tx, cy - 16 - 14 * (len(lines) - 1 - k), ln, 12, anchor=anchor if anchor != "start" else None)
    else:
        a(f'<path d="M{mx} {cy + 15} V{cy + 26}" stroke="{NAVY}"/>')
        tx = mx - 4 if anchor == "start" else mx
        text(tx, cy + 40, label, 12, anchor=anchor if anchor != "start" else None)

# Footnotes
fy = cy + 76
notes = [
    "Some CSA examples later dated: papers up to 2021 listed SIKE and Rainbow among candidates, though a 2021 paper warned that "
    "candidates might be dropped.",
    "SIKE was broken in 2022, and an attack on Rainbow recovered keys for its smallest second-round parameters. CSA sources "
    "have differed on QKD.",
    "A University of Waterloo researcher presented X + Y > Z at an ETSI workshop in 2013 (R10). The band shows what CSA "
    "published and when, not that it caused the events above.",
    "The reasons in quotation marks are this project’s paraphrases, not quotations. Records and sources: "
    "data/graphics/pqc-reasons-to-wait.md. Draft, not reviewed by a cryptographer.",
]
for i, n in enumerate(notes):
    text(24, fy + i * 18, n, 11, fill=GREY)

a("</g></svg>")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
