from __future__ import annotations

import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import catalog


def sample(**kw):
    row = {
        "name": "Test Resource",
        "url": "https://github.com/example/tool",
        "kind": "repo",
        "category": "Development",
        "tags": ["AI", "coding"],
        "use_case": "Build a local test.",
        "setup": "Read the docs.",
        "access_cost": "Unknown — verify before use",
        "license": "Unknown — verify before use",
        "model_effort": "Medium (suggested); High for integration.",
        "limitations": "Test output must be reviewed.",
        "source_urls": ["https://github.com/example/tool"],
        "verified_date": "2026-12-30",
        "execution": "local",
        "verification_level": "primary-verified",
    }
    return row | kw


class CatalogTests(unittest.TestCase):
    def test_seed_catalog(self):
        self.assertGreaterEqual(len(catalog.validate_entries(catalog.load_entries(catalog.CATALOG), require_primary=True)), 5)

    def test_github_canonical_and_duplicates(self):
        one = sample(url="https://GitHub.com/Example/Tool.git?utm_medium=x")
        two = sample(url="https://github.com/example/tool/tree/main")
        self.assertEqual(catalog.normalize_entry(one)["url"], "https://github.com/example/tool")
        self.assertEqual(catalog.canonical_key(two), "https://github.com/example/tool")
        with self.assertRaisesRegex(catalog.CatalogError, "Duplicate target"):
            catalog.validate_entries([one, two])

    def test_non_repo_urls(self):
        self.assertEqual(catalog.clean_url("https://www.example.com/blog/post#topic", "docs"),
                         "https://www.example.com/blog/post#topic")
        with self.assertRaisesRegex(catalog.CatalogError, "Not a GitHub"):
            catalog.clean_url("https://github.com/topics/ai", "repo")

    def test_url_rejects_bad_schemes_credentials(self):
        for url in ("javascript:alert(1)", "http://example.org", "https://a:b@example.org",
                    "https://example.org/hello world", "https://example.org/>", "https://localhost/x",
                    "https://example.org:invalid"):
            with self.subTest(url=url), self.assertRaises(catalog.CatalogError):
                catalog.clean_url(url)

    def test_enum_and_required_fields(self):
        for kw in ({"name":""}, {"kind":"article"}, {"source_urls":[]},
                   {"tags":"not-an-array"}, {"verified_date":"2026-99-99"},
                   {"verified_date":"20261230"}, {"execution":"cloudy"}, {"unknown":True}):
            with self.subTest(kw=kw), self.assertRaises(catalog.CatalogError):
                catalog.normalize_entry(sample(**kw))

    def test_candidates_not_publishable(self):
        e = sample(verification_level="source-listed")
        self.assertEqual(catalog.validate_entries([e])[0]["verification_level"], "source-listed")
        with self.assertRaisesRegex(catalog.CatalogError, "primary-verified"):
            catalog.validate_entries([e], require_primary=True)

    def test_missing_optional_fields_defaults(self):
        e=sample()
        e.pop("execution")
        e.pop("verification_level")
        result=catalog.normalize_entry(e)
        self.assertEqual(result["execution"], "unknown")
        self.assertEqual(result["verification_level"], "needs-review")

    def test_merge_preference_and_conflicts(self):
        left=sample(name="Unconfirmed",verification_level="source-listed",tags=["secondary"])
        right=sample(name="Confirmed",tags=["primary"],source_urls=["https://github.com/example/tool/releases"])
        result, conflicts = catalog.merge_entries([left],[right],require_primary=True)
        self.assertEqual(len(result),1)
        self.assertEqual(result[0]["name"],"Confirmed")
        self.assertEqual(result[0]["verification_level"],"primary-verified")
        self.assertEqual(set(result[0]["tags"]),{"primary","secondary"})
        self.assertEqual(len(result[0]["source_urls"]),2)
        self.assertEqual(len(conflicts),1)

    def test_merge_equal_level_retains_first(self):
        result, conflicts=catalog.merge_entries([sample(name="First")],[sample(name="Second")],require_primary=True)
        self.assertEqual(result[0]["name"],"First")
        self.assertTrue(conflicts)

    def test_escape_markdown_and_embedded_json(self):
        malicious=sample(name="Bad | [title](javascript:evil)",use_case="</script><img src=x onerror=alert(1)>")
        entry=catalog.normalize_entry(malicious)
        md=catalog.readme([entry])
        self.assertIn(r"Bad \|",md)
        self.assertNotIn("<img",md)
        html_out=catalog.offline_html([entry])
        # The content remains plain data and does not terminate the script element.
        payload=html_out.split('<script type="application/json" id="catalog-data">')[1].split('</script>')[0]
        self.assertNotIn("<",payload)
        self.assertEqual(json.loads(payload)[0]["use_case"],entry["use_case"])

    def test_build_check_and_determinism(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            self.assertEqual(catalog.main(["build","--out-dir",str(out)]),0)
            orig=(out/"index.html").read_bytes()
            self.assertEqual(catalog.main(["check","--out-dir",str(out)]),0)
            self.assertEqual(catalog.main(["build","--out-dir",str(out)]),0)
            self.assertEqual((out/"index.html").read_bytes(),orig)
            (out/"README.md").write_text("Modified",encoding="utf-8")
            self.assertEqual(catalog.main(["check","--out-dir",str(out)]),2)

    def test_merge_cli_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"input.json"
            out=Path(tmp)/"out.json"
            src.write_text(json.dumps([sample()]),encoding="utf-8")
            self.assertEqual(catalog.main(["merge",str(src),"--out",str(out)]),0)
            self.assertEqual(catalog.main(["merge",str(src),"--out",str(out)]),2)
            self.assertEqual(len(json.loads(out.read_text())),1)

    def test_prepare_aliases_unknown_fields_and_verification(self):
        raw={"resources":[{"title":"Alpha","github":"org/repo","role":"Build alpha",
                           "source":"https://example.com/source"}]}
        a=catalog.prepare_entries(raw,verified_date="2026-12-30")[0]
        self.assertEqual(a["url"],"https://github.com/org/repo")
        self.assertEqual(a["verification_level"],"needs-review")
        self.assertEqual(a["license"],catalog.UNKNOWN)
        self.assertEqual(a["use_case"],"Build alpha")
        self.assertIn("https://example.com/source",a["source_urls"])
        b=catalog.prepare_entries(raw,verified_date="2026-12-30",default_detail="link-index",assume_primary=True)[0]
        self.assertEqual(b["detail_level"],"link-index")
        self.assertEqual(b["verification_level"],"primary-verified")
        with self.assertRaisesRegex(catalog.CatalogError,"missing checked date"):
            catalog.prepare_entries(raw)

    def test_detail_precedence_and_compact_catalog(self):
        compact=sample(detail_level="link-index",name="Compact")
        full=sample(detail_level="detailed",name="Full")
        merged,_=catalog.merge_entries([compact],[full],require_primary=True)
        self.assertEqual(merged[0]["name"],"Full")
        output=catalog.catalog_markdown([catalog.normalize_entry(compact)])
        self.assertIn("Compact verified link index",output)
        self.assertNotIn("**Setup:**",output)
        self.assertIn("1 compact verified link-index",catalog.readme([catalog.normalize_entry(compact)]))

    def test_catalog_sorts(self):
        rows=[sample(name="Z",url="https://github.com/example/z",category="Z"),
              sample(name="B",url="https://github.com/example/b",category="A"),
              sample(name="A",url="https://github.com/example/a",category="A")]
        self.assertEqual([r["name"] for r in catalog.sort_entries(rows)],["A","B","Z"])


if __name__=="__main__":
    unittest.main()
