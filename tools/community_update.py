#!/usr/bin/env python3
"""Enrich a public baseline with explicitly reviewed community discoveries without replacing old profiles."""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit,parse_qs
import re

import catalog
import integrate

COMMUNITY_HOSTS = {
    "reddit.com": "Reddit", "redd.it": "Reddit",
    "news.ycombinator.com": "Hacker News",
    "dev.to": "DEV Community",
    "x.com": "X", "twitter.com": "X",
    "github.com": "GitHub community",
    "huggingface.co": "Hugging Face community",
}

def community_domain(url):
    host=urlsplit(url).hostname or ""
    if host.startswith("www."):host=host[4:]
    if host.endswith(".reddit.com"):return "Reddit"
    return COMMUNITY_HOSTS.get(host,host)


def community_identity(url):
    """Count repeat links to one public discussion once, preserving original evidence URLs on rows."""
    p=urlsplit(url)
    host=(p.hostname or "").removeprefix("www.")
    path=p.path.rstrip("/")
    domain=community_domain(url)
    if domain=="Reddit":
        m=re.search(r"/comments/([a-z0-9]+)(?:/|$)",path,re.I)
        if m:return ("Reddit",m.group(1).lower())
        if host=="redd.it" and re.fullmatch(r"/[a-z0-9]+",path,re.I):return ("Reddit",path[1:].lower())
    if host=="news.ycombinator.com" and path=="/item":
        value=parse_qs(p.query).get("id",[])
        if value:return ("Hacker News",value[0])
    if domain=="X":
        m=re.search(r"/status/(\d+)(?:/|$)",path)
        if m:return ("X",m.group(1))
    if host=="github.com":
        m=re.match(r"/([^/]+/[^/]+)/(issues|discussions)/(\d+)(?:/|$)",path,re.I)
        if m:return (domain,m.group(1).lower()+"/"+m.group(2).lower()+"/"+m.group(3))
    if host in catalog.DISCUSSION_HOSTS or host.startswith(("forum.","forums.","discourse.","discuss.","discussions.","community.")):
        m=re.search(r"/t/(?:[^/]+/)?(\d+)(?:/|$)",path)
        if m:return (domain,"topic "+m.group(1))
    return (domain,url)

def discovery_url(url, primary_capability_urls=()):
    """Recognize explicit discussion/discovery destinations only; vendor blogs may be primary."""
    p=urlsplit(url)
    host=(p.hostname or "").removeprefix("www.")
    path=p.path.casefold()
    if host in {"reddit.com","old.reddit.com","redd.it"}:
        return host=="redd.it" or "/comments/" in path
    if host=="news.ycombinator.com":
        return path.rstrip("/") in ("/item","/news","/newest","/show")
    if host=="dev.to": return bool(path.strip("/"))
    if host in {"x.com","twitter.com"}: return "/status/" in path
    if host=="github.com": return path.startswith("/trending") or "/discussions/" in path or "/issues/" in path
    if host=="huggingface.co":return "/discussions" in path or "/community" in path
    if host in catalog.DISCUSSION_HOSTS or host.startswith(("forum.","forums.","discourse.","discuss.","discussions.","community.")):return "/t/" in path or "/threads/" in path or "/topic/" in path
    return False

def adapt_community(raw, verified_date):
    if not isinstance(raw,dict): raise catalog.CatalogError("Community source row must be an object")
    row=integrate.enrich_raw(raw,default_detail="detailed",verified_date=verified_date)
    # Explicit reviewed discovery URLs from each batch may include unusual forums or blog articles.
    refs=list(row.get("community_sources",[]))
    for key in ("community_source","community_urls","discussion_urls","discovery_source","discovery_sources","discovery_url"):
        v=raw.get(key,[])
        if isinstance(v,str):v=[v]
        if isinstance(v,list):
            for value in v:
                if isinstance(value,dict):value=value.get("url",value.get("link"))
                if isinstance(value,str) and value.startswith("https://"):
                    refs.append(catalog.clean_url(value))
    cap_urls={u for claim in row.get("capabilities",{}).values() for u in claim["evidence_urls"]}
    refs.extend(u for u in row["source_urls"] if discovery_url(u,cap_urls))
    refs=list(dict.fromkeys(refs))
    if refs:row["community_sources"]=refs
    return catalog.normalize_entry(row,require_primary=True)


