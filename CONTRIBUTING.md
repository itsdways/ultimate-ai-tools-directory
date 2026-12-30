# Contributing

This is an independently curated, original workflow directory rather than a copy of someone else's "awesome list". Its value is practical context and traceability, not maximum link count alone.

## Add or correct an entry

1. Open the original maintainer's public repository or primary product documentation. Confirm the link really corresponds to the named resource.
2. Check license and setup/access details where available. Do not infer a license from a public GitHub URL. Write **Unknown — verify before use** for missing facts.
3. Explain **one concrete user problem** it addresses, in your own words. Describe any limitations, prerequisites, or account/GPU requirements supported by the primary source.
4. Suggest a model/effort only as editorial guidance. Do not claim measured speed, compatibility, or quality without a reproducible test.
5. Add the source URLs and date of the source check. Avoid affiliate links, raw tracking links, personal/private projects and repetitive copies.
6. Add the object to `data/catalog.json`, then run:

```sh
python3 tools/catalog.py validate
python3 tools/catalog.py build
python3 tools/catalog.py check
python3 -m unittest discover -s tests -v
```

Include generated pages in the same pull request. The directory is entirely local and requires Python 3.10+ for regeneration; there are no Python package dependencies.

## Entry shape

```json
{
  "name": "A resource title",
  "url": "https://github.com/owner/repository",
  "kind": "repo",
  "category": "One clear category",
  "tags": ["animation", "offline"],
  "use_case": "What this resource helps you do.",
  "setup": "Where to begin.",
  "access_cost": "Code is free to obtain; hardware and hosted services may cost money.",
  "license": "Unknown — verify before use",
  "model_effort": "Medium (suggested for ordinary use); High for complex integration.",
  "limitations": "Something that is not guaranteed or supported.",
  "source_urls": ["https://github.com/owner/repository"],
  "verified_date": "2026-12-30",
  "execution": "local",
  "verification_level": "primary-verified",
  "detail_level": "detailed"
}
```

- `kind`: `repo`, `site`, or `docs`. Do not call a product's homepage a repository.
- `execution`: `local`, `hosted`, `both`, or `unknown`. For links not describing software execution, use unknown. Optional, defaults to unknown.
- `verification_level`: `primary-verified` means a public authoritative source was actually checked; `source-listed` means a secondary list cites the resource; `needs-review` means evidence is incomplete. Optional only for ingestion (defaults to needs-review). Only primary-verified entries pass main catalog validation. Candidate records can be retained separately (do not publish private source references or sensitive links).
- `detail_level`: `detailed` (default) or `link-index`. A compact record can have explicitly unknown metadata if the public destination was independently verified. Detailed profiles should contain useful source-backed setup, access, license and caveats. Both public tiers require primary-verified status.
- `source_urls` is an array of exact public evidence links; include a primary source. Secondary posts, gameplay references and articles can supplement, not replace, primary sources.
- `verified_date` indicates the verification date, not the release date.
- GitHub repository URLs are canonicalized to their owner/repo root and deduplicated case-insensitively. Deep docs links remain separate documentation entries only when they add value. The tool discloses duplicate conflicts rather than silently inventing a reconciliation.

## Merge independently researched files

```sh
python3 tools/catalog.py merge data/catalog.json new-research.json --out merged.json
# Inspect duplicate conflict messages and review the merged file before replacing the catalog.
python3 tools/catalog.py validate --catalog merged.json
```

The merge prefers higher verification level, then a detailed record over a compact one; otherwise retains the first record; it preserves unique tags and source URLs. It refuses to overwrite the output unless `--force` is explicitly passed. To include candidate rows in a separate ingestion file, use `--allow-candidates`; public build always requires primary-verified rows.

## Security and attribution

No secrets, personal data, private screenshots, copied code, proprietary datasets or recordings belong in a public directory. Linking an original public resource is distinct from republishing its code or assets. Keep credit with the original maintainers. Review PRs before merging; do not execute untrusted scripts merely because a linked project requests it. Validation is syntactic and cannot prove a link is safe, actively maintained, legally usable, or correctly classified.

## Adapt heterogeneous research inputs

