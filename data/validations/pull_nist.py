#!/usr/bin/env python3
"""Pull NIST CAVP and CMVP validation data for post-quantum algorithms.

Three steps, so that the committed data can be checked without the network:

  fetch   download NIST's public pages into a cache directory (network)
  parse   read the cache and write cavp-pqc.json, cmvp-pqc.json and in-process.json
  views   read those JSON files and write the Markdown views (offline);
          with --check, fail if the committed views are out of date

Standard library only. One request at a time, with a pause between requests.
The parser never extracts vendor contacts, addresses, e-mail addresses or phone
numbers, which NIST's pages carry; see README.md.
"""
import argparse
import datetime
import email.utils
import hashlib
import html
import io
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CSRC = "https://csrc.nist.gov"
CAVP = CSRC + "/projects/cryptographic-algorithm-validation-program"
CMVP = CSRC + "/projects/cryptographic-module-validation-program"
USER_AGENT = ("Post-Quantum-Cryptography-Guidance data pull "
              "(+https://github.com/CloudSecurityAlliance/Post-Quantum-Cryptography-Guidance)")
# Algorithm names NIST uses for post-quantum algorithms, today and plausibly later.
PQC_NAME = re.compile(r"^(ML-KEM|ML-DSA|SLH-DSA|LMS|XMSS|HSS|FN-DSA|HQC)\b")
# Words that mark a module name in NIST's in-process lists as possibly post-quantum.
PQC_WORDS = re.compile(r"PQC|post[- ]?quantum|quantum[- ]?(safe|resistant)|ML-KEM|ML-DSA|SLH-DSA|\bLMS\b|XMSS|Kyber|Dilithium", re.I)
PQC_ANYWHERE = re.compile(r"\b(ML-KEM|ML-DSA|SLH-DSA|LMS|XMSS|HSS|FN-DSA)\b")
FIRST_140_3_YEAR = 2020
SCHEMA = "1.0.0"
RECENT_DAYS = 90
MAX_AGE_DAYS = 2  # reuse a CMVP certificate page only to resume an interrupted pull: updates do not change the listing
# Anything that looks like contact details must never reach the committed files.
CONTACT_LIKE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+|email-protection|\+\d[\d ()-]{7,}\d|\(?\b\d{3}\)?[-. ]?\d{3}[-. ]\d{4}\b")


# ---------------------------------------------------------------- helpers

def text(fragment):
    """Visible text of an HTML fragment, whitespace collapsed."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def us_date(s):
    """NIST's M/D/YYYY to ISO YYYY-MM-DD."""
    m, d, y = (int(x) for x in s.strip().split("/"))
    return datetime.date(y, m, d).isoformat()


def cache_path(cache, url):
    return os.path.join(cache, hashlib.sha256(url.encode()).hexdigest()[:24] + ".html")


def retry_after(headers):
    """Seconds NIST asks us to wait (Retry-After, in seconds or as an HTTP date), capped at 15 minutes."""
    ra = ((headers or {}).get("Retry-After") or "").strip()
    if ra.isdigit():
        return min(int(ra), 900)
    try:
        when = email.utils.parsedate_to_datetime(ra)
        return min(max(0, int((when - datetime.datetime.now(datetime.timezone.utc)).total_seconds())), 900)
    except (TypeError, ValueError, IndexError):
        return 0


def get(cache, url, refresh, pause):
    """Return the page body, from the cache unless refresh is set."""
    path = cache_path(cache, url)
    if not refresh and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return f.read()
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    waits = (30, 60, 120, 240, 480)  # NIST answers 503 or times out when busy; back off and try again
    for attempt in range(len(waits) + 1):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                body = r.read().decode("utf-8", "replace")
            break
        except urllib.error.HTTPError as e:
            # Retry only throttling and server errors; a 404 or 403 will not improve by waiting.
            if e.code != 429 and e.code < 500 or attempt == len(waits):
                raise
            wait = waits[attempt]
            wait = max(wait, retry_after(e.headers))
            print(f"retry in {wait}s after {e}: {url}", file=sys.stderr)
            time.sleep(wait)
        except OSError as e:  # timeouts and connection errors
            if attempt == len(waits) or isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError):
                raise
            print(f"retry in {waits[attempt]}s after {e}: {url}", file=sys.stderr)
            time.sleep(waits[attempt])
    tmp = path + ".part"  # write then rename, so an interrupted write never leaves a truncated page in the cache
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(body)
    os.replace(tmp, path)
    time.sleep(pause)
    return body


