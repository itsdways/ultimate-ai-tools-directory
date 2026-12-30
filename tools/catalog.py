#!/usr/bin/env python3
"""Validate, reconcile and build an offline-first, source-backed tool directory."""
from __future__ import annotations

import argparse
from datetime import date
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog.json"
TEXT_FIELDS = (
    "name", "url", "kind", "category", "use_case", "setup", "access_cost",
    "license", "model_effort", "limitations", "verified_date",
)
LIST_FIELDS = ("tags", "source_urls")
CHOICES = {
    "kind": {"repo", "site", "docs"},
    "execution": {"local", "hosted", "both", "unknown"},
    "verification_level": {"primary-verified", "source-listed", "needs-review"},
    "detail_level": {"detailed", "link-index"},
}
OPTIONAL = {"execution": "unknown", "verification_level": "needs-review", "detail_level": "detailed"}
CAPABILITY_LABELS = {
    "free_local": "Free local use",
    "free_hosted": "Free hosted use",
    "offline": "Offline use",
    "mac_compatible": "Mac compatibility",
    "browser_based": "Browser-based",
    "codex_compatible": "Codex workflow",
}
CAPABILITY_STATUSES = {"yes", "no", "unknown"}
# Community references are discovery evidence, not authoritative capability documentation.
SECONDARY_DISCOVERY_DOMAINS = {"reddit.com", "redd.it", "news.ycombinator.com", "dev.to", "x.com", "twitter.com"}
DISCUSSION_HOSTS = {"blenderartists.org","discuss.pixls.us","discussions.unity.com","community.openai.com","discuss.huggingface.co","forum.obsidian.md"}

def is_secondary_evidence(url: str) -> bool:
    p=urlsplit(url)
    host=(p.hostname or "").removeprefix("www.")
    path=p.path.casefold()
    if any(host==dom or host.endswith("."+dom) for dom in SECONDARY_DISCOVERY_DOMAINS):
        return True
    if host=="github.com":
        return path.startswith("/trending") or "/discussions/" in path or "/issues/" in path
    if host=="huggingface.co":
        return "/discussions" in path or "/community" in path
    if host in DISCUSSION_HOSTS or host.startswith(("forum.","forums.","discourse.","discuss.","discussions.","community.")):
        return "/t/" in path or "/threads/" in path or "/topic/" in path
    return False
FIELDS = set(TEXT_FIELDS) | set(LIST_FIELDS) | set(OPTIONAL) | {"capabilities", "community_sources"}
ALLOWED_REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+$")
# Known non-repository paths on github.com.
GITHUB_NON_REPOS = {"about", "account", "apps", "collections", "contact",
                   "dashboard", "enterprise", "events", "explore", "features",
                   "issues", "login", "marketplace", "new", "notifications",
                   "orgs", "pricing", "pulls", "search", "security", "settings",
                   "site", "sponsors", "topics", "trending", "users"}


class CatalogError(ValueError):
    pass


def clean_url(value: str, kind: str | None = None) -> str:
    """Canonical HTTPS address; retain site/docs paths and meaningful query strings."""
    if not isinstance(value, str) or value != value.strip() or any(
        c.isspace() or ord(c) < 32 or c in '<>\\' for c in value
    ):
        raise CatalogError(f"Invalid URL: {value!r}")
    try:
        p = urlsplit(value)
        port = p.port
    except ValueError as exc:
        raise CatalogError(f"Invalid URL: {value!r}") from exc
    if p.scheme.lower() != "https" or not p.hostname or p.username or p.password:
        raise CatalogError(f"HTTPS URL without credentials required: {value!r}")
    host = p.hostname.lower()
    if "." not in host or host.startswith(".") or host.endswith("."):
        raise CatalogError(f"Public domain required: {value!r}")
    netloc = host if port in (None, 443) else f"{host}:{port}"
    path = p.path or ""
    if kind == "repo" and host in ("github.com", "www.github.com"):
        parts = path.strip("/").split("/")
        if (len(parts) < 2 or any(not ALLOWED_REPO_RE.fullmatch(part)
                       for part in parts[:2]) or parts[0].lower() in GITHUB_NON_REPOS
                or any(part in (".", "..") for part in parts[:2])):
            raise CatalogError(f"Not a GitHub owner/repository URL: {value!r}")
        owner, repo = parts[:2]
        if repo.lower().endswith(".git"):
            repo = repo[:-4]
        if not repo:
            raise CatalogError(f"Not a GitHub owner/repository URL: {value!r}")
        return f"https://github.com/{owner.lower()}/{repo.lower()}"
    # Do not discard a fragment when it identifies a section in linked documentation.
    return urlunsplit(("https", netloc, path.rstrip("/"), p.query, p.fragment))


