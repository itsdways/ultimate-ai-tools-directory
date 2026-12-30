from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import catalog
import community_update as community

def row(url="https://github.com/example/test",**kwargs):
    return catalog.normalize_entry({
        "name":"A tool","url":url,"kind":"repo","category":"Testing & performance",
        "tags":["test"],"use_case":"Original profile use case.","setup":"Read source.",
        "access_cost":"Free local code (not runtime verification).","license":"MIT",
        "model_effort":"Medium","limitations":"Unverified installation.",
        "source_urls":[url],"verified_date":"2026-12-30","verification_level":"primary-verified",
        "execution":"local","detail_level":"detailed",
        **kwargs,
    })

def claim(status="yes",url="https://example.org/docs",note="Primary docs explicitly describe the capability."):
    return {"status":status,"note":note,"evidence_urls":[url]}

class CommunityTests(unittest.TestCase):
    def test_existing_fields_do_not_imply_positive(self):
        r=row()
        for k in catalog.CAPABILITY_LABELS:
            self.assertEqual(catalog.capability_status(r,k),"unknown")
        self.assertNotIn("capabilities",r)

    def test_positive_requires_primary_evidence_and_note(self):
        for invalid in (
            {"status":"yes","note":"Explicit.","evidence_urls":[]},
            {"status":"yes","evidence_urls":["https://example.org/docs"]},
            {"status":"yes","note":"A forum says so.","evidence_urls":["https://www.reddit.com/r/test/comments/1/example/"]},
            {"status":True,"note":"checked","evidence_urls":["https://example.org"]},
        ):
            with self.subTest(invalid=invalid),self.assertRaises(catalog.CatalogError):
                row(capabilities={"offline":invalid})
        r=row(capabilities={"offline":claim()})
        self.assertEqual(catalog.capability_status(r,"offline"),"yes")
        self.assertEqual(r["capabilities"]["offline"]["verified_date"],"2026-12-30")

    def test_free_local_hosted_distinct(self):
        r=row(capabilities={"free_local":claim()})
        self.assertEqual(catalog.capability_status(r,"free_local"),"yes")
        self.assertEqual(catalog.capability_status(r,"free_hosted"),"unknown")

    def test_no_requires_evidence_conflict_is_unknown(self):
        a=row(capabilities={"mac_compatible":claim("yes")})
        b=row(capabilities={"mac_compatible":claim("no","https://example.org/another","Other primary source says the opposite.")})
        merged=catalog.merge_capabilities(a["capabilities"],b["capabilities"])
        self.assertEqual(merged["mac_compatible"]["status"],"unknown")
        self.assertEqual(len(merged["mac_compatible"]["evidence_urls"]),2)
        again=catalog.merge_capabilities(merged,a["capabilities"])
        self.assertEqual(again["mac_compatible"]["status"],"unknown")

    def test_community_discovery_not_primary_automatic(self):
        self.assertTrue(community.discovery_url("https://reddit.com/r/foo/comments/123/bar"))
        self.assertFalse(community.discovery_url("https://huggingface.co/blog/announcement"))
        self.assertFalse(community.discovery_url("https://github.com/example/tool"))
        issue="https://github.com/example/tool/issues/1"
        self.assertTrue(community.discovery_url(issue))
        self.assertTrue(community.discovery_url(issue,(issue,)))
        for url in ["https://blenderartists.org/t/addon/123","https://community.openai.com/t/topic/1","https://discussions.unity.com/t/topic/2","https://discuss.pixls.us/t/topic/3","https://discuss.huggingface.co/t/topic/4","https://forum.obsidian.md/t/topic/5"]:
            self.assertTrue(community.discovery_url(url))
            with self.assertRaises(catalog.CatalogError):
                row(capabilities={"offline":claim("yes",url)})
        mixed=claim();mixed["evidence_urls"].append(issue)
        self.assertEqual(catalog.capability_status(row(capabilities={"offline":mixed}),"offline"),"yes")

    def test_enrich_baseline_preserves_narrative_date_and_no_new_identities(self):
        base=row()
        enriched=row(use_case="Do not replace original text.",verified_date="2026-12-31",capabilities={"offline":claim()},community_sources=["https://news.ycombinator.com/item?id=123"])
        rows,summary=community.combine([base],[enriched],[])
        self.assertEqual(summary["final_count"],1)
        self.assertEqual(summary["new_unique_resources"],0)
        self.assertEqual(summary["backfill_profiles_enriched"],1)
        self.assertEqual(rows[0]["use_case"],base["use_case"])
        self.assertEqual(rows[0]["verified_date"],base["verified_date"])
        self.assertEqual(catalog.capability_status(rows[0],"offline"),"yes")
        self.assertEqual(summary["community_domains"],{"Hacker News":1})

    def test_new_duplicate_identity_and_source_union(self):
        a=row("https://github.com/example/new",capabilities={"browser_based":claim()})
        b=row("https://GitHub.com/Example/New.git",community_sources=["https://dev.to/foo/bar"])
        rows,summary=community.combine([row()],[],[a,b])
        self.assertEqual(summary["final_count"],2)
        self.assertEqual(summary["new_unique_resources"],1)
        self.assertEqual(summary["duplicate_input_targets"],1)
        new=next(x for x in rows if x["url"].endswith("/new"))
        self.assertEqual(catalog.capability_status(new,"browser_based"),"yes")
        self.assertEqual(new["community_sources"],["https://dev.to/foo/bar"])

    def test_backfill_must_not_add_new_identity(self):
        with self.assertRaises(catalog.CatalogError):
            community.combine([row()],[row("https://github.com/example/unexpected")],[])

    def test_duplicate_discussion_identity(self):
        self.assertEqual(community.community_identity("https://www.reddit.com/r/test/comments/abc123/name/"),community.community_identity("https://redd.it/abc123"))
        self.assertEqual(community.community_identity("https://forum.obsidian.md/t/a-topic/12/3"),community.community_identity("https://forum.obsidian.md/t/another-slug/12"))
        self.assertEqual(community.community_identity("https://news.ycombinator.com/item?id=12&foo=1"),community.community_identity("https://news.ycombinator.com/item?id=12"))
    def test_generated_source_summary_preserves_v1(self):
        _,summary=community.combine([row()],[],[row("https://github.com/example/new")])
        text=community.generate_sources("# Old\n\n## What this release covers\n\nOne original resource.\n",summary,"2026-12-30")
        self.assertIn("One original resource.",text)
        self.assertIn("original V1 release",text)
        self.assertIn("1 new canonical resources",text)
        self.assertIn("**2 resources**",text)

if __name__=="__main__":unittest.main()
