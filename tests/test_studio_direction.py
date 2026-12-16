"""Exercise specialist coverage and creative alternatives with synthetic records."""
from pathlib import Path

from test_project_tools import ProjectCase, tiny_png
import vn_checks


class DirectionTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.release_fixture()

    def errors(self, stage):
        return "\n".join(vn_checks.gate(self.root, stage)["errors"])

    def test_roles_due_in_waves_and_local_work_is_explicit(self):
        tasks = self.get("state/tasks.json")
        by_role = {t["skill"]: t for t in tasks["tasks"]}
        by_role["vn-design-interface"]["status"] = "blocked"
        by_role["vn-deliver-game"]["status"] = "todo"
        by_role["vn-design-characters"]["execution"] = "subagent"
        self.put("state/tasks.json", tasks)
        self.assertEqual(self.errors("analysis"), "")
        errors = self.errors("direction")
        self.assertIn("vn-design-interface", errors)
        self.assertNotIn("vn-deliver-game", errors)
        result = vn_checks.validate(self.root)["specialists"]
        self.assertEqual(result["vn-design-characters"]["handoffs"][0]["execution"], "subagent")
        self.assertEqual(result["vn-design-interface"]["open"][0]["status"], "blocked")
        by_role["vn-design-interface"]["status"] = "done"
        self.put("state/tasks.json", tasks)
        self.assertEqual(self.errors("production"), "")
        self.assertIn("vn-deliver-game", self.errors("release"))
        del tasks["local_reason"]
        self.put("state/tasks.json", tasks)
        self.assertIn("local_reason", self.errors("direction"))

    def test_new_direction_files_and_review_dependencies(self):
        visual = self.review("visual")
        source = self.review("source")
        for name in ("interface-design", "character-performance", "visual-direction"):
            with self.subTest(name=name):
                path = self.root / f"direction/{name}.md"
                old = path.read_bytes()
                path.unlink()
                self.assertIn(path.name, self.errors("direction"))
                self.put(f"direction/{name}.md", "A changed artistic decision")
                self.assertFalse(vn_checks.review_status(self.root, visual)[0])
                self.assertTrue(vn_checks.review_status(self.root, source)[0])
                path.write_bytes(old)

    def test_scaffold_label_cannot_substitute_for_ui_but_separate_overrides_work(self):
        template = Path(__file__).resolve().parents[1] / "skills/vn-build-game/assets/reading_ui.rpy"
        self.put("game/reading_ui.rpy", template.read_bytes())
        self.assertIn("unchanged engineering UI", self.errors("slice"))
        self.put("game/reading_ui.rpy", b"# Renamed theme\n" + template.read_bytes())
        self.assertIn("unchanged engineering UI", self.errors("slice"))
        self.put("game/custom.rpy", "style custom_text:\n    size 40\n")
        self.project(ui_sources=["game/reading_ui.rpy", "game/custom.rpy"])
        self.assertEqual(vn_checks.interface_errors(self.root, self.get("project.json")), [])
        for bad in ([], ["game/missing.rpy"], ["../external.rpy"], ["."], [None]):
            self.project(ui_sources=bad)
            self.assertTrue(vn_checks.interface_errors(self.root, self.get("project.json")))

    def test_prose_only_visual_review_does_not_satisfy_slice(self):
        for path in (self.root / "qa/reviews").glob("*.json"):
            review = self.get(path.relative_to(self.root))
            if review["kind"] == "visual":
                review["evidence_paths"] = [p for p in review["evidence_paths"] if p.endswith(".md")]
                self.put(path.relative_to(self.root), review)
        self.assertIn("current visual review", self.errors("slice"))
        self.review("visual", scope="slice")
        self.assertEqual(self.errors("slice"), "")
        self.assertIn("current visual review", self.errors("production"))

    def test_no_cast_and_unseen_or_incidental_people_need_no_sprites(self):
        self.assertEqual(self.errors("release"), "")
        self.assertEqual(self.get("assets/registry.json")["assets"], [])
        data = self.get("script/scenes.json")
        data["characters"] = [{"id": "c_one", "name": "Witness"}]
        self.put("script/scenes.json", data)
        self.assertIn("portrayal_reason", self.errors("script"))
        for mode in ("unseen", "incidental"):
            data["characters"][0].update(portrayal=mode, portrayal_reason="Fixture viewpoint.")
            self.put("script/scenes.json", data)
            self.assert_valid(release=True)

    def test_cg_only_needs_identity_study_but_no_runtime_portrait(self):
        data = self.get("script/scenes.json")
        actor = {"id": "c_visitor", "name": "Visitor", "portrayal": "illustrated",
                 "portrayal_reason": "Recurring hands in subjective views.", "master_asset": "study"}
        data["characters"] = [actor]
        self.put("script/scenes.json", data)
        self.asset("study")
        registry = self.get("assets/registry.json")
        study = registry["assets"][0]
        study["kind"] = "cg"
        self.put("assets/registry.json", registry)
        self.assertIn("master_asset", self.errors("production"))
        study["kind"] = "other"
        self.put("assets/registry.json", registry)
        self.assert_valid(release=True)
        actor.update(portrayal="reusable", sprite_assets=["study"])
        self.put("script/scenes.json", data)
        self.assert_invalid("sprite_assets", release=True)
        study["kind"] = "sprite"
        self.put("assets/registry.json", registry)
        self.assert_valid(release=True)
        self.put(study["path"], tiny_png(red=42))
        self.assert_invalid("hash", release=True)