def canonical_key(entry: dict) -> str:
    """Dedup repository addresses, even when links use case variants or subpaths."""
    url = clean_url(entry["url"], entry["kind"])
    # A docs/site entry can also point at a bare GitHub repo. Treat it as the same target.
    p = urlsplit(url)
    if p.hostname in ("github.com", "www.github.com") and len(p.path.strip("/").split("/")) == 2:
        try:
            return clean_url(url, "repo")
        except CatalogError:
            pass
    return url


def clean_text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CatalogError(f"{field}: required nonempty string (use 'Unknown — verify before use' when unverified)")
    # Only plain text belongs in descriptions; normalize line/space runs.
    if any(ord(c) < 32 and c not in "\t\n\r" for c in value):
        raise CatalogError(f"{field}: disallowed control character")
    return " ".join(value.split())



def normalize_capabilities(raw: object, fallback_date: str) -> dict:
    """No absent claim becomes a positive filter match; documented claims need primary evidence."""
    if not isinstance(raw, dict):
        raise CatalogError("capabilities: expected an object")
    result = {}
    for key, item in raw.items():
        if key not in CAPABILITY_LABELS:
            raise CatalogError(f"capabilities: unknown key {key!r}")
        if not isinstance(item, dict) or set(item) - {"status","note","evidence_urls","verified_date"}:
            raise CatalogError(f"capabilities.{key}: expected status/note/evidence_urls/optional verified_date")
        status = item.get("status")
        if not isinstance(status,str) or status not in CAPABILITY_STATUSES:
            raise CatalogError(f"capabilities.{key}: status must be yes, no or unknown")
        note = clean_text(item.get("note", "Not established by a reviewed primary source." if status=="unknown" else None), f"capabilities.{key}.note")
        refs = item.get("evidence_urls", [])
        if not isinstance(refs,list):
            raise CatalogError(f"capabilities.{key}.evidence_urls: expected array")
        urls = list(dict.fromkeys(clean_url(v) for v in refs))
        if status != "unknown" and not any(not is_secondary_evidence(url) for url in urls):
            raise CatalogError(f"capabilities.{key}: yes/no requires at least one original project evidence URL, not only community discovery evidence")
        checked = item.get("verified_date",fallback_date)
        try:
            if not isinstance(checked,str) or date.fromisoformat(checked).isoformat()!=checked:
                raise ValueError()
        except ValueError as exc:
            raise CatalogError(f"capabilities.{key}.verified_date: expected YYYY-MM-DD") from exc
        result[key] = {"status":status,"note":note,"evidence_urls":urls,"verified_date":checked}
    return result


def normalize_community_sources(raw: object) -> list[str]:
    if not isinstance(raw,list):
        raise CatalogError("community_sources: expected array of public HTTPS URLs")
    return list(dict.fromkeys(clean_url(v) for v in raw))


def merge_capabilities(left: dict, right: dict) -> dict:
    """Prefer evidence over absent/unknown. Conflicting evidence becomes unknown, not guessed yes."""
    out = {k:dict(v) for k,v in left.items()}
    for key, b in right.items():
        a=out.get(key)
        if not a:
            out[key]=dict(b)
            continue
        urls=list(dict.fromkeys(a["evidence_urls"]+b["evidence_urls"]))
        checked=max(a["verified_date"],b["verified_date"])
        conflict=(a["status"] != b["status"] and "unknown" not in (a["status"],b["status"])) or a["note"].startswith("Conflicting source evidence:") or b["note"].startswith("Conflicting source evidence:")
        if conflict:
            out[key]={"status":"unknown","note":"Conflicting source evidence: review the linked primary sources before relying on this capability.","evidence_urls":urls,"verified_date":checked}
        else:
            preferred=b if a["status"]=="unknown" and b["status"]!="unknown" else a
            other=a if preferred is b else b
            note=preferred["note"]
            if preferred["status"]==other["status"] and other["note"].casefold() not in note.casefold() and len(note)+len(other["note"])<600:
                note=note.rstrip(".")+". "+other["note"]
            out[key]={"status":preferred["status"],"note":note,"evidence_urls":urls,"verified_date":preferred["verified_date"]}
    return out


