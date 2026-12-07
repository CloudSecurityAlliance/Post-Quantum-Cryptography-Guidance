#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check quotes.md: are the words still in the source, and are the records in step with our pages?

Usage: python3 data/evidence/check_quotes.py [--offline]
Standard library only. PDF sources also need pdftotext. Exit code 1 means something needs fixing.
It can't check the page or section number, whether a quote is fair in context, or whether it's true. A reader has to do that.
"""
import hashlib, html, json, pathlib, re, shutil, subprocess, sys, tempfile, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MCP = "https://cloudsecurityalliance.org/mcp"
HOSTS = {"cloudsecurityalliance.org", "nvlpubs.nist.gov", "www.gov.uk"}  # add a host when a record needs it
LIMIT = 30_000_000  # bytes per source
FIELDS = ["Source", "Around it", "Is it right?", "Used in", "Copy read"]
SAME = {"ﬁ": "fi", "ﬂ": "fl", "­": "", "‘": "'", "’": "'", "“": '"', "”": '"',
        "–": "-", "—": "-"}


def norm(text):
    """Ignore only what text extraction changes: line breaks, spacing, ligatures, and quote and dash styles."""
    for a, b in SAME.items():
        text = text.replace(a, b)
    return re.sub(r" ([.,;:?!])", r"\1", " ".join(text.split()))


def whole(words, raw):
    """Is this a whole passage, or was it cut from the middle of a sentence?

    It must start after a sentence break and end with a full stop, or at the end of a line (a bullet).
    Line breaks are kept here, unlike norm(), because they show where a bullet ends."""
    for a, b in SAME.items():
        raw = raw.replace(a, b)
    raw = re.sub(r"[ \t]+([.,;:?!])", r"\1", raw)
    pattern = r"\s+".join(re.escape(w) for w in words.split())
    stop = re.search(r"[.?!][\"')]*$", words)
    for m in re.finditer(pattern, raw):
        if re.search(r"[\w,;(]\s*$|\w-$", raw[:m.start()]):
            continue
        if stop or re.match(r"[ \t]*(\n|$)", raw[m.end():]):
            return True
    return False


def allowed(url):
    u = urllib.parse.urlsplit(url)
    if u.scheme != "https" or u.hostname not in HOSTS:
        raise RuntimeError(f"not an approved source host: {u.hostname}")


class SameRules(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        allowed(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get(url, data=None, headers=None):
    allowed(url)
    req = urllib.request.Request(url, data, {"User-Agent": "Mozilla/5.0 (quote-check)", **(headers or {})})
    with urllib.request.build_opener(SameRules).open(req, timeout=90) as r:
        raw = r.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise RuntimeError("source is too large")
        return raw, r.headers


def csa_text(slug):
    """Read a CSA paper's text from the public CSA MCP server."""
    sid = {}

    def call(method, params, n):
        body = {"jsonrpc": "2.0", "method": method, "params": params}
        if n:
            body["id"] = n
        raw, h = get(MCP, json.dumps(body).encode(),
                     {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", **sid})
        if h.get("Mcp-Session-Id"):
            sid["Mcp-Session-Id"] = h["Mcp-Session-Id"]
        t = raw.decode()
        if not n:
            return None
        return json.loads(t if t.lstrip().startswith("{") else [x[5:] for x in t.splitlines() if x.startswith("data:")][-1])

    call("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "quote-check", "version": "1"}}, 1)
    call("notifications/initialized", {}, 0)
    out = call("tools/call", {"name": "csa_search_get_artifact", "arguments": {"family": "artifact", "slug": slug}}, 2)
    return json.loads(out["result"]["content"][0]["text"])["content_markdown"]


def source(url):
    """Return (text, fingerprint). The fingerprint is None for web pages, which change constantly."""
    m = re.match(r"https://cloudsecurityalliance\.org/artifacts/([^/?#]+)", url)
    if m:
        t = csa_text(m.group(1))
        return t, hashlib.sha256(t.encode()).hexdigest()[:16]
    raw, _ = get(url)
    if raw[:4] == b"%PDF":
        if not shutil.which("pdftotext"):
            raise RuntimeError("pdftotext is needed for this source")
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d, "s.pdf")
            p.write_bytes(raw)
            out = pathlib.Path(d, "s.txt")
            subprocess.run(["pdftotext", "-layout", str(p), str(out)], stderr=subprocess.DEVNULL, check=True, timeout=120)
            with out.open(errors="replace") as f:
                t = f.read(LIMIT)
        return t, hashlib.sha256(raw).hexdigest()[:16]
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw.decode(errors="replace"))
    return html.unescape(re.sub(r"<[^>]+>", " ", t)), None


def records():
    for block in re.split(r"(?m)^### ", (HERE / "quotes.md").read_text())[1:]:
        r = {"id": block.split(".")[0], "words": " ".join(re.findall(r"(?m)^> (.*)$", block))}
        for k, v in re.findall(r"(?m)^- \*\*([^*]+?):?\*\*:? (.*)$", block):
            r[k] = v
        u = re.search(r"\]\((https?://[^)]+)\)", r.get("Source", ""))
        r["url"] = u.group(1) if u else None
        yield r


def main():
    bad, note, seen, cache, recs = [], [], set(), {}, list(records())
    for r in recs:
        i = r["id"]
        if i in seen:
            bad.append(f"{i}: this ID is used twice")
        seen.add(i)
        bad += [f"{i}: no '{f}' line" for f in FIELDS if not r.get(f)]
        if not r["words"] or not r["url"]:
            bad.append(f"{i}: needs quoted words and a source link")
            continue
        if len(r["words"].split()) < 3:
            bad.append(f"{i}: too short to be a whole sentence")
        r["pages"] = [(HERE / p).resolve() for p in re.findall(r"\]\((?!http)([^)#]+)", r.get("Used in", ""))]
        if not r["pages"]:
            bad.append(f"{i}: 'Used in' needs a link to a page")
        for page in r["pages"]:
            if ROOT / "docs" not in page.parents:
                bad.append(f"{i}: 'Used in' must point into docs/")
            elif not page.is_file():
                bad.append(f"{i}: 'Used in' points to a missing file, {page.name}")
            elif r["url"] not in page.read_text():
                bad.append(f"{i}: {page.name} doesn't link to this source any more")
        if "--offline" in sys.argv:
            continue
        try:
            if r["url"] not in cache:
                cache[r["url"]] = source(r["url"])
            text, mark = cache[r["url"]]
        except Exception as e:
            bad.append(f"{i}: couldn't read the source ({type(e).__name__}: {e})")
            continue
        if norm(r["words"]) not in norm(text):
            bad.append(f"{i}: the words aren't in the source")
        elif not whole(norm(r["words"]), text):
            if r.get("Text damaged"):
                note.append(f"{i}: not a whole sentence in the source, as its 'Text damaged' line explains")
            else:
                bad.append(f"{i}: the words are cut from a longer sentence; record the whole sentence")
        elif mark and mark not in r.get("Copy read", ""):
            note.append(f"{i}: the words are still there, but the source copy has changed (now {mark})")
    if not recs:
        bad.append("quotes.md has no records")
    for page in sorted((ROOT / "docs").rglob("*.md")):
        if ROOT / "docs" not in page.resolve().parents:  # a link that leads out of docs/
            continue
        for n, line in enumerate(page.read_text().splitlines(), 1):
            for q in re.findall(r'["“]([^"“”|]{12,400})["”]', line):
                hits = [r for r in recs if norm(q).rstrip(".").lower() in norm(r["words"]).lower()]
                for r in hits:
                    if r["url"] and r["url"] in page.read_text() and page not in r.get("pages", []):
                        bad.append(f"{r['id']}: {page.name}:{n} quotes this, but isn't under 'Used in'")
                if len(q.split()) >= 4 and not hits:
                    note.append(f"{page.relative_to(ROOT)}:{n}: quoted text with no record: {q[:70]!r}")
    print(f"{len(recs)} records, {len(bad)} problems, {len(note)} notes")
    print("\n".join(["PROBLEM " + x for x in bad] + ["note    " + x for x in note]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
