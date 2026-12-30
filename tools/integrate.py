#!/usr/bin/env python3
"""Merge reviewed primary-source batches into the public directory; explicit inputs only."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys

import catalog

# Broad navigation taxonomy. Keep narrower source labels as search tags.
CATEGORIES = {
    "Coding agents & skills": ("coding agents & skills","coding agents and skills","agent workflows and game engines","agent workflows and visual quality","creative agent workflows","creative engineering guides","ai creative workflows"),
    "Agents, MCP & integrations": ("agents & integrations","mcp and agent integration"),
    "Developer environments": ("local and cloud ide",),
    "AI models & inference": ("local models and inference","local models & inference","ai models & inference","text & scripting"),
    "Automation & productivity": ("workflow automation","privacy and productivity","productivity & office"),
    "Testing & performance": ("testing & performance","developer testing and quality","security & reliability","creative verification"),
    "CAD & engineering": ("cad & engineering","cad & parametric modeling"),
    "3D modeling & animation": ("3d, cad & pipelines","3d modeling and rigging","3d & animation","3d asset generation","3d creation & animation","3d reconstruction","character & motion capture","2d character animation","3d asset authoring","3d editor integrations","character and asset authoring","rigging and motion capture","3d reconstruction & geometry","3d scene reconstruction","3d scientific visuals","animation & motion","character animation","geometry processing","image-to-3d reconstruction"),
    "Games, shaders & graphics": ("games & graphics","3d & graphics","3d, graphics & games","browser game graphics","game engine","shader authoring & agent skills","shader authoring & graphics","shaders and graphics","procedural materials","ar and interactive graphics","game examples and learning","game architecture","game editor integrations","game publishing and discovery","playable development references","rendering and effects","simulation and physics","2d level design","browser 3d splat rendering","browser game physics","game physics","graphics api & engine","graphics qa & software rendering","live visuals & shaders","rendering & denoising","rendering & light transport","creative reference libraries"),
    "Image generation & design": ("graphics & ui","image & multimodal creation","image generation","image restoration","image & video segmentation","design & motion graphics","2d art and sprites","2d art & sprite animation","2d graphics & editor ui","generative visual assets","interface and design","interface motion","color management","image depth estimation","image pipelines & formats"),
    "Audio, speech & sound": ("audio & speech","audio & sound design","audio generation research","audio separation","audio editing","audio assets and sound effects","voice generation","audio and speech","audio effects & post-production"),
    "Video & motion graphics": ("motion graphics & video","video & audio assembly","video & audio generation","video editor","video enhancement","video generation","video & editing","video & post-production","explainer motion graphics","video and media tooling","capture & recording","video & audio programming","video analysis","video delivery & encoding","video interchange & edit automation","video tracking"),
    "Captions & transcription": ("speech recognition & captions","subtitle editing","video & captions","subtitle programming","subtitle rendering"),
    "Documents, PDF & OCR": ("documents & ocr","ocr, pdf and document tooling","ocr & document processing","documents & diagramming"),
    "Search & knowledge": ("search and retrieval","education & knowledge"),
    "Data, science & visualization": ("data & research","data and science","data & integrations","data visualization","science & education","science & simulation","learning & research","simulation & scientific computing","volume formats & simulation"),
    "Mapping & spatial": ("maps & spatial","world and terrain authoring","geospatial & 3d worlds"),
    "Deployment & operations": ("deployment","deployment & operations"),
    "Language & localization": ("nepali language",),
    "Other AI resources": ("general","other","resource","resources"),
}
LOOKUP={n.casefold():c for c,old in CATEGORIES.items() for n in (c,*old)}

def category_for(orig):
    text=orig.casefold()
    if text in LOOKUP:
        return LOOKUP[text]
    for pattern, name in [
        (r"\b(mcp|agent integration|orchestrator)\b","Agents, MCP & integrations"),
        (r"\b(agent|codex|prompt|skills|coding)\b","Coding agents & skills"),
        (r"\b(ide|editor extension|development environment)\b","Developer environments"),
        (r"\b(llm|inference|language model|local model)\b","AI models & inference"),
        (r"\b(automation|productivity|workflow)\b","Automation & productivity"),
        (r"\b(test|testing|benchmark|performance|security|privacy|monitor|debug)\b","Testing & performance"),
        (r"\b(3d|rig|rigging|blender|cad|mesh|animation|gltf)\b","3D modeling & animation"),
        (r"\b(game|games|graphics|shader|ar|vr)\b","Games, shaders & graphics"),
        (r"\b(image|design|illustration|photo|icons)\b","Image generation & design"),
        (r"\b(audio|speech|voice|sound|music)\b","Audio, speech & sound"),
        (r"\b(video|film|motion)\b","Video & motion graphics"),
        (r"\b(caption|subtitle|transcript|transcription|captions)\b","Captions & transcription"),
        (r"\b(document|ocr|pdf)\b","Documents, PDF & OCR"),
        (r"\b(search|retrieval|knowledge|education)\b","Search & knowledge"),
        (r"\b(data|research|science|diagram|visualization|scientific)\b","Data, science & visualization"),
        (r"\b(map|maps|geospatial|terrain|spatial)\b","Mapping & spatial"),
        (r"\b(deployment|operations|hosting|infra|container)\b","Deployment & operations"),
        (r"\b(language|nepali|translation|localization)\b","Language & localization"),
    ]:
        if re.search(pattern,text): return name
    return "Other AI resources"

def unknown(text):
    return not text or text==catalog.UNKNOWN or text.lower().startswith(("unknown","not verified","not established","not identified","not confirmed"))

def enrich_raw(raw, *, default_detail, verified_date):
    """Conservative adapter aliases, preserving primary source URLs and factual scope."""
    rr=dict(raw)
    if "verified_date" not in rr:
        for key in ("verified_at_utc","verified_at"):
            if isinstance(rr.get(key),str): rr["verified_date"]=rr[key][:10];break
    if "access_cost" not in rr:
        for key in ("cost_access","cost","pricing","availability","access"):
            if isinstance(rr.get(key),str) and rr[key].strip():
                rr["access_cost"]=rr[key];break
    if "model_effort" not in rr and isinstance(rr.get("recommended_effort"),str):
        rr["model_effort"]=rr["recommended_effort"]
    if isinstance(rr.get("hosting"),str): rr.setdefault("execution_hints",rr["hosting"])
    if "limitations" not in rr and isinstance(rr.get("fit"),str): rr["limitations"]=rr["fit"]
    # Never include raw third-party description; the adapter consumes only our reviewed fields.
    if "use_case" not in rr:
        for key in ("role","purpose","summary"):
            if isinstance(rr.get(key),str) and rr[key].strip():
                rr["use_case"]=rr[key];break
    if "use_case" not in rr: rr["use_case"]=catalog.UNKNOWN
    # Force repo kind only for actual repo roots; descriptive strings from source aren't enum values.
    if isinstance(rr.get("repo"),str) and "/" in rr["repo"]:
        rr.setdefault("kind","repo")
    descriptive_kind=str(rr.get("kind","")).lower()
    if descriptive_kind in ("official article","reference guide","official documentation"):
        rr["kind"]="docs"
    if "source_urls" not in rr:
        rr["source_urls"]=[]
    if isinstance(rr.get("source_urls"),list):
        for key in ("license_source","primary_source","discovery_source"):
            v=rr.get(key)
            if isinstance(v,str) and v.startswith("https://"):rr["source_urls"].append(v)
    row=catalog.prepare_entries([rr],assume_primary=True,default_detail=default_detail,verified_date=verified_date)[0]
    old=row["category"]
    row["category"]=category_for(old)
    if old.casefold()!=row["category"].casefold():
        row["tags"]=list(dict.fromkeys(row["tags"]+[old]))
    if row["execution"]=="unknown":
        # Use explicit source access/local clues only, not title or imagined deployment.
        hints=" ".join(str(rr.get(k,"")) for k in ("execution_hints","access_cost","availability","hosting")).casefold()
        if re.search(r"\blocal\b|self.hosted|offline", hints):
            if re.search(r"self.host.*(?:cloud|hosted)|local (?:and|or|/|\+) (?:cloud|hosted)|both local and",hints):
                row["execution"]="both"
            else:
                row["execution"]="local"
        elif re.search(r"hosted|cloud service|cloud platform|web service|oauth account|credit.gated",hints):
            row["execution"]="hosted"
    return catalog.normalize_entry(row,require_primary=True)


def score(r):
    meaningful=sum(not unknown(r[k]) for k in ("use_case","setup","access_cost","license","model_effort","limitations"))
    return (r["detail_level"]=="detailed",meaningful,len(r["source_urls"]))

def reconcile(rows):
    dedup={}; conflicts=[]
    for row in rows:
        key=catalog.canonical_key(row)
        if key not in dedup:
            dedup[key]=row;continue
        old=dedup[key]
        # Prefer the richer confirmed profile. Equally useful rows retain the earlier vetted input.
        winner,other=(row,old) if score(row)>score(old) else (old,row)
        winner=dict(winner)
        if winner["kind"] != "repo" and other["kind"] == "docs": winner["kind"]="docs"
        for f in ("use_case","setup","access_cost","license","model_effort","limitations"):
            a,b=winner[f],other[f]
            if unknown(a) and not unknown(b):
                winner[f]=b
            elif not unknown(b) and not unknown(a) and a.casefold()!=b.casefold():
                # Preserve compatible qualified detail when it literally extends the short claim.
                if a.casefold() in b.casefold() and len(b)<=650:
                    winner[f]=b
                elif f=="limitations" and b.casefold() not in a.casefold() and a.casefold() not in b.casefold() and len(a)+len(b)<420:
                    winner[f]=a.rstrip(".")+". "+b
                else:
                    conflicts.append((key,f))
        if winner["execution"]=="unknown":winner["execution"]=other["execution"]
        for f in ("tags","source_urls"):
            winner[f]=list(dict.fromkeys(winner[f]+other[f]))
        # Never move a verified compact record's generic category over a detailed profile.
        if winner["category"]!=other["category"]:
            winner["tags"]=list(dict.fromkeys(winner["tags"]+[other["category"]]))
        if "capabilities" in winner or "capabilities" in other:
            winner["capabilities"]=catalog.merge_capabilities(winner.get("capabilities",{}),other.get("capabilities",{}))
        if "community_sources" in winner or "community_sources" in other:
            winner["community_sources"]=list(dict.fromkeys(winner.get("community_sources",[])+other.get("community_sources",[])))
        winner["verified_date"]=max(winner["verified_date"],other["verified_date"])
        dedup[key]=winner
    return catalog.sort_entries(catalog.validate_entries(list(dedup.values()),require_primary=True)), conflicts

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--primary",nargs="+",type=Path,required=True,help="Explicitly reviewed detailed or mixed data batches")
    p.add_argument("--link-index",nargs="*",type=Path,default=[],help="Explicitly verified public destinations with compact detail")
    p.add_argument("--verified-date",required=True,help="Actual source check date fallback")
    p.add_argument("--out",type=Path,default=catalog.CATALOG)
    p.add_argument("--discovery-slugs",type=Path,help="Reviewed public article slug list; attribution only, never creates entries")
    p.add_argument("--discovery-source",help="Public source link for the reviewed discovery slug list")
    p.add_argument("--verified-redirect",action="append",default=[],help="Independently verified old=canonical GitHub slug redirect")
    p.add_argument("--force",action="store_true")
    args=p.parse_args()
    records=[]; counts=[]
    try:
        for detail,paths in (("detailed",args.primary),("link-index",args.link_index)):
            for path in paths:
                raw=json.loads(path.read_text(encoding="utf-8"))
                if isinstance(raw,dict):
                    raw=next((raw[k] for k in ("entries","resources","tools","catalog","items") if isinstance(raw.get(k),list)),None)
                if not isinstance(raw,list):
                    raise catalog.CatalogError(f"{path}: expected array")
                before=len(records)
                for i,entry in enumerate(raw,1):
                    try:
                        records.append(enrich_raw(entry,default_detail=detail,verified_date=args.verified_date))
                    except Exception as exc:
                        raise catalog.CatalogError(f"{path.name}, row {i}: {exc}") from exc
                counts.append({"batch":path.name,"input_count":len(records)-before})
        result,conflicts=reconcile(records)
        attribution={}
        if args.discovery_slugs:
            if not args.discovery_source:
                raise catalog.CatalogError("--discovery-source is required with --discovery-slugs")
            source=catalog.clean_url(args.discovery_source)
            discovered=json.loads(args.discovery_slugs.read_text(encoding="utf-8"))
            if not isinstance(discovered,list):
                raise catalog.CatalogError("Discovery slug file must be a list")
            redirects={}
            for pair in args.verified_redirect:
                old,sep,new=pair.partition("=")
                if not sep: raise catalog.CatalogError("Redirect must be old=canonical")
                redirects[catalog.clean_url("https://github.com/"+old,"repo")]=catalog.clean_url("https://github.com/"+new,"repo")
            index={catalog.canonical_key(r):r for r in result}
            direct,redirected,missing=0,0,[]
            for item in discovered:
                slug=item if isinstance(item,str) else item.get("slug")
                key=catalog.clean_url("https://github.com/"+slug,"repo")
                target=redirects.get(key,key)
                row=index.get(target)
                if row is None:
                    missing.append(slug)
                    continue
                if target==key:direct+=1
                else:redirected+=1
                row["source_urls"]=list(dict.fromkeys(row["source_urls"]+[source]))
            attribution={"candidate_slugs":len(discovered),"exact_targets":direct,"verified_redirects":redirected,"missing":missing}
        args.out.parent.mkdir(parents=True,exist_ok=True)
        with args.out.open("w" if args.force else "x",encoding="utf-8") as f:
            json.dump(result,f,ensure_ascii=False,indent=2);f.write("\n")
        summary={"sources":counts,"input_count":len(records),"unique_count":len(result),"duplicates_reconciled":len(records)-len(result),
                 "field_conflicts_retained_preferred":len(conflicts),
                 "detailed":sum(x["detail_level"]=="detailed" for x in result),
                 "compact":sum(x["detail_level"]=="link-index" for x in result),
                 "categories":{k:len(v) for k,v in catalog.grouped(result).items()},
                 "kinds":{k:sum(x["kind"]==k for x in result) for k in ("repo","site","docs")},"discovery_attribution":attribution}
        print(json.dumps(summary,ensure_ascii=False,indent=2))
        if conflicts:
            print("Non-identical fields retained from preferred reviewed profile:",file=sys.stderr)
            for key,field in sorted(set(conflicts)):print(f"  {key}: {field}",file=sys.stderr)
        return 0
    except (catalog.CatalogError,OSError,json.JSONDecodeError) as exc:
        print(f"Error: {exc}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