def capability_status(entry: dict, key: str) -> str:
    return entry.get("capabilities",{}).get(key,{}).get("status","unknown")


def normalize_entry(raw: dict, *, require_primary: bool = False) -> dict:
    if not isinstance(raw, dict):
        raise CatalogError("Entry must be an object")
    extra = set(raw) - FIELDS
    if extra:
        raise CatalogError(f"Unknown fields: {', '.join(sorted(extra))}")
    entry = {k: clean_text(raw.get(k), k) for k in TEXT_FIELDS}
    for k, default in OPTIONAL.items():
        entry[k] = clean_text(raw.get(k, default), k)
    for k, choices in CHOICES.items():
        entry[k] = entry[k].lower()
        if entry[k] not in choices:
            raise CatalogError(f"{k}: choose from {', '.join(sorted(choices))}")
    entry["url"] = clean_url(entry["url"], entry["kind"])
    try:
        d = date.fromisoformat(entry["verified_date"])
        if d.isoformat() != entry["verified_date"]:
            raise ValueError()
    except ValueError as exc:
        raise CatalogError("verified_date must be YYYY-MM-DD") from exc
    for k in LIST_FIELDS:
        seq = raw.get(k)
        if not isinstance(seq, list) or not seq:
            raise CatalogError(f"{k}: required nonempty array")
        vals = []
        for item in seq:
            item = clean_text(item, k)
            if k == "source_urls":
                item = clean_url(item)
            if item not in vals:
                vals.append(item)
        entry[k] = vals
    if "capabilities" in raw:
        entry["capabilities"] = normalize_capabilities(raw["capabilities"],entry["verified_date"])
    if "community_sources" in raw:
        entry["community_sources"] = normalize_community_sources(raw["community_sources"])
    if require_primary and entry["verification_level"] != "primary-verified":
        raise CatalogError("Only primary-verified entries belong in the public catalog")
    return entry


def load_entries(path: Path) -> list:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CatalogError(f"{path}: {exc}") from exc
    if not isinstance(value, list):
        raise CatalogError(f"{path}: expected top-level JSON array")
    return value



UNKNOWN = "Unknown — verify before use"


