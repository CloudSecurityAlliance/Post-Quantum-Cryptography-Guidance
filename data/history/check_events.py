#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check events.md: are the supporting words still in each source, and does docs/pqc-history.md agree with the records?

Usage: python3 data/history/check_events.py [--offline] [ID ...]
Standard library only. PDF sources also need pdftotext. Exit code 1 means something needs fixing.
It can't tell whether our sentence is a fair reading of the words, or whether the source is right. A reader has to do that.
"""
import html, importlib.util, io, pathlib, re, sys, time, urllib.error, zipfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PAGE = ROOT / "docs" / "pqc-history.md"
FIELDS = ["What happened", "Date is", "Source"]

spec = importlib.util.spec_from_file_location("check_quotes", ROOT / "data" / "evidence" / "check_quotes.py")
cq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cq)  # fetching and text matching are shared with the quote records
cq.HOSTS = cq.HOSTS | {
    "csrc.nist.gov", "www.nist.gov", "web.archive.org", "www.whitehouse.gov", "bidenwhitehouse.archives.gov",
    "www.govinfo.gov", "www.cisa.gov", "www.rfc-editor.org", "datatracker.ietf.org", "eprint.iacr.org", "arxiv.org",
    "security.googleblog.com", "digital-strategy.ec.europa.eu", "www.openssh.com", "www.openssh.org", "signal.org", "security.apple.com", "openai.com", "pqcrypto.eu.org",
    "pqcrypto.org", "www.bsi.bund.de", "kpqc.or.kr", "hawk-sign.info", "nist.pqcrypto.org",
    "www.brown.edu", "www.etsi.org", "ntru.org", "cims.nyu.edu", "courant.nyu.edu", "www.linuxfoundation.org", "www.microsoft.com",
    "cordis.europa.eu", "pqshield.com", "blog.cloudflare.com", "globalriskinstitute.org", "newsroom.ibm.com"}


def text_of(url, tries=3):
    for n in range(tries):
        try:
            return read(url)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or n == tries - 1:
                raise
            time.sleep(45 * (n + 1))  # asked to slow down, or briefly unavailable


def read(url):
    if not url.endswith(".docx"):
        return cq.source(url)[0]
    z = zipfile.ZipFile(io.BytesIO(cq.get(url)[0]))
    parts = [z.read(n).decode() for n in ("word/document.xml", "word/comments.xml") if n in z.namelist()]
    return html.unescape(re.sub(r"<[^>]+>", "", " ".join(parts).replace("</w:p>", " ")))


def squash(t):
    """PDF text breaks words at line ends, so compare without spaces or hyphens."""
    return re.sub(r"[\s\-]+", "", cq.norm(t)).lower()


def records():
    for block in re.split(r"(?m)^### ", (HERE / "events.md").read_text())[1:]:
        head = re.match(r"(\w+) · (\d{4}(?:-\d\d){0,2}) · (.+)", block)
        r = dict(re.findall(r"(?m)^- \*\*([^*]+?):\*\* (.*)$", block))
        r["id"], r["date"], r["title"] = head.groups() if head else (block.split("\n")[0], "", "")
        r["words"] = re.findall(r"(?m)^> (.+)$", block)
        r["urls"] = re.findall(r"\]\((https://[^)\s]+)\)", r.get("Source", ""))
        yield r


def main():
    only = {a for a in sys.argv[1:] if not a.startswith("-")}
    bad, cache, recs = [], {}, list(records())
    ids = [r["id"] for r in recs]
    bad += [f"{i}: this ID is used twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    dates = [r["date"] for r in recs]
    bad += [f"{recs[n + 1]['id']}: out of date order" for n in range(len(recs) - 1) if dates[n + 1][:len(dates[n])] < dates[n][:len(dates[n + 1])]]
    for r in recs:
        i = r["id"]
        bad += [f"{i}: no '{f}' line" for f in FIELDS if not r.get(f)]
        if not (r["date"] and r["words"] and r["urls"]):
            bad.append(f"{i}: needs a date, supporting words and a source link")
            continue
        if "--offline" in sys.argv or (only and i not in only):
            continue
        texts = []
        for u in r["urls"]:
            try:
                if u not in cache:
                    time.sleep(1)  # be polite; the web archive limits fast readers
                    cache[u] = squash(text_of(u))
                texts.append(cache[u])
            except Exception as e:
                bad.append(f"{i}: couldn't read {u} ({type(e).__name__}: {e})")
        bad += [f"{i}: words not in the source: {w[:70]!r}" for w in r["words"]
                if len(texts) == len(r["urls"]) and not any(squash(w) in t for t in texts)]  # an unread source might have them
    page = PAGE.read_text()
    known = {r["id"]: r["date"] for r in recs}
    cited = set(re.findall(r"\b([A-Z]\d\d)\b", page))
    bad += [f"{PAGE.name}: cites {i}, which has no record" for i in sorted(cited - set(known))]
    bad += [f"{PAGE.name}: never uses {i}" for i in sorted(set(known) - cited)]
    for d, i in re.findall(r"(?m)^\| (\S+) \|.*\| ([A-Z]\d\d) \|$", page):
        if i in known and d != known[i]:
            bad.append(f"{PAGE.name}: {i} is dated {d}, but the record says {known[i]}")
    print(f"{len(recs)} events, {len(bad)} problems")
    print("\n".join("PROBLEM " + b for b in bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
