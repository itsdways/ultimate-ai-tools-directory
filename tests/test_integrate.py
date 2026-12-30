from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
import catalog
import integrate

def record(**kw):
    return {"name":"Test","url":"https://github.com/example/test","category":"Browser game graphics",
            "kind":"repo","description":"Original reviewed workflow note",
            "cost_access":"Free local code", "license":"MIT", "effort":"Medium",
            "source":"https://github.com/example/test","verified_date":"2026-12-30"} | kw

class IntegrationTests(unittest.TestCase):
    def test_categories_preserve_original_tag(self):
        r=integrate.enrich_raw(record(),default_detail="detailed",verified_date="2026-12-30")
        self.assertEqual(r["category"],"Games, shaders & graphics")
        self.assertIn("Browser game graphics",r["tags"])
        self.assertEqual(r["verification_level"],"primary-verified")

    def test_fit_and_source_attribution(self):
        r=integrate.enrich_raw(record(fit="Check the real renderer.",discovery_source="https://example.org/guide"),default_detail="link-index",verified_date="2026-12-30")
        self.assertEqual(r["limitations"],"Check the real renderer.")
        self.assertEqual(r["detail_level"],"link-index")
        self.assertIn("https://example.org/guide",r["source_urls"])

    def test_unknowns_fill_only_from_verified_profile(self):
        a=integrate.enrich_raw(record(license="Unknown — verify before use"),default_detail="detailed",verified_date="2026-12-30")
        b=integrate.enrich_raw(record(license="MIT",url="https://github.com/Example/Test.git"),default_detail="link-index",verified_date="2026-12-30")
        out,_=integrate.reconcile([a,b])
        self.assertEqual(len(out),1)
        self.assertEqual(out[0]["license"],"MIT")
        self.assertEqual(out[0]["detail_level"],"detailed")

    def test_private_unrecognized_fields_not_published(self):
        r=integrate.enrich_raw(record(github_description="Raw copied description",private_note="DO NOT INCLUDE"),default_detail="detailed",verified_date="2026-12-30")
        self.assertNotIn("private_note",r)
        self.assertNotIn("github_description",r)
        # Description field is explicitly the curated agent-use-case alias in generic adapter, not raw github_description.
        self.assertNotEqual(r["use_case"],"Raw copied description")

if __name__=="__main__":
    unittest.main()