def enrich_profile(existing, incoming):
    """Baseline narrative and dates remain intact; add checked evidence and source references only."""
    out=dict(existing)
    for field in ("source_urls","community_sources","tags"):
        if field in existing or field in incoming:
            out[field]=list(dict.fromkeys(existing.get(field,[])+incoming.get(field,[])))
    if "capabilities" in existing or "capabilities" in incoming:
        out["capabilities"]=catalog.merge_capabilities(existing.get("capabilities",{}),incoming.get("capabilities",{}))
    return out


def combine(base, backfills, discoveries):
    baseline=catalog.validate_entries(base,require_primary=True)
    original={catalog.canonical_key(row):row for row in baseline}
    merged=dict(original)
    backfill_updates=set()
    for row in backfills:
        key=catalog.canonical_key(row)
        if key not in original:
            raise catalog.CatalogError(f"Backfill is existing-only: {key}")
        after=enrich_profile(merged[key],row)
        if after!=merged[key]:backfill_updates.add(key)
        merged[key]=after
    incoming_keys=set()
    repeated=0
    new_map={}
    discovery_updates=set()
    for row in discoveries:
        key=catalog.canonical_key(row)
        if key in incoming_keys:repeated+=1
        incoming_keys.add(key)
        if key in original:
            after=enrich_profile(merged[key],row)
            if after!=merged[key]:discovery_updates.add(key)
            merged[key]=after
        elif key in new_map:
            # New records only: use standard richer-profile reconciliation with cautious capabilities.
            combined,_=integrate.reconcile([new_map[key],row])
            new_map[key]=combined[0]
        else:
            new_map[key]=row
    merged.update(new_map)
    result=catalog.sort_entries(catalog.validate_entries(list(merged.values()),require_primary=True))
    # Verify no baseline identity or narrative field was removed/replaced.
    for key,old in original.items():
        now=merged[key]
        for field in catalog.TEXT_FIELDS+tuple(catalog.OPTIONAL):
            if now[field]!=old[field]:
                raise catalog.CatalogError(f"Unexpected baseline field change: {key} {field}")
    counts={key:Counter(catalog.capability_status(row,key) for row in result) for key in catalog.CAPABILITY_LABELS}
    refs={u for row in result for u in row.get("community_sources",[])}
    identities={community_identity(u) for u in refs}
    domains=Counter(domain for domain,_ in identities)
    summary={
        "baseline_count":len(original),"incoming_discovery_records":len(discoveries),
        "incoming_distinct_targets":len(incoming_keys),"duplicate_input_targets":repeated,
        "new_unique_resources":len(new_map),"existing_discovery_matches":len(incoming_keys & set(original)),
        "existing_profiles_enriched":len(backfill_updates|discovery_updates),
        "backfill_profiles_enriched":len(backfill_updates),
        "final_count":len(result),"kinds":dict(Counter(row["kind"] for row in result)),
        "detail_levels":dict(Counter(row["detail_level"] for row in result)),
        "categories":{k:len(v) for k,v in catalog.grouped(result).items()},
        "capability_counts":{k:{v:c[v] for v in ("yes","no","unknown")} for k,c in counts.items()},
        "community_link_count":len(identities),"community_exact_url_count":len(refs),"community_domains":dict(sorted(domains.items())),
        "profiles_with_community_sources":sum(bool(r.get("community_sources")) for r in result),
        "profiles_with_capability_evidence":sum(any(catalog.capability_status(r,k)!="unknown" for k in catalog.CAPABILITY_LABELS) for r in result),
    }
    hf_hosts={"huggingface.co","discuss.huggingface.co"}
    hf_refs={u for row in discoveries for u in row["source_urls"] if urlsplit(u).hostname in hf_hosts}
    summary["hf_ecosystem_exact_urls"]=len(hf_refs)
    summary["hf_ecosystem_profiles"]=len({catalog.canonical_key(row) for row in discoveries if any(urlsplit(u).hostname in hf_hosts for u in row["source_urls"])})
    summary["all_discovery_source_exact_urls"]=len({u for row in discoveries for u in row["source_urls"]})
    return result,summary