The preparation adapter accepts a JSON array or an object with an array in `entries`, `resources`, `tools`, `catalog`, or `items`. It recognizes common aliases such as title/name, URL/repo/link, description/role/use_case, cost/pricing, caveat/limitations, and source/source_urls. Missing narrative fields become explicitly unknown. Always review the output.

```sh
python3 tools/catalog.py prepare research.json --out prepared.json --verified-date 2026-12-30
python3 tools/catalog.py validate --catalog prepared.json --allow-candidates
```

Preparation does not independently browse URLs. It leaves absent verification as needs-review. Use `--assume-primary` **only** when the caller has independently checked every input’s primary public destination. For that checked compact index, use `--detail-level link-index`. Merge reviewed batches after preparation. Unknown fields are never transformed into unsupported claims.

## Integrate reviewed research batches

For multiple independently checked input arrays, `tools/integrate.py` normalizes categories, adapts known field aliases, and reconciles verified overlap across sources. Pass only explicitly checked research inputs and the actual verification date. The arguments themselves are assertions of primary verification, not automated web checks.

```sh
python3 tools/integrate.py --primary reviewed-a.json reviewed-b.json --link-index checked-links.json --verified-date 2026-12-30 --out proposed.json
python3 tools/catalog.py validate --catalog proposed.json
```

Review duplicate conflict messages before replacing the public catalog. After replacement, rerun build, check, tests and review the release's coverage document.

## Community discovery and evidence-based filters

A community discussion is a discovery lead, not proof of a project's feature, current cost, quality, popularity or license. Independently confirm the original public destination and review applicable primary evidence. Use an optional `community_sources` array for actual public discussion URLs. The directory explicitly labels these as discovery references and keeps them separate from capability evidence.

Optional `capabilities` may be added only for individually checked claims. Omitted keys mean **unknown**, not unsupported. Values are objects with `status` (`yes`, `no` or `unknown`), a short original `note`, `evidence_urls` and optional individual `verified_date` (defaults to the profile review date). For example (illustrative only):

```json
{
  "capabilities": {
    "offline": {
      "status": "yes",
      "note": "Official setup docs explicitly describe running the downloaded model without network access after installation.",
      "evidence_urls": ["https://example.org/documentation/offline"],
      "verified_date": "2026-12-30"
    },
    "free_hosted": {
      "status": "unknown",
      "note": "No current free hosted plan established by reviewed sources.",
      "evidence_urls": []
    }
  },
  "community_sources": ["https://news.ycombinator.com/item?id=123"]
}
```

The allowed capability keys are:

- `free_local`: explicit cost-free local operation; hardware, model weights, optional services and dependencies may still cost. Public source code alone is not evidence of a free usable product.
- `free_hosted`: explicitly documented usable free hosted tier or demo, not a temporary trial or paid-only service.
- `offline`: explicitly documented offline operation after installation or asset/model downloads, not just a local UI that calls a remote API.
- `mac_compatible`: documented macOS support or a verified Mac-specific workflow; OS compatibility is not a hardware-performance guarantee.
- `browser_based`: documented browser-executed application, user-facing browser tool or runtime, not just a website that hosts documentation.
- `codex_compatible`: explicitly documented Codex integration or a verified Codex-specific workflow; a generic CLI does not establish this status automatically.

Both positive and negative claims require at least one applicable primary evidence URL and a clear note. Community-only and conflicting evidence remains unknown. Unknown never passes a positive filter. Do not use legal, medical or other high-stakes claims as capability shorthand.

To extend an existing public release without replacing its reviewed narrative and original dates, use the community update utility:

```sh
python3 tools/community_update.py \
  --base data/catalog.json \
  --backfill checked-existing-profiles.json \
  --community reviewed-new-tools.json reviewed-discussions.json \
  --verified-date 2026-12-30 \
  --out proposed.json
python3 tools/catalog.py validate --catalog proposed.json
```

Backfills must target existing identities. Community batches must have been independently primary-reviewed by the caller. The utility preserves original profiles and merges capability evidence and clearly identified discussion links; conflicting yes/no flags resolve to unknown rather than being silently selected. Review the generated report before replacing the catalog, then regenerate and test. To update the coverage document while retaining historical release figures, pass both `--sources-base SOURCES.md` and `--sources-out proposed-sources.md`.