def prepare_entries(raw: object, *, assume_primary: bool = False,
                    default_detail: str = "detailed", verified_date: str | None = None) -> list[dict]:
    """Adapt a research array to the strict schema without silently asserting new facts."""
    if isinstance(raw, dict):
        for key in ("entries", "resources", "tools", "catalog", "items"):
            if isinstance(raw.get(key), list):
                raw = raw[key]
                break
    if not isinstance(raw, list):
        raise CatalogError("Expected a list or an object containing entries/resources/tools/catalog/items")
    rows = []
    for i, item in enumerate(raw, 1):
        if not isinstance(item, dict):
            raise CatalogError(f"Adapter row {i}: expected an object")
        def pick(*keys, fallback=UNKNOWN):
            for key in keys:
                v = item.get(key)
                if isinstance(v,str) and v.strip():
                    return v
                if isinstance(v,dict):
                    for subkey in ("name","url","spdx_id","label","text"):
                        if isinstance(v.get(subkey),str) and v[subkey].strip():
                            return v[subkey]
                if isinstance(v,list) and v and all(isinstance(x,str) for x in v):
                    return "; ".join(v)
            return fallback
        url=pick("url","repo_url","repo","repository","github","link","canonical_url","homepage",fallback="")
        if not url:
            raise CatalogError(f"Adapter row {i}: missing URL")
        if not url.startswith("https://") and re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",url):
            url="https://github.com/"+url
        name=pick("name","title","tool","resource",fallback=urlsplit(url).path.strip("/").split("/")[-1] or urlsplit(url).hostname or "Untitled")
        kind=pick("kind","type","resource_type",fallback="")
        kind={"repository":"repo","github":"repo","website":"site","documentation":"docs","article":"docs","guide":"docs"}.get(kind.lower(),kind.lower())
        if kind not in CHOICES["kind"]:
            kind="site"
            parts=urlsplit(url)
            if parts.hostname in ("github.com","www.github.com") and len(parts.path.strip("/").split("/"))==2:
                kind="repo"
        verification=pick("verification_level",fallback="primary-verified" if assume_primary else "needs-review").lower()
        if verification not in CHOICES["verification_level"]:
            verification="primary-verified" if assume_primary else "needs-review"
        if assume_primary:
            # Explicit caller assertion after independently checking each input.
            verification="primary-verified"
        execution=pick("execution","runs_on","availability","deployment","environment","access_mode","local_hosted",fallback="unknown").lower()
        execution={"self-hosted":"local","self hosted":"local","offline":"local","cloud":"hosted","online":"hosted","local/cloud":"both","local + hosted":"both","local and hosted":"both","local/hosted":"both"}.get(execution,execution)
        if execution not in CHOICES["execution"]:
            execution="unknown"
        tags=item.get("tags") or item.get("keywords") or []
        if isinstance(tags,str):
            tags=[x.strip() for x in tags.split(",") if x.strip()]
        if not isinstance(tags,list):
            tags=[]
        tags=[t for t in tags if isinstance(t,str) and t.strip()]
        sources=[]
        for key in ("source_urls","sources","source_url","source","primary_source","primary_url","evidence_urls","evidence","docs_url","official_docs"):
            v=item.get(key)
            if isinstance(v,str): v=[v]
            if isinstance(v,dict): v=[v]
            if isinstance(v,list):
                for x in v:
                    if isinstance(x,dict):
                        x=x.get("url") or x.get("link") or ""
                    if isinstance(x,str) and x.startswith("https://") and not any(ch.isspace() for ch in x):
                        sources.append(x)
        detail=pick("detail_level",fallback=default_detail).lower()
        if detail not in CHOICES["detail_level"]:
            detail=default_detail
        row={
            "name":name,"url":url,"kind":kind,
            "category":pick("category","group","section",fallback="General"),
            "tags":tags or ["general"],
            "use_case":pick("use_case","description","role","purpose","summary","what_it_does"),
            "setup":pick("setup","getting_started","how_to_use","install","setup_notes","requirements"),
            "access_cost":pick("access_cost","cost","pricing","access","cost_access"),
            "license":pick("license","licence","license_spdx"),
            "model_effort":pick("model_effort","effort","recommended_effort","model_recommendation","recommended_model_effort","model_settings"),
            "limitations":pick("limitations","caveats","caveat","limits","notes","limitation"),
            "source_urls":list(dict.fromkeys([url]+sources)),
            "verified_date":pick("verified_date","checked_date","date_verified",fallback=verified_date or ""),
            "execution":execution,"verification_level":verification,"detail_level":detail,
        }
        if "capabilities" in item:
            row["capabilities"]=item["capabilities"]
        if "community_sources" in item:
            row["community_sources"]=item["community_sources"]
        if not row["verified_date"]:
            raise CatalogError(f"Adapter row {i} ({name!r}): missing checked date; supply --verified-date only if this is the actual verification date")
        try:
            rows.append(normalize_entry(row))
        except CatalogError as exc:
            raise CatalogError(f"Adapter row {i} ({name!r}): {exc}") from exc
    return rows


def validate_entries(raw: list, *, require_primary: bool = False) -> list[dict]:
    if not isinstance(raw, list):
        raise CatalogError("Catalog must be an array")
    result, errors, seen = [], [], {}
    for i, record in enumerate(raw, 1):
        try:
            entry = normalize_entry(record, require_primary=require_primary)
            key = canonical_key(entry)
            if key in seen:
                raise CatalogError(f"Duplicate target {key} (also row {seen[key]})")
            seen[key] = i
            result.append(entry)
        except CatalogError as exc:
            name = record.get("name") if isinstance(record, dict) else None
            errors.append(f"Row {i}{' (' + str(name) + ')' if name else ''}: {exc}")
    if errors:
        raise CatalogError("\n".join(errors))
    return result


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda e: (e["category"].casefold(), e["name"].casefold(), e["url"]))