def generate_sources(base,summary,date):
    kinds=summary["kinds"]; details=summary["detail_levels"]
    lines=[
        "",
        "## V2 community expansion and capability review",
        "",
        f"**Review date: {date}.** The original release and its coverage figures above are retained as historical context.",
        "",
        f"- Previous directory: {summary['baseline_count']} unique resources. This round reviewed {summary['incoming_discovery_records']} community-discovery records across {summary['incoming_distinct_targets']} distinct targets. {summary['new_unique_resources']} new canonical resources were added; {summary['existing_discovery_matches']} targets overlapped the baseline, and {summary['duplicate_input_targets']} discovery records repeated a target within this batch.",
        f"- Current directory: **{summary['final_count']} resources** ({kinds.get('repo',0)} repositories, {kinds.get('site',0)} sites, {kinds.get('docs',0)} documentation links; {details.get('detailed',0)} detailed and {details.get('link-index',0)} compact; {len(summary['categories'])} categories). {summary['existing_profiles_enriched']} baseline profiles gained reviewed metadata or discovery references, including {summary['backfill_profiles_enriched']} capability backfills.",
        f"- {summary['community_link_count']} distinct community discovery destinations ({summary['community_exact_url_count']} exact evidence URLs) across {summary['profiles_with_community_sources']} profiles. Known repeated links to the same discussion are counted once. Community mentions support discovery, not claims of popularity, approval, performance or capability.",
        "",
        "### Community source coverage",
        "",
        "| Community source | Distinct identified links |",
        "| --- | ---: |",
    ]
    for domain,count in summary["community_domains"].items():
        lines.append(f"| {catalog.md_text(domain)} | {count} |")
    lines.extend(["",f"The reviewed discovery records contain {summary.get('all_discovery_source_exact_urls',0)} distinct exact source URLs, including primary verification and secondary context. Hugging Face ecosystem references account for {summary.get('hf_ecosystem_exact_urls',0)} exact URLs across {summary.get('hf_ecosystem_profiles',0)} reviewed canonical profiles: model cards, Spaces, blogs, documentation and forum threads. Only identified discussion/discovery URLs enter the community table; official documentation or a model card is not counted as a community endorsement."])
    if summary.get("research_batches"):
        lines.extend(["", "### Reviewed research batches", "",
                      "Batch figures may overlap and are not added as unique resources.", "",
                      "| Research channel | Reviewed rows | Unique targets in batch | New relative to V1 |",
                      "| --- | ---: | ---: | ---: |"])
        for batch in summary["research_batches"]:
            lines.append(f"| {catalog.md_text(batch['label'])} | {batch['reviewed_rows']} | {batch['unique_targets']} | {batch['new_relative_to_v1']} |")
    lines.extend([
        "",
        "### Evidence-based capability filters",
        "",
        "Positive/negative statuses require a specific primary-source link and explanatory note; missing facts are unknown. A Reddit, Hacker News, DEV or other discussion may identify a tool, but it is not sufficient primary evidence of its features or cost. The local schema validates declarations, not remote truth. Claims have individual verification dates. No compatibility, installation, performance or licensing test is inferred merely from a public repository.",
        "",
        "| Capability | Documented yes | Documented no | Unknown |",
        "| --- | ---: | ---: | ---: |",
    ])
    for key,label in catalog.CAPABILITY_LABELS.items():
        c=summary["capability_counts"][key]
        lines.append(f"| {catalog.md_text(label)} | {c['yes']} | {c['no']} | {c['unknown']} |")
    lines.extend([
        "",
        "Free local and free hosted are distinct claims. Free local means the reviewed source explicitly establishes usable cost-free local operation (hardware, dependencies, weights and services can still cost); free hosted means an established usable free hosted tier or demo, not just a free trial. Hosted quotas, eligibility, features and prices can change: check the linked current terms before depending on them. Offline use may require initial installation/download. Mac and browser claims establish documented support, not a performance guarantee. Codex workflow means explicit documented integration or a verified Codex-specific workflow, not a general assumption that any CLI is supported.",
        "",
        "Community discoveries were individually reviewed against primary destinations before inclusion. This is a bounded review, not exhaustive coverage of any forum or model ecosystem. Original creators retain rights, costs and terms. The next review should verify stale metadata rather than fill unknown fields with guesses.",
        "",
    ])
    base=base.replace("## What this release covers","## What the original V1 release covered",1)
    return base.rstrip()+"\n"+"\n".join(lines)