def cached(cache, url):
    path = cache_path(cache, url)
    if not os.path.exists(path):
        raise SystemExit(f"not in cache, run fetch first: {url}")
    with open(path, encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- CAVP

def cavp_algorithms(page):
    """Map NIST's algorithm option ids to names, for post-quantum names only."""
    i = page.find('id="search-algorithm"')
    j = page.find("</select>", i)
    opts = re.findall(r'<option value="(\d+)">([^<]+)', page[i:j])
    return {int(v): html.unescape(n).strip() for v, n in opts if PQC_NAME.match(html.unescape(n).strip())}


def cavp_list_url(alg, page):
    q = {"searchMode": "validation", "algorithm": alg, "ipp": 100, "page": page}
    return CAVP + "/validation-search?" + urllib.parse.urlencode(q)


def cavp_rows(page):
    """Rows of a CAVP validation-search page: vendor, implementation, cert, date, product id."""
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if len(tds) < 4:
            continue
        prod = re.search(r"details\?product=(\d+)", tr)
        val = re.search(r"details\?validation=(\d+)", tr)
        out.append({"vendor": text(tds[0]), "implementation": text(tds[1]), "cert": text(tds[2]),
                    "date": text(tds[3]), "product": int(prod.group(1)) if prod else None,
                    "validation": int(val.group(1)) if val else None})
    return out


def cavp_validation_url(vid):
    # One validation per page. Product pages repeat every validation of the product and can be too large to serve.
    return f"{CAVP}/details?validation={vid}"


def cavp_product(page):
    """Implementation fields and, per validation, its date and PQC algorithm/environment pairs."""
    def field(label):
        m = re.search(r'<div class="col-md-2">' + label + r'</div>\s*<div class="col-md-10"[^>]*>(.*?)</div>', page, re.S)
        return text(m.group(1)) if m else None
    info = {"type": field("Type"), "version": field("Version"), "description": field("Description")}
    vals = {}
    parts = re.split(r'(<a href="details\?validation=\d+">A\d+</a>)', page)
    for k in range(1, len(parts), 2):
        cert = text(parts[k])
        vid = int(re.search(r"validation=(\d+)", parts[k]).group(1))
        body = parts[k + 1]
        first = re.search(r"First Validated:\s*([0-9/]+)", body)
        pairs = []
        for tr in re.findall(r"<tr>(.*?)</tr>", body, re.S):
            tds = re.findall(r"<td>(.*?)</td>", tr, re.S)
            if len(tds) < 2:
                continue
            oe = text(tds[0].split('<a class="btn"')[0])
            b = re.search(r"<b>(.*?)</b>", tds[1], re.S)
            alg = text(b.group(1)) if b else ""
            if PQC_NAME.match(alg):
                pairs.append((alg, oe))
        vals[cert] = {"validation_id": vid, "first_validated": us_date(first.group(1)) if first else None,
                      "pairs": pairs}
    return info, vals


# ---------------------------------------------------------------- CMVP

def cmvp_list_url(year, status):
    q = {"SearchMode": "Advanced", "Standard": "140-3", "ValidationYear": year}
    if status:
        q["CertificateStatus"] = status
    return CMVP + "/validated-modules/search?" + urllib.parse.urlencode(q)


def cmvp_rows(page):
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if len(tds) < 6:
            continue
        out.append({"cert": int(text(tds[0])), "vendor": text(tds[1]), "module": text(tds[2]),
                    "module_type": text(tds[3]), "date": text(tds[4]), "status": text(tds[5])})
    return out


def cmvp_cert_url(cert):
    return f"{CMVP}/certificate/{cert}"


def cmvp_cert(page):
    """PQC algorithms (with their CAVP certificates) and selected fields of a certificate page."""
    algs = {}
    for name, rest in re.findall(r'<div class="col-md-3">([^<]+)</div>\s*<div class="col-md-4">(.*?)</div>', page, re.S):
        name = html.unescape(name).strip()
        if PQC_NAME.match(name):
            algs.setdefault(name, set()).update(re.findall(r">(A\d+)</a>", rest))

    def field(label):
        m = re.search(r"<span>" + label + r"</span>\s*</div>\s*<div[^>]*>(.*?)</div>", page, re.S)
        return text(m.group(1)) if m else None
    history = []
    t = re.search(r'id="validation-history-table">(.*?)</table>', page, re.S)
    if not t or "<span>Overall Level</span>" not in page:
        raise ValueError("not a recognisable CMVP certificate page")
    for tr in re.findall(r"<tr>(.*?)</tr>", t.group(1), re.S):
        tds = [text(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) >= 2 and re.match(r"\d+/\d+/\d{4}$", tds[0]):
            history.append({"date": us_date(tds[0]), "type": tds[1]})
    return {"algorithms": {k: sorted(v) for k, v in sorted(algs.items())},
            "embodiment": field("Embodiment"), "overall_level": field("Overall Level"),
            "sunset_date": field("Sunset Date"), "history": sorted(history, key=lambda h: h["date"])}


# ---------------------------------------------------------------- in-process lists

IN_PROCESS = {
    "modules_in_process": CMVP + "/modules-in-process/modules-in-process-list",
    "implementations_under_test": CMVP + "/modules-in-process/iut-list",
}


def in_process_rows(page):
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if len(tds) < 4:
            continue
        # The vendor cell is the vendor's name, optionally followed by a "View Contacts" control whose details
        # NIST loads later into an empty <div class="collapse">. Accept only that shape, so that contact details
        # can never be picked up if NIST starts putting them in the page.
        m = re.fullmatch(r'\s*([^<]*?)\s*(?:<a class="btn"[^>]*onclick="ShowContacts\(-?\d+\)"[^>]*>(?:(?!</a>).)*</a>'
                         r'[^<]*<div id="d-?\d+" class="collapse">\s*</div>)?\s*', tds[1], re.S)
        if not m:
            raise SystemExit("in-process list: unexpected vendor cell layout; check pull_nist.py against NIST's page "
                             "before going on (it may now contain contact details)")
        vendor = text(m.group(1))
        out.append({"module": text(tds[0]), "vendor": vendor, "standard": text(tds[2]), "status": text(tds[3])})
    updated = re.search(r"Last Updated:\s*([0-9/]+)", page)
    return out, us_date(updated.group(1)) if updated else None


# ---------------------------------------------------------------- steps

def fetch(args):
    os.makedirs(args.cache, exist_ok=True)
    say = lambda *a: print(*a, file=sys.stderr)
    # A pull is complete only when fetch-manifest.json is written at the end; remove the last one first, so an
    # interrupted run cannot be parsed as if it were complete.
    done_path = os.path.join(args.cache, "fetch-manifest.json")
    if os.path.exists(done_path):
        os.remove(done_path)
    done = {"cavp_pages": {}, "cmvp_pages": []}
    # CAVP: algorithm ids from the search form, then every validation of each algorithm.
    form = get(args.cache, CAVP + "/validation-search", True, args.pause)
    algs = cavp_algorithms(form)
    if not algs:
        raise SystemExit("CAVP: no post-quantum algorithms found in the search form; NIST's layout may have changed")
    say("CAVP algorithms:", ", ".join(f"{v} ({k})" for k, v in algs.items()))
    validations = set()
    for alg in algs:
        seen = set()
        done["cavp_pages"][str(alg)] = pages = []
        for p in range(1, 200):
            url = cavp_list_url(alg, p)
            rows = cavp_rows(get(args.cache, url, True, args.pause))
            new = [r for r in rows if (r["cert"], r["implementation"]) not in seen]
            if not new:
                break
            pages.append(url)
            for r in new:
                seen.add((r["cert"], r["implementation"]))
                if not r["validation"]:
                    raise SystemExit(f"CAVP: a row without a validation link on {url}; NIST's layout may have changed")
                validations.add(r["validation"])
        else:
            raise SystemExit(f"CAVP: {algs[alg]} did not end within 199 pages")
        say(f"  {algs[alg]}: {len(seen)} validations")
    for n, vid in enumerate(sorted(validations), 1):
        get(args.cache, cavp_validation_url(vid), args.refresh_details, args.pause)
        if n % 50 == 0:
            say(f"  CAVP validation pages: {n}/{len(validations)}")
    # CMVP: every FIPS 140-3 certificate, in every status, then each certificate page.
    certs = {}
    this_year = datetime.date.today().year
    for year in range(FIRST_140_3_YEAR, this_year + 1):
        for status in ("", "Historical", "Revoked"):
            url = cmvp_list_url(year, status)
            for r in cmvp_rows(get(args.cache, url, True, args.pause)):
                certs[r["cert"]] = r
            done["cmvp_pages"].append(url)
    say(f"CMVP FIPS 140-3 certificates: {len(certs)}")
    # A certificate page is refetched when its listing date or status changes, and in any case once it is older
    # than MAX_AGE_DAYS: an update to a certificate (new algorithms, say) does not change its listing.
    manifest_path = os.path.join(args.cache, "cmvp-manifest.json")
    manifest = json.load(open(manifest_path)) if os.path.exists(manifest_path) else {}
    for n, (c, r) in enumerate(sorted(certs.items()), 1):
        key = f"{r['date']}|{r['status']}"
        path = cache_path(args.cache, cmvp_cert_url(c))
        old = not os.path.exists(path) or time.time() - os.path.getmtime(path) > MAX_AGE_DAYS * 86400
        refresh = args.refresh_details or old or manifest.get(str(c)) != key
        get(args.cache, cmvp_cert_url(c), refresh, args.pause)
        manifest[str(c)] = key
        with open(manifest_path + ".tmp", "w") as fh:  # after every page, so a resumed pull repeats none
            json.dump(manifest, fh)
        os.replace(manifest_path + ".tmp", manifest_path)
        if n % 100 == 0:
            say(f"  CMVP certificate pages: {n}/{len(certs)}")
    for url in IN_PROCESS.values():
        get(args.cache, url, True, args.pause)
    done["pulled_on"] = datetime.date.today().isoformat()
    json.dump(done, open(done_path, "w"), indent=1)


def check_no_contacts(name, body):
    if CONTACT_LIKE.search(body):
        m = CONTACT_LIKE.search(body)
        line = body.count("\n", 0, m.start()) + 1
        # The match itself is not printed, so that a contact detail does not end up in logs.
        raise SystemExit(f"{name}: line {line} contains something that looks like an e-mail address or phone "
                         "number; nothing was written")


def parse(args):
    done_path = os.path.join(args.cache, "fetch-manifest.json")
    if not os.path.exists(done_path):
        raise SystemExit("no complete fetch in the cache (fetch-manifest.json missing); run fetch to the end first")
    done = json.load(open(done_path))
    pulled_on = done["pulled_on"]
    algs = cavp_algorithms(cached(args.cache, CAVP + "/validation-search"))
    if sorted(map(str, algs)) != sorted(done["cavp_pages"]):
        raise SystemExit("CAVP: algorithms in the cached form differ from those fetched; rerun fetch")
    # Only the pages this fetch used: older cached pages past the end of a listing are ignored.
    rows = {}
    for alg in algs:
        for url in done["cavp_pages"][str(alg)]:
            for r in cavp_rows(cached(args.cache, url)):
                rows.setdefault((r["cert"], r["implementation"]), r)
    cavp, problems = [], []
    for (cert, impl), r in sorted(rows.items(), key=lambda kv: (kv[1]["vendor"].lower(), kv[0])):
        info, vals = cavp_product(cached(args.cache, cavp_validation_url(r["validation"])))
        v = vals.get(cert)
        # Every row came from a post-quantum algorithm search, so its page must show the certificate and at
        # least one post-quantum algorithm with an environment.
        if not v or not v["pairs"] or not v["first_validated"] or not all(a and oe for a, oe in v["pairs"]):
            problems.append(f"{cert} ({cavp_validation_url(r['validation'])})")
            continue
        cavp.append({
            "cert": cert, "vendor": r["vendor"], "implementation": impl,
            "type": (info["type"] or "").lower() or None, "version": info["version"],
            "listed_date": us_date(r["date"]), "first_validated": v["first_validated"],
            "algorithms": sorted({a for a, _ in v["pairs"]}),
            "operating_environments": sorted({oe for _, oe in v["pairs"]}),
            "url": cavp_validation_url(v["validation_id"]),
        })
    if problems:
        raise SystemExit(f"CAVP: {len(problems)} validation pages did not parse (NIST's layout may have changed): "
                         + ", ".join(problems[:10]))
    cmvp, listed = [], {}
    for url in done["cmvp_pages"]:
        for r in cmvp_rows(cached(args.cache, url)):
            listed[r["cert"]] = r
    for c, r in sorted(listed.items()):
        try:
            page = cached(args.cache, cmvp_cert_url(c))
            d = cmvp_cert(page)
        except ValueError as e:
            raise SystemExit(f"CMVP certificate {c}: {e}; NIST's layout may have changed")
        if not d["algorithms"]:
            # Some certificates list no algorithms at all. One that names a post-quantum algorithm somewhere but
            # yields none means the algorithm list's layout has changed.
            if PQC_ANYWHERE.search(text(page)):
                raise SystemExit(f"CMVP certificate {c}: names a post-quantum algorithm, but none was parsed; "
                                 "NIST's layout may have changed")
            continue
        cmvp.append({
            "cert": c, "vendor": r["vendor"], "module": r["module"], "module_type": r["module_type"],
            "embodiment": d["embodiment"], "overall_level": d["overall_level"], "status": r["status"],
            "listed_date": us_date(r["date"]),
            "validation_history": d["history"],
            "sunset_date": us_date(d["sunset_date"]) if d["sunset_date"] and re.match(r"\d+/\d+/\d{4}$", d["sunset_date"]) else d["sunset_date"],
            "algorithms": d["algorithms"], "url": cmvp_cert_url(c),
        })
    inproc = {}
    for key, url in IN_PROCESS.items():
        rows_, updated = in_process_rows(cached(args.cache, url))
        if not rows_ or not updated:
            raise SystemExit(f"{key}: no entries or no 'Last Updated' date parsed; NIST's layout may have changed")
        inproc[key] = {"url": url, "last_updated": updated, "entries": len(rows_),
                       "pqc_named": sorted((x for x in rows_ if PQC_WORDS.search(x["module"])),
                                           key=lambda x: (x["vendor"].lower(), x["module"]))}
    # A sharp fall usually means NIST changed its page layout, not that validations disappeared.
    def old_count(name, get_count):
        path = os.path.join(args.out, name)
        return get_count(json.load(open(path, encoding="utf-8"))) if os.path.exists(path) else 0
    counts = (
        ("cavp-pqc.json validations", old_count("cavp-pqc.json", lambda d: len(d.get("validations", []))), len(cavp)),
        ("cmvp-pqc.json modules", old_count("cmvp-pqc.json", lambda d: len(d.get("modules", []))), len(cmvp)),
        ("cmvp-pqc.json certificates scanned", old_count("cmvp-pqc.json", lambda d: d.get("certificates_scanned", 0)), len(listed)),
    ) + tuple(
        (f"in-process.json {k} entries", old_count("in-process.json", lambda d, k=k: d["lists"][k]["entries"]), inproc[k]["entries"])
        for k in IN_PROCESS)
    for label, old, new in counts:
        if old and new < 0.9 * old and not args.allow_drop:
            raise SystemExit(f"{label}: {new}, down from {old}; check the parser against NIST's pages, "
                             "or rerun with --allow-drop if the fall is real")
    meta = {"schema": SCHEMA, "pulled_on": pulled_on, "generator": "data/validations/pull_nist.py"}
    outputs = {
        "cavp-pqc.json": dict(meta, source=CAVP + "/validation-search",
                              algorithms_queried=[{"id": k, "name": v} for k, v in sorted(algs.items())],
                              validations=cavp),
        "cmvp-pqc.json": dict(meta, source=CMVP + "/validated-modules/search", standard="FIPS 140-3",
                              certificates_scanned=len(listed), modules=cmvp),
        "in-process.json": dict(meta, lists=inproc),
    }
    bodies = {n: json.dumps(o, indent=1, ensure_ascii=False) + "\n" for n, o in outputs.items()}
    for n, b in bodies.items():  # check everything before writing anything
        check_no_contacts(n, b)
    for n, b in bodies.items():
        with open(os.path.join(args.out, n), "w", encoding="utf-8", newline="\n") as f:
            f.write(b)


# ---------------------------------------------------------------- views

def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def link(label, url):
    return f"[{cell(label)}](<{url}>)"


def family(alg):
    return alg.split()[0]


def families(algs):
    return ", ".join(sorted({family(a) for a in algs}))


def envs_short(envs, n=3):
    if not envs:
        return "not stated"
    s = "; ".join(envs[:n])
    return cell(s + (f"; and {len(envs) - n} more" if len(envs) > n else ""))


def view_cavp(d):
    v = d["validations"]
    out = io.StringIO()
    w = out.write
    w("# NIST CAVP: post-quantum algorithm validations\n\n")
    w(f"Generated by `pull_nist.py` from NIST's [CAVP validation search](<{d['source']}>), pulled {d['pulled_on']}. "
      "Do not edit by hand; see [README.md](README.md). **A validation is not availability**: it shows that one "
      "implementation passed NIST's algorithm tests, sometimes on an emulator or prototype, not that a product ships it "
      "or turns it on.\n\n")
    w("Algorithms queried: " + ", ".join(a["name"] for a in d["algorithms_queried"]) + ".\n\n")
    vendors = {x["vendor"] for x in v}
    w(f"**{len(v)} validations from {len(vendors)} vendor names.** NIST lists some validations under a testing lab "
      "or a reseller rather than the product's maker, and spells some vendors more than one way.\n\n")
    years = {}
    for x in v:
        y = (x["first_validated"] or x["listed_date"])[:4]
        for f in {family(a) for a in x["algorithms"]} or {"(none parsed)"}:
            years.setdefault(y, {}).setdefault(f, 0)
            years[y][f] += 1
    fams = sorted({f for y in years.values() for f in y})
    w("## Validations by year and algorithm family\n\n| Year | " + " | ".join(fams) + " |\n|---|" + "---|" * len(fams) + "\n")
    for y in sorted(years):
        w(f"| {y} | " + " | ".join(str(years[y].get(f, 0)) for f in fams) + " |\n")
    w("\n## By type\n\n| Type | Validations |\n|---|---|\n")
    types = {}
    for x in v:
        types[x["type"] or "not stated"] = types.get(x["type"] or "not stated", 0) + 1
    for t in sorted(types):
        w(f"| {t} | {types[t]} |\n")
    w("\n## All validations\n\nSorted by vendor. \"Tested on\" lists the operating environments NIST records for the "
      "post-quantum algorithms, first three only; the JSON has them all.\n\n"
      "| Vendor | Implementation | Type | Certificate | First validated | Algorithms | Tested on |\n|---|---|---|---|---|---|---|\n")
    for x in v:
        w(f"| {cell(x['vendor'])} | {cell(x['implementation'])} | {x['type'] or ''} | {link(x['cert'], x['url'])} | "
          f"{x['first_validated'] or x['listed_date']} | {families(x['algorithms'])} | {envs_short(x['operating_environments'])} |\n")
    return out.getvalue()


def view_cmvp(d):
    m = d["modules"]
    out = io.StringIO()
    w = out.write
    w("# NIST CMVP: FIPS 140-3 modules that list post-quantum algorithms\n\n")
    w(f"Generated by `pull_nist.py` from NIST's [validated modules search](<{d['source']}>), pulled {d['pulled_on']}. "
      "Do not edit by hand; see [README.md](README.md).\n\n")
    w(f"NIST's module search cannot filter by post-quantum algorithm, so the script reads every FIPS 140-3 certificate "
      f"page ({d['certificates_scanned']} of them) and keeps those whose algorithm list names one. **{len(m)} modules** do. "
      "A module certificate covers the module as tested in the environments its security policy names; it does not show "
      "that a product release includes that module, or that post-quantum algorithms are used by default.\n\n")
    w("| Vendor | Module | Type | Level | Status | Certificate | Validated | Algorithms |\n|---|---|---|---|---|---|---|---|\n")
    for x in sorted(m, key=lambda x: (x["vendor"].lower(), x["cert"])):
        first = x["validation_history"][0]["date"] if x["validation_history"] else x["listed_date"]
        w(f"| {cell(x['vendor'])} | {cell(x['module'])} | {cell(x['module_type'])} | {cell(x['overall_level'] or '')} | "
          f"{cell(x['status'])} | {link(x['cert'], x['url'])} | {first} | {families(x['algorithms'])} |\n")
    return out.getvalue()


def view_recent(cavp, cmvp, inproc):
    pulled = datetime.date.fromisoformat(cavp["pulled_on"])
    since = (pulled - datetime.timedelta(days=RECENT_DAYS - 1)).isoformat()  # RECENT_DAYS calendar days, inclusive
    out = io.StringIO()
    w = out.write
    w("# Recent NIST post-quantum validations\n\n")
    w(f"Generated by `pull_nist.py`, pulled {cavp['pulled_on']}: entries dated {since} to {cavp['pulled_on']} "
      f"({RECENT_DAYS} days, inclusive). Newest first. To see what changed between two pulls, compare the JSON files in git; "
      "see [README.md](README.md#checking-for-recent-movements).\n\n")
    w("## Algorithm validations (CAVP)\n\n| Date | Vendor | Implementation | Type | Certificate | Algorithms |\n|---|---|---|---|---|---|\n")
    for x in sorted(cavp["validations"], key=lambda x: (x["first_validated"] or x["listed_date"], x["cert"]), reverse=True):
        dt = x["first_validated"] or x["listed_date"]
        if since <= dt <= cavp["pulled_on"]:
            w(f"| {dt} | {cell(x['vendor'])} | {cell(x['implementation'])} | {x['type'] or ''} | {link(x['cert'], x['url'])} | {families(x['algorithms'])} |\n")
    w("\n## Module validations (CMVP, FIPS 140-3)\n\nBy the latest date on the certificate, which may be an update to an older certificate.\n\n"
      "| Date | Vendor | Module | Certificate | Algorithms |\n|---|---|---|---|---|\n")
    def latest(x):
        return max(h["date"] for h in x["validation_history"]) if x["validation_history"] else x["listed_date"]
    for x in sorted(cmvp["modules"], key=lambda x: (latest(x), x["cert"]), reverse=True):
        if since <= latest(x) <= cavp["pulled_on"]:
            w(f"| {latest(x)} | {cell(x['vendor'])} | {cell(x['module'])} | {link(x['cert'], x['url'])} | {families(x['algorithms'])} |\n")
    w("\n## In NIST's queue, named as post-quantum\n\nNIST's [Modules In Process](<{0}>) and [Implementations Under Test](<{1}>) "
      "lists have no algorithm field. They are a snapshot of the queue on the pull date, not limited to the last "
      f"{RECENT_DAYS} days. These entries are only those whose module name suggests post-quantum work; other "
      "queued modules may include it too.\n\n".format(inproc["lists"]["modules_in_process"]["url"], inproc["lists"]["implementations_under_test"]["url"]))
    for key, label in (("modules_in_process", "Modules In Process"), ("implementations_under_test", "Implementations Under Test")):
        L = inproc["lists"][key]
        w(f"**{label}** (NIST last updated {L['last_updated']}; {L['entries']} entries, {len(L['pqc_named'])} named as post-quantum)\n\n")
        if L["pqc_named"]:
            w("| Vendor | Module | Standard | Status or date |\n|---|---|---|---|\n")
            for x in L["pqc_named"]:
                w(f"| {cell(x['vendor'])} | {cell(x['module'])} | {cell(x['standard'])} | {cell(x['status'])} |\n")
            w("\n")
    return out.getvalue()


def view_coverage(cavp, cmvp, inproc, watch, readiness_vendors):
    out = io.StringIO()
    w = out.write
    w("# Which surveyed vendors have NIST post-quantum validations\n\n")
    w(f"Generated by `pull_nist.py` from [watchlist.json](watchlist.json) and the NIST data pulled {cavp['pulled_on']}. "
      "Do not edit by hand; see [README.md](README.md).\n\n"
      "**\"None found\" is unknown, not unsupported.** Many vendors ship post-quantum code without NIST validation, "
      "validate later, or have it validated under another company's name (a laboratory, reseller or customer). "
      "A validation, in turn, is not availability: it does not show that a product ships the algorithm or uses it. "
      "\"Readiness records\" says whether the vendor has records in [the readiness data](../readiness/README.md).\n\n")

    def matches(entry, vendor, impl):
        if not re.search(entry["nist"], vendor):
            return False
        return not entry.get("implementation") or re.search(entry["implementation"], impl, re.I)

    watched, watched_cmvp = set(), set()
    for g in watch["groups"]:
        w(f"## {g['group']}\n\n| Vendor | Readiness records | Algorithm validations (CAVP) | First | Latest | Algorithms | "
          "FIPS 140-3 modules with PQC | In NIST's queue, named as PQC |\n|---|---|---|---|---|---|---|---|\n")
        for e in g["vendors"]:
            cv = [x for x in cavp["validations"] if matches(e, x["vendor"], x["implementation"])]
            watched.update(x["cert"] for x in cv)
            cm = [x for x in cmvp["modules"] if matches(e, x["vendor"], x["module"])]
            watched_cmvp.update(x["cert"] for x in cm)
            q = [x for L in inproc["lists"].values() for x in L["pqc_named"] if matches(e, x["vendor"], x["module"])]
            dates = sorted(x["first_validated"] or x["listed_date"] for x in cv)
            rr = "yes" if e.get("readiness") in readiness_vendors else ""
            if cv:
                w(f"| {cell(e['vendor'])} | {rr} | {len(cv)} | {dates[0]} | {dates[-1]} | "
                  f"{families([a for x in cv for a in x['algorithms']])} | {len(cm) or ''} | {len(q) or ''} |\n")
            else:
                w(f"| {cell(e['vendor'])} | {rr} | none found | | | | {len(cm) or ''} | {len(q) or ''} |\n")
        w("\n")
    others = {}
    for x in cavp["validations"]:
        if x["cert"] not in watched:
            others.setdefault(x["vendor"], ([], []))[0].append(x)
    for x in cmvp["modules"]:
        if x["cert"] not in watched_cmvp:
            others.setdefault(x["vendor"], ([], []))[1].append(x)
    w("## Other vendors with post-quantum validations\n\n"
      f"Vendors in the NIST data that no watch-list entry above matches: **{len(others)} vendor names, "
      f"{sum(len(v[0]) for v in others.values())} algorithm validations and {sum(len(v[1]) for v in others.values())} "
      "FIPS 140-3 modules.** This is where new entrants show up; add one to [watchlist.json](watchlist.json) when a "
      "survey group covers it. Dates and algorithms are from the algorithm validations. Names are matched exactly as NIST "
      "spells them, so \"none found\" can mean the validation is listed under another spelling of the same company's name.\n\n"
      "| Vendor | Algorithm validations (CAVP) | First | Latest | Algorithms | FIPS 140-3 modules with PQC |\n"
      "|---|---|---|---|---|---|\n")
    for vendor, (xs, ms) in sorted(others.items(), key=lambda kv: (-len(kv[1][0]), -len(kv[1][1]), kv[0].lower())):
        dates = sorted(x["first_validated"] or x["listed_date"] for x in xs)
        if xs:
            w(f"| {cell(vendor)} | {len(xs)} | {dates[0]} | {dates[-1]} | "
              f"{families([a for x in xs for a in x['algorithms']])} | {len(ms) or ''} |\n")
        else:
            w(f"| {cell(vendor)} | none found | | | | {len(ms)} |\n")
    w("\n## Processors named in the test environments\n\n"
      "Each CAVP validation lists the environments the implementation was tested in, usually naming a processor. "
      "A count here means at least one environment description names that processor family. It does not show that "
      "the processor ran the post-quantum code (an environment can name both a processor and an FPGA, for example), "
      "nor that the processor accelerates post-quantum algorithms; most entries are software. Families are matched "
      "by name, ignoring case, so an environment can count under more than one, and unnamed processors are not "
      "counted. Vendor names are counted as NIST spells them, so one company can count more than once.\n\n"
      "| Processor family | Validations | Vendor names | First |\n|---|---|---|---|\n")
    for p in watch["processors"]:
        hits = [x for x in cavp["validations"] if any(re.search(p["pattern"], oe, re.I) for oe in x["operating_environments"])]
        if hits:
            first = min(x["first_validated"] or x["listed_date"] for x in hits)
            w(f"| {cell(p['family'])} | {len(hits)} | {len({x['vendor'] for x in hits})} | {first} |\n")
        else:
            w(f"| {cell(p['family'])} | none found | | |\n")
    return out.getvalue()


def views(args):
    load = lambda n: json.load(open(os.path.join(args.out, n), encoding="utf-8"))
    cavp, cmvp, inproc = load("cavp-pqc.json"), load("cmvp-pqc.json"), load("in-process.json")
    watch = load("watchlist.json")
    rpath = os.path.join(args.out, "..", "readiness", "readiness.json")
    readiness_vendors = ({r["vendor"] for r in json.load(open(rpath, encoding="utf-8"))["records"]}
                         if os.path.exists(rpath) else set())
    files = {"cavp-pqc.md": view_cavp(cavp), "cmvp-pqc.md": view_cmvp(cmvp),
             "recent.md": view_recent(cavp, cmvp, inproc),
             "coverage.md": view_coverage(cavp, cmvp, inproc, watch, readiness_vendors)}
    for name in ("cavp-pqc.json", "cmvp-pqc.json", "in-process.json"):
        check_no_contacts(name, open(os.path.join(args.out, name), encoding="utf-8").read())
    for name, body in files.items():  # check everything before writing anything
        check_no_contacts(name, body)
    stale = []
    for name, body in files.items():
        path = os.path.join(args.out, name)
        if args.check:
            cur = open(path, encoding="utf-8").read() if os.path.exists(path) else None
            if cur != body:
                stale.append(name)
        else:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(body)
    if stale:
        raise SystemExit("out of date, run: pull_nist.py views  (" + ", ".join(stale) + ")")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="step", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--cache", required=True)
    f.add_argument("--pause", type=float, default=2.0, help="seconds between requests (default 2)")
    f.add_argument("--refresh-details", action="store_true", help="refetch every detail page, not only changed ones")
    p = sub.add_parser("parse")
    p.add_argument("--cache", required=True)
    p.add_argument("--out", default=HERE)
    p.add_argument("--allow-drop", action="store_true", help="accept a fall of more than 10%% in entries")
    v = sub.add_parser("views")
    v.add_argument("--out", default=HERE)
    v.add_argument("--check", action="store_true")
    args = ap.parse_args()
    {"fetch": fetch, "parse": parse, "views": views}[args.step](args)


if __name__ == "__main__":
    main()