def merge_entries(*groups: list, require_primary: bool = False) -> tuple[list[dict], list[str]]:
    """Keep first equal-level record, preserve source URLs and tags, disclose conflicts."""
    merged, conflicts = {}, []
    level = {"needs-review": 0, "source-listed": 1, "primary-verified": 2}
    for group in groups:
        for raw in group:
            entry = normalize_entry(raw)
            key = canonical_key(entry)
            existing = merged.get(key)
            if existing is None:
                merged[key] = entry
                continue
            if (level[entry["verification_level"]], entry["detail_level"] == "detailed") > (level[existing["verification_level"]], existing["detail_level"] == "detailed"):
                winner, other = entry, existing
            else:
                winner, other = existing, entry
            winner = dict(winner)
            changed = [k for k in FIELDS - set(LIST_FIELDS) - {"capabilities","community_sources"}
                       if winner.get(k) != other.get(k)]
            if changed:
                conflicts.append(f"{key}: retained {winner['name']!r} ({winner['verification_level']}); differed: {', '.join(sorted(changed))}")
            for k in LIST_FIELDS:
                winner[k] = list(dict.fromkeys(winner[k] + other[k]))
            if "capabilities" in winner or "capabilities" in other:
                winner["capabilities"]=merge_capabilities(winner.get("capabilities",{}),other.get("capabilities",{}))
            if "community_sources" in winner or "community_sources" in other:
                winner["community_sources"]=list(dict.fromkeys(winner.get("community_sources",[])+other.get("community_sources",[])))
            merged[key] = winner
    return sort_entries(validate_entries(list(merged.values()), require_primary=require_primary)), conflicts


def md_text(value: str) -> str:
    # Escape HTML first; then punctuation with Markdown meaning. Keep line breaks out of cells.
    value = html.escape(value, quote=False)
    return re.sub(r"([\\`*_{}\[\]()#+.!|~>-])", r"\\\1", value)


def md_link(label: str, url: str) -> str:
    # Angle-bracket target permits parentheses; prohibit unsafe labels/targets in validation.
    return f"[{md_text(label)}](<{url}>)"


def grouped(entries: list[dict]) -> dict[str, list[dict]]:
    groups: dict[str, list] = {}
    for e in sort_entries(entries):
        groups.setdefault(e["category"], []).append(e)
    return groups


def readme(entries: list[dict]) -> str:
    groups = grouped(entries)
    total = len(entries)
    kind_counts = {k: sum(e["kind"] == k for e in entries) for k in ("repo","site","docs")}
    lines = [
        "# Super Mega Ultimate AI Tools Directory",
        "",
        "> A practical, source-linked directory of repositories, tools and documentation. Independent community project; not affiliated with OpenAI or any listed vendor.",
        "",
        f"**{total} primary-verified entries · {kind_counts['repo']} repository links · {kind_counts['site']} sites · {kind_counts['docs']} documentation links · {len(groups)} categories.**",
        f"**{sum(e['detail_level'] == 'detailed' for e in entries)} detailed profiles · {sum(e['detail_level'] == 'link-index' for e in entries)} compact verified link-index entries.**",
        "",
        "[Open the searchable directory website](https://itsdways.github.io/ultimate-ai-tools-directory/) · [Full detailed catalog](CATALOG.md) · [Machine-readable catalog](data/catalog.json) · [Download or clone this repository and open the offline search page](index.html) · [Model and effort guide](MODEL-GUIDE.md) · [Why this exists](WHY.md) · [Sources and coverage](SOURCES.md) · [Contributing](CONTRIBUTING.md)",
        "",
        "Detailed profiles include original usage notes, setup guidance, cost/access and license metadata when verified, limitations and source references. Compact link-index records verify the public destination but intentionally leave unreviewed metadata unknown. Model-effort suggestions are **editorial recommendations**, not benchmarks or guarantees. A linked project retains its own license, costs and terms; availability may change. Primary verification means the authoritative public resource was checked, not that every product was installed or independently benchmarked.",
        "",
        "## Evidence-based filters",
        "",
        "The searchable directory distinguishes documented free local use from documented free hosted use, offline use, Mac compatibility, browser-based execution and Codex-specific workflow compatibility. A missing or inconclusive claim is **unknown**, not a negative result and not a match for a positive filter. Free source code does not establish free hosting, hardware, model weights, API use or an ongoing free plan.",
        "",
        "Capability counts (documented yes): " + " · ".join(f"{label}: {sum(capability_status(e,key)=='yes' for e in entries)}" for key,label in CAPABILITY_LABELS.items()) + ".",
        "",
        "## Start here",
        "",
        "1. Choose your task below. Open the full catalog for caveats and setup.",
        "2. Use the least complex tool and model that meet the task. Increase reasoning effort only for difficult planning, integration or debugging.",
        "3. Keep generated assets and data rights in mind; inspect the actual output in the target application.",
        "4. Report stale links or inaccurate claims with a primary source. Unverified candidates are kept out of the main index.",
        "",
        "## Directory",
        "",
    ]
    for category, rows in groups.items():
        lines.extend([f"### {md_text(category)} ({len(rows)})", "",
                      "| Resource | Use case | Access | Suggested model effort |",
                      "| --- | --- | --- | --- |"])
        for e in rows:
            lines.append(f"| {md_link(e['name'], e['url'])} · {e['kind']} · {'profile' if e['detail_level']=='detailed' else 'link index'} | {md_text(e['use_case'])} | {md_text(e['access_cost'])} | {md_text(e['model_effort'])} |")
        lines.append("")
    lines.extend([
        "## Use offline",
        "",
        "Clone or download the ZIP, then open `index.html` directly in a browser. No server, installed dependencies, API key, analytics or network requests are needed to browse the catalog. Opening external resource links requires internet access.",
        "",
        "## Reproduce and contribute",
        "",
        "```sh",
        "python3 tools/catalog.py validate",
        "python3 tools/catalog.py build",
        "python3 tools/catalog.py check",
        "python3 -m unittest discover -s tests -v",
        "```",
        "",
        "See [CONTRIBUTING.md](CONTRIBUTING.md) for source verification, canonical deduplication, metadata and update rules. The generated pages come from a single catalog, so edit JSON rather than hand-editing the README.",
        "",
        "## License",
        "",
        "MIT applies to this directory's original code and editorial descriptions. Linked software, assets, services and articles keep their respective licenses and terms. No third-party source code, media or proprietary course content has been republished.",
        "",
    ])
    return "\n".join(lines)