def read_batch(path):
    raw=json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw,dict):
        raw=next((raw[k] for k in ("entries","resources","tools","catalog","items") if isinstance(raw.get(k),list)),None)
    if not isinstance(raw,list):raise catalog.CatalogError(f"{path.name}: expected array")
    return raw


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base",type=Path,required=True)
    p.add_argument("--backfill",nargs="*",type=Path,default=[])
    p.add_argument("--community",nargs="+",type=Path,required=True,help="Explicitly primary-reviewed discovery batches")
    p.add_argument("--verified-date",required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--sources-base",type=Path)
    p.add_argument("--sources-out",type=Path)
    p.add_argument("--force",action="store_true")
    args=p.parse_args()
    try:
        base=catalog.load_entries(args.base)
        backfill=[];discoveries=[];research_batches=[]
        base_keys={catalog.canonical_key(r) for r in base}
        for path in args.backfill:
            for i,raw in enumerate(read_batch(path),1):
                try:backfill.append(catalog.normalize_entry(raw,require_primary=True))
                except catalog.CatalogError as e:raise catalog.CatalogError(f"{path.name} row {i}: {e}") from e
        channel_labels={"reddit":"Reddit","hn-dev":"Hacker News & DEV","hf":"Hugging Face","creative":"Creative specialist forums","github":"GitHub discovery","specialist":"OpenAI Community & Obsidian forum"}
        for path in args.community:
            batch=[]
            for i,raw in enumerate(read_batch(path),1):
                try:batch.append(adapt_community(raw,args.verified_date))
                except catalog.CatalogError as e:raise catalog.CatalogError(f"{path.name} row {i}: {e}") from e
            discoveries.extend(batch)
            keys={catalog.canonical_key(r) for r in batch}
            suffix=path.stem.removeprefix("ai-dir-community-")
            label=channel_labels.get(suffix,"Research batch "+str(len(research_batches)+1))
            research_batches.append({"label":label,"reviewed_rows":len(batch),"unique_targets":len(keys),"new_relative_to_v1":len(keys-base_keys)})
        rows,summary=combine(base,backfill,discoveries)
        summary["research_batches"]=research_batches
        if (args.sources_base is None)!=(args.sources_out is None):raise catalog.CatalogError("Use both --sources-base and --sources-out together")
        sources_text=generate_sources(args.sources_base.read_text(encoding="utf-8"),summary,args.verified_date) if args.sources_base else None
        if not args.force and (args.out.exists() or (args.sources_out and args.sources_out.exists())):
            raise catalog.CatalogError("Output exists. Use --force only for reviewed generated files.")
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        if args.sources_out: args.sources_out.write_text(sources_text,encoding="utf-8")
        print(json.dumps(summary,ensure_ascii=False,indent=2))
        return 0
    except (OSError,json.JSONDecodeError,catalog.CatalogError) as e:
        print(f"Error: {e}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
