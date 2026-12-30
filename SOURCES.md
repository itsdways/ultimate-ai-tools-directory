# Sources, coverage and verification

**Review date: December 30, 2026.** This is a bounded, original directory, not a census of every AI tool on the internet.

## What the original V1 release covered

- 668 reviewed source records across 12 input research batches; 580 unique public resources after canonical deduplication (547 repository links, 29 sites, 4 documentation links).
- 297 detailed editorial profiles and 283 compact verified link-index entries, organized in 20 broad workflow categories. An incomplete field is explicitly marked unknown; an editorial profile is not an installed-product test.
- The [228-repository X article](https://x.com/everyonebpup/status/2137120456121409974) was a major discovery source. The research enumerated 228 distinct candidate repository slugs and directly confirmed 224 of those destinations; four checks were interrupted by transient incomplete reads. The four names — [Lenis](https://github.com/darkroomengineering/lenis), [BlenderWright](https://github.com/HoldMyBeer-gg/blenderwright), [TRELLIS.2](https://github.com/microsoft/TRELLIS.2), and [PyVista](https://github.com/pyvista/pyvista) — are included because independently reviewed batches confirmed their public primary destinations. All 228 candidate identities are represented: 227 exact canonical destinations and one independently verified redirect (OpenCut-app/OpenCut → [OpenCut-app/editor](https://github.com/OpenCut-app/editor)). The original article is credited on all 228 entries, not copied.
- A prior historical public-link inventory contained 723 candidates. This release includes only the reviewed selections, not the entire unverified candidate set. Additional previously collected public-reference research examined 120 public links including 61 X links, and identified 38 additional verified resources. These source sets overlap; counts are not added as unique users, tools, or creators.
- Additional independently selected primary-source research covers general software development, coding agents, local and cloud models, OCR, retrieval, creative production, animation, graphics, audio, editing and validation. The individual entry's `source_urls` and `verified_date` identify exact public evidence.

## Review method

1. Discover candidate names from public posts, discussions, official guidance and already-collected public reference links.
2. Independently check the authoritative repository or maintainer website before promoting an entry to the public catalog. Distinguish source verification from installation, performance, or visual quality tests.
3. Summarize a concrete workflow use case in original language. Record available setup, access, license and limitations; mark unreviewed detail as unknown. Public source code does not automatically mean free hosted usage, commercially licensed assets, or a license to reuse model weights.
4. Normalize GitHub repository URLs to a canonical owner/repository identity; reconcile overlapping records. Prefer verified detailed profiles over compact ones, retain source references and narrower search tags, and disclose unresolved metadata instead of inventing information.
5. Only `primary-verified` entries are accepted by public build validation. The compact tier confirms the destination, but leaves unreviewed detailed facts explicit. The larger unresolved discovery set is not published as a verified list.
6. The local generator validates declared metadata, URL syntax, canonical duplicate identities and generated-page consistency. It does not itself prove current URL reachability, identity, software safety, license rights, or suitability for any particular model.

## Discovery is not endorsement

Many existing directories do useful work, including [Awesome AI Tools](https://github.com/aliammari1/awesome-ai-tools), [eudk's AI tools directory](https://github.com/eudk/awesome-ai-tools) and [Skills Atlas](https://github.com/devohmycode/skills-atlas). The problem and practical differentiation are explained in [WHY.md](WHY.md), with editorial working settings in [MODEL-GUIDE.md](MODEL-GUIDE.md). This directory is not claiming to be the only or largest one.

Original creators retain their rights. No unlicensed code or assets, long third-party article text, private conversations, unpublished private repositories, account data, local device paths or personal information have been republished. Only public source links and original concise editorial notes belong here.

## Maintainability

The source JSON can be updated independently of the display. When a link moves, the license changes, or metadata becomes stale, cite the new primary source in a contribution. Use the repository's schema and merge tools to avoid duplicating links across workflows. Verify high-stakes claims and security-sensitive integrations separately.

## V2 community expansion and capability review

**Review date: 2026-12-30.** The original release and its coverage figures above are retained as historical context.

- Previous directory: 580 unique resources. This round reviewed 218 community-discovery records across 216 distinct targets. 216 new canonical resources were added; 0 targets overlapped the baseline, and 2 discovery records repeated a target within this batch.
- Current directory: **796 resources** (763 repositories, 29 sites, 4 documentation links; 513 detailed and 283 compact; 20 categories). 20 baseline profiles gained reviewed metadata or discovery references, including 20 capability backfills.
- 129 distinct community discovery destinations (129 exact evidence URLs) across 181 profiles. Known repeated links to the same discussion are counted once. Community mentions support discovery, not claims of popularity, approval, performance or capability.

### Community source coverage

| Community source | Distinct identified links |
| --- | ---: |
| DEV Community | 11 |
| GitHub community | 19 |
| Hacker News | 28 |
| Hugging Face community | 3 |
| Reddit | 18 |
| blenderartists\.org | 11 |
| community\.openai\.com | 5 |
| discourse\.threejs\.org | 9 |
| discuss\.huggingface\.co | 2 |
| discuss\.pixls\.us | 3 |
| discussions\.unity\.com | 4 |
| forum\.audacityteam\.org | 2 |
| forum\.godotengine\.org | 7 |
| forum\.obsidian\.md | 5 |
| forum\.shotcut\.org | 2 |

The reviewed discovery records contain 779 distinct exact source URLs, including primary verification and secondary context. Hugging Face ecosystem references account for 63 exact URLs across 41 reviewed canonical profiles: model cards, Spaces, blogs, documentation and forum threads. Only identified discussion/discovery URLs enter the community table; official documentation or a model card is not counted as a community endorsement.

### Reviewed research batches

Batch figures may overlap and are not added as unique resources.

| Research channel | Reviewed rows | Unique targets in batch | New relative to V1 |
| --- | ---: | ---: | ---: |
| Reddit | 38 | 38 | 38 |
| Hacker News &amp; DEV | 43 | 43 | 43 |
| Hugging Face | 41 | 41 | 41 |
| Creative specialist forums | 39 | 39 | 39 |
| GitHub discovery | 46 | 46 | 46 |
| OpenAI Community &amp; Obsidian forum | 11 | 11 | 11 |

### Evidence-based capability filters

Positive/negative statuses require a specific primary-source link and explanatory note; missing facts are unknown. A Reddit, Hacker News, DEV or other discussion may identify a tool, but it is not sufficient primary evidence of its features or cost. The local schema validates declarations, not remote truth. Claims have individual verification dates. No compatibility, installation, performance or licensing test is inferred merely from a public repository.

| Capability | Documented yes | Documented no | Unknown |
| --- | ---: | ---: | ---: |
| Free local use | 42 | 0 | 754 |
| Free hosted use | 3 | 1 | 792 |
| Offline use | 26 | 0 | 770 |
| Mac compatibility | 78 | 2 | 716 |
| Browser\-based | 40 | 0 | 756 |
| Codex workflow | 64 | 0 | 732 |

Free local and free hosted are distinct claims. Free local means the reviewed source explicitly establishes usable cost-free local operation (hardware, dependencies, weights and services can still cost); free hosted means an established usable free hosted tier or demo, not just a free trial. Hosted quotas, eligibility, features and prices can change: check the linked current terms before depending on them. Offline use may require initial installation/download. Mac and browser claims establish documented support, not a performance guarantee. Codex workflow means explicit documented integration or a verified Codex-specific workflow, not a general assumption that any CLI is supported.

Community discoveries were individually reviewed against primary destinations before inclusion. This is a bounded review, not exhaustive coverage of any forum or model ecosystem. Original creators retain rights, costs and terms. The next review should verify stale metadata rather than fill unknown fields with guesses.

## December 30 maintenance correction

Rechecked the original [CuePair](https://github.com/itsdways/cuepair#readme), [FrameStall](https://github.com/itsdways/framestall#readme) and [PDF Search Kit](https://github.com/itsdways/pdf-search-kit#readme) README instructions. Corrected setup guidance and added documented capability evidence: CuePair requires Node.js 20+ without package installation; FrameStall uses a local HTTP server and Node.js 20+ for CLI/tests; PDF Search Kit requires initial Python dependency installation, then works locally, including its optional browser checker. The 796-resource total is unchanged. Current documented positive counts are free local 45, free hosted 3, offline 29, Mac 78, browser 42 and Codex 64. The previous table is the V2 release snapshot. No new product performance claims were added.