def catalog_markdown(entries: list[dict]) -> str:
    lines = [
        "# Detailed tool catalog",
        "",
        f"{len(entries)} primary-verified entries. [Short directory](README.md) · [Offline search](index.html).",
        "",
        "Detailed profiles and compact verified links are separated below. A compact link is not a claim that installation, license, pricing, or functionality was fully reviewed.",
        "",
        "Model/effort suggestions are editorial recommendations. Costs and licenses may change; verify the original source before relying on them. Primary verification is a source check, not a performance test.",
        "",
    ]
    for category, rows in grouped([e for e in entries if e["detail_level"] == "detailed"]).items():
        lines.append(f"## {md_text(category)}")
        lines.append("")
        for e in rows:
            lines.extend([
                f"### {md_link(e['name'], e['url'])}",
                "",
                f"**What it is:** {e['kind']} · {e['execution']} · {md_text(e['use_case'])}",
                "",
                f"- **Setup:** {md_text(e['setup'])}",
                f"- **Access and cost:** {md_text(e['access_cost'])}",
                f"- **License:** {md_text(e['license'])}",
                f"- **Suggested model effort:** {md_text(e['model_effort'])}",
                f"- **Limits / check first:** {md_text(e['limitations'])}",
                f"- **Tags:** {md_text(', '.join(e['tags']))}",
                f"- **Primary-source evidence ({e['verified_date']}):** " + " · ".join(md_link(f"Source {i}", u) for i, u in enumerate(e["source_urls"], 1)),
                "",
            ])
            if e.get("capabilities"):
                lines.extend(["**Documented capabilities (missing = unknown):**", ""])
                for key,label in CAPABILITY_LABELS.items():
                    claim=e["capabilities"].get(key)
                    if not claim: continue
                    links=" · ".join(md_link(f"Evidence {i}",u) for i,u in enumerate(claim["evidence_urls"],1))
                    lines.append(f"- {label}: **{claim['status']}** · {md_text(claim['note'])} ({claim['verified_date']})" + (" · "+links if links else ""))
                lines.append("")
            if e.get("community_sources"):
                lines.extend(["**Community discovery (not primary capability evidence):** "+" · ".join(md_link(f"Discussion {i}",u) for i,u in enumerate(e["community_sources"],1)),""])
    compact = [e for e in entries if e["detail_level"] == "link-index"]
    if compact:
        lines.extend(["# Compact verified link index", "",
                      "Primary destination checked; unreviewed detail remains unknown.", ""])
        for category, rows in grouped(compact).items():
            lines.extend([f"## {md_text(category)}", "", "| Resource | Use case | Access / license | Suggested effort | Notes | Source |", "| --- | --- | --- | --- | --- | --- |"])
            for e in rows:
                evidence = " · ".join(md_link(f"Source {i}", u) for i,u in enumerate(e["source_urls"],1))
                lines.append(f"| {md_link(e['name'],e['url'])} | {md_text(e['use_case'])} | {md_text(e['access_cost'])} · {md_text(e['license'])} | {md_text(e['model_effort'])} | {md_text(e['limitations'])} | {evidence} |")
                if e.get("capabilities") or e.get("community_sources"):
                    details=[]
                    for key,label in CAPABILITY_LABELS.items():
                        if key not in e.get("capabilities",{}): continue
                        claim=e["capabilities"][key]
                        detail=label+": "+claim["status"]+" — "+md_text(claim["note"])
                        links=" · ".join(md_link(f"Evidence {i}",u) for i,u in enumerate(claim["evidence_urls"],1))
                        details.append(detail+(" ("+links+")" if links else ""))
                    if e.get("community_sources"):
                        details.append("Community discovery: "+" · ".join(md_link(f"Discussion {i}",u) for i,u in enumerate(e["community_sources"],1)))
                    lines.append(f"| ↳ {md_text(e['name'])} | {'; '.join(details)} | | | | |")
            lines.append("")
    return "\n".join(lines)


def offline_html(entries: list[dict]) -> str:
    template = (ROOT / "tools" / "index.template.html").read_text(encoding="utf-8")
    # JSON inside an HTML raw-text script element must escape '<' to prevent script termination.
    payload = json.dumps(sort_entries(entries), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return template.replace("{{CATALOG_JSON}}", payload)


def output_files(entries: list[dict]) -> dict[str, str]:
    return {"README.md": readme(entries), "CATALOG.md": catalog_markdown(entries), "index.html": offline_html(entries)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for cmd in ("validate", "build", "check"):
        p = commands.add_parser(cmd)
        p.add_argument("--catalog", type=Path, default=CATALOG)
        if cmd != "validate":
            p.add_argument("--out-dir", type=Path, default=ROOT)
        else:
            p.add_argument("--allow-candidates", action="store_true")
    p = commands.add_parser("merge")
    p.add_argument("inputs", type=Path, nargs="+")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--allow-candidates", action="store_true")
    p.add_argument("--force", action="store_true")
    p = commands.add_parser("prepare", help="Adapt heterogeneous research records to the strict schema")
    p.add_argument("input", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--verified-date")
    p.add_argument("--detail-level", choices=sorted(CHOICES["detail_level"]), default="detailed")
    p.add_argument("--assume-primary", action="store_true", help="Explicit assertion: caller independently checked every primary destination")
    p.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            raw = json.loads(args.input.read_text(encoding="utf-8"))
            records = prepare_entries(raw, assume_primary=args.assume_primary, default_detail=args.detail_level, verified_date=args.verified_date)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("w" if args.force else "x", encoding="utf-8") as f:
                json.dump(records, f, ensure_ascii=False, indent=2)
                f.write("\n")
            print(f"Prepared {len(records)} records for review and merge into {args.out}.")
            return 0
        if args.command == "merge":
            rows, conflicts = merge_entries(*(load_entries(p) for p in args.inputs), require_primary=not args.allow_candidates)
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("w" if args.force else "x", encoding="utf-8") as f:
                json.dump(rows, f, ensure_ascii=False, indent=2)
                f.write("\n")
            for conflict in conflicts:
                print("Duplicate:", conflict, file=sys.stderr)
            print(f"Merged {len(rows)} unique entries into {args.out}; {len(conflicts)} conflict(s) disclosed.")
            return 0
        rows = sort_entries(validate_entries(load_entries(args.catalog), require_primary=not getattr(args, "allow_candidates", False)))
        print(f"Validated {len(rows)} unique entries in {len(grouped(rows))} categories.")
        if args.command == "validate":
            return 0
        outputs = output_files(rows)
        if args.command == "check":
            stale = [name for name, content in outputs.items()
                     if not (args.out_dir / name).is_file()
                     or (args.out_dir / name).read_text(encoding="utf-8") != content]
            if stale:
                raise CatalogError("Generated files stale or missing: " + ", ".join(stale) + ". Run build.")
            print("Generated files are up to date.")
            return 0
        args.out_dir.mkdir(parents=True, exist_ok=True)
        for name, content in outputs.items():
            (args.out_dir / name).write_text(content, encoding="utf-8")
        print("Built README.md, CATALOG.md and offline index.html.")
        return 0
    except (CatalogError, OSError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
