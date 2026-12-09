"""Regression checks for the observed shortcuts, without aesthetic quotas.

All positive acceptance records in these unit tests are explicit metadata
fixtures. Real SDK integration is performed separately by engine_smoke.py.
"""
from __future__ import annotations

import argparse
import copy
from pathlib import Path
import sys

from test_project_tools import ProjectCase, REVIEW_KINDS
import vn_checks
import vn_engine
import vn_io
import vn_project


class EditorialAcceptanceTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.valid_project()

    def errors(self):
        return vn_checks.editorial_errors(
            self.root, {u["id"]: u for u in vn_io.read_units(self.root)},
            {s["id"]: s for s in self.get("script/scenes.json")["scenes"]},
            self.get("project.json"))

    def anomaly(self, **changes):
        result = {"id": "e_key", "unit_ids": ["u000002"], "excerpt": "key",
                  "issue": "Test a specifically identified possible wording issue.",
                  "decision": "retain", "rationale": "The key is an intentional concrete object in this original fixture; no correction is justified.",
                  "evidence_paths": ["source/notes/full.md"]}
        result.update(changes)
        return result

    def test_missing_old_editorial_record_gets_actionable_migration_at_script_gate(self):
        (self.root / "source/editorial-review.json").unlink()
        errors = "\n".join(vn_checks.gate(self.root, "script")["errors"])
        self.assertIn("migrate an older project", errors)
        self.assertIn("byte comparison", errors)
        self.assertFalse((self.root / "source/editorial-review.json").exists())

    def test_unresolved_anomaly_blocks_but_evidenced_faithful_retention_passes(self):
        self.editorial([self.anomaly(decision="unresolved")])
        self.assertIn("unresolved suspect text", "\n".join(self.errors()))
        self.editorial([self.anomaly()])
        self.assertEqual(self.errors(), [])
        self.editorial([self.anomaly(rationale="")])
        self.assertIn("specific rationale", "\n".join(self.errors()))

    def test_planned_correction_does_not_pass_as_implemented_and_original_stays_immutable(self):
        original = (self.root / "source/units.jsonl").read_bytes()
        self.editorial([self.anomaly(decision="correct", replacement_text="coin",
                                     scene_ids=["s_opening"], beat_ids=["b_departure"])])
        self.assertIn("not present", "\n".join(self.errors()))
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"][1]["text"] = "I left the coin on the stair."
        self.put("script/scenes.json", script)
        self.assertEqual(self.errors(), [])
        self.assertEqual((self.root / "source/units.jsonl").read_bytes(), original)

    def test_annotation_requires_actual_wording_and_mapped_implementation(self):
        self.editorial([self.anomaly(decision="annotate", annotation_text="The edition reads key.", scene_ids=["missing"])])
        self.assertIn("implemented scene_ids", "\n".join(self.errors()))
        self.editorial([self.anomaly(decision="annotate", annotation_text="The edition reads key.", scene_ids=["s_opening"])])
        self.assertIn("not present", "\n".join(self.errors()))
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].append({"id": "b_editor_note", "type": "say", "text": "The edition reads key."})
        self.put("script/scenes.json", script)
        self.assertEqual(self.errors(), [])

    def test_editorial_record_cannot_hide_unread_stale_or_untracked_evidence(self):
        record = self.editorial()
        for changes, fragment in [
            ({"reviewed_unit_ids": ["u000001"]}, "every current source unit"),
            ({"source_units_sha256": "0" * 64}, "older source"),
            ({"findings_path": "qa/editorial.md"}, "beneath source/"),
        ]:
            with self.subTest(changes=changes):
                self.put("source/editorial-review.json", {**record, **changes})
                self.assertIn(fragment, "\n".join(self.errors()))

    def test_native_correction_uses_real_mapped_source_without_forcing_scene_json_authority(self):
        self.put("native/story.rpy", 'label start:\n    "I left the coin on the stair."\n    return\n')
        self.project(authoring_mode="renpy-native", native_scene_map={"s_opening": "native/story.rpy"})
        self.editorial([self.anomaly(decision="correct", replacement_text="coin", scene_ids=["s_opening"])])
        self.assertEqual(self.errors(), [])
        self.assert_valid()

    def test_unrelated_scene_or_nonrendered_metadata_cannot_resolve_a_correction(self):
        anomaly = self.anomaly(decision="correct", replacement_text="coin", scene_ids=["s_opening"], beat_ids=["b_metadata"])
        self.editorial([anomaly])
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].append({"id": "b_metadata", "type": "pause", "seconds": 1, "text": "coin"})
        self.put("script/scenes.json", script)
        self.assertIn("not present", "\n".join(self.errors()))
        self.assert_valid()  # The extra metadata is legal, but is never displayed.
        script["scenes"][0]["source_units"] = ["u000002"]
        other = self.scene("s_other", [{"id": "b_other", "type": "say", "text": "coin"}], ending=True)
        other["source_units"] = ["u000001"]
        script["scenes"].append(other)
        self.put("script/scenes.json", script)
        anomaly.update(scene_ids=["s_opening", "s_other"], beat_ids=["b_other"])
        self.editorial([anomaly])
        self.assertIn("every implemented scene", "\n".join(self.errors()))
        self.assertIn("not present", "\n".join(self.errors()))


class ObservationMethodTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.valid_project()

    def test_waveform_only_cannot_pass_audio_and_unobserved_sound_remains_unverified(self):
        self.project(required_audio=True, audio_mode="sound")
        with self.assertRaisesRegex(vn_io.ProjectError, "audio_listening"):
            self.review("audio", methods=["waveform_analysis", "automated_check"])
        review = self.review("audio", reviewer_type="tool", result="unverified",
                             methods=["waveform_analysis"], observed=[])
        self.assertEqual(review["observations"], [])
        self.assertFalse(vn_checks.review_status(self.root, review)[0])
        with self.assertRaisesRegex(vn_io.ProjectError, "audio_listening"):
            self.review("audio", methods=["silent_experience_inspection"])

    def test_silence_and_text_only_visual_design_are_valid_when_actually_inspected(self):
        quiet = self.review("audio", methods=["silent_experience_inspection"])
        text = self.review("visual", methods=["visual_inspection"])
        self.assertTrue(vn_checks.review_status(self.root, quiet)[0])
        self.assertTrue(vn_checks.review_status(self.root, text)[0])
        self.assertEqual(self.get("assets/registry.json")["assets"], [])

    def test_tool_comparison_is_valid_but_tool_only_editorial_perception_is_not(self):
        compared = self.review("source", reviewer_type="tool", methods=["source_comparison"])
        self.assertTrue(vn_checks.review_status(self.root, compared)[0])
        with self.assertRaisesRegex(vn_io.ProjectError, "tool-only measurement"):
            self.review("literary", reviewer_type="tool", methods=["editorial_reading"])
        with self.assertRaisesRegex(vn_io.ProjectError, "tool-only measurement"):
            self.review("visual", reviewer_type="tool", methods=["visual_inspection"])

    def test_empty_and_legacy_pass_metadata_do_not_create_observation(self):
        with self.assertRaisesRegex(vn_io.ProjectError, "actual observations"):
            self.review("visual", observed=[])
        old = self.review("visual")
        old.pop("methods")
        valid, reason = vn_checks.review_status(self.root, old)
        self.assertFalse(valid)
        self.assertIn("not automatically upgraded", reason)
        unverified = self.review("audio", result="unverified", methods=[], observed=[])
        self.assertFalse(vn_checks.review_status(self.root, unverified)[0])

    def test_automated_traversal_cannot_replace_continuous_review_or_core_interaction_test(self):
        with self.assertRaisesRegex(vn_io.ProjectError, "continuous_playthrough"):
            self.review("playthrough", methods=["automated_check", "runtime_interaction"])
        with self.assertRaisesRegex(vn_io.ProjectError, "core_interaction_testing"):
            self.review("runtime", methods=["runtime_interaction"])

    def test_native_sound_contradictions_are_detected_without_treating_comments_as_audio(self):
        for source in [
            'play ambience "audio/wind.ogg"\n',
            'define config.main_menu_music = "audio/title.ogg"\n',
            'screen test:\n    textbutton "Sound" action Play("sound", "audio/click.ogg")\n',
            'voice "audio/line.ogg"\n',
            'init python:\n    renpy.music.play("audio/wind.ogg")\n',
        ]:
            with self.subTest(source=source):
                self.put("game/native.rpy", source)
                self.assertTrue(vn_checks.project_uses_audio(self.root))
                with self.assertRaisesRegex(vn_io.ProjectError, "conflicts"):
                    self.review("audio", methods=["silent_experience_inspection"])
        self.put("game/native.rpy", '# A comment mentioning renpy.music.play("x")\n'
                 'define config.main_menu_music = None\n'
                 'label start:\n    "Quoted prose mentions renpy.music.play and Play( but produces no sound."\n    return\n')
        self.assertFalse(vn_checks.project_uses_audio(self.root))
        self.assertTrue(vn_checks.review_status(self.root, self.review("audio"))[0])

    def test_undeclared_audio_mode_does_not_automatically_become_intentional_silence(self):
        self.project(audio_mode=None)
        with self.assertRaisesRegex(vn_io.ProjectError, "audio_mode is undeclared"):
            self.review("audio", methods=["silent_experience_inspection"])
        self.assertFalse(vn_checks.review_status(self.root, self.review("audio", result="unverified", methods=[], observed=[]))[0])

    def test_audio_mode_change_invalidates_previous_audio_observation(self):
        review = self.review("audio", methods=["silent_experience_inspection", "audio_listening"])
        self.assertTrue(vn_checks.review_status(self.root, review)[0])
        self.project(audio_mode="sound")
        valid, reason = vn_checks.review_status(self.root, review)
        self.assertFalse(valid)
        self.assertIn("inputs changed", reason)


class EngineAcceptanceTests(ProjectCase):
    def test_other_engine_is_rejected_without_adapter_escape_clause(self):
        self.valid_project()
        self.project(engine="html")
        errors = "\n".join(self.assert_invalid()["errors"])
        self.assertIn("Ren'Py is mandatory", errors)
        self.assertNotIn("requires a project-specific adapter", errors)

    def test_successful_arbitrary_command_and_mock_name_cannot_certify_engine(self):
        self.release_fixture()
        for path in (self.root / "qa/tool-runs").glob("run_fixture_*.json"):
            path.unlink()
        run = self.run_command("print('RenPy success is only a label')", kind="playtest")
        self.assertTrue(run["ok"])
        result = vn_checks.gate(self.root, "release")
        self.assertFalse(result["ok"])
        self.assertIn("--renpy-sdk", "\n".join(result["errors"]))
        fake = self.temp / "same-name-only"
        fake.mkdir()
        (fake / "renpy.sh").write_text("#!/bin/sh\necho 8.6.2.26112614\n")
        with self.assertRaisesRegex(vn_io.ProjectError, "Incomplete Ren'Py SDK"):
            vn_project.record_run(argparse.Namespace(
                project=self.root, label="Rejected name-only stub", kind="playtest", timeout=1,
                command=[str(fake / "renpy.sh"), str(self.root)], renpy_sdk=fake,
                engine_provenance="direction/engine-provenance.json"))

    def test_command_purpose_cannot_relabel_version_or_lint_as_playtest_or_build(self):
        sdk = self.temp / "sdk-path-for-parser-only"
        launcher = str(sdk / "renpy.sh")
        for args, kind in [([str(self.root), "lint"], "playtest"),
                           ([str(self.root), "--version"], "playtest"),
                           ([str(self.root), "test", "--help"], "playtest"),
                           ([str(self.root), "test", "--list"], "playtest"),
                           ([str(self.root), "lint"], "build"),
                           ([str(sdk / "launcher"), "distribute", str(self.root), "--help"], "build"),
                           ([str(sdk / "launcher"), "web_build", str(self.root), "-h"], "build"),
                           ([str(sdk / "launcher"), "distribute", str(self.temp / "other")], "build")]:
            with self.subTest(args=args, kind=kind):
                self.assertIsNotNone(vn_engine.command_purpose_error([launcher, *args], 0, sdk, self.root, kind))
        for build in ("distribute", "web_build"):
            self.assertIsNone(vn_engine.command_purpose_error(
                [launcher, str(sdk / "launcher"), build, str(self.root)], 0, sdk, self.root, "build"))

    def test_no_rpy_source_version_mismatch_or_missing_observation_blocks_delivery(self):
        run = self.release_fixture()
        record_path = f"qa/tool-runs/{run['id']}.json"
        changed = copy.deepcopy(run)
        changed["engine"]["version"] = "8.5.0"
        self.put(record_path, changed)
        self.assertFalse(vn_checks.gate(self.root, "release")["ok"])
        self.put(record_path, run)
        for path in (self.root / "game").glob("*.rpy"):
            path.unlink()
        self.assertIn(".rpy source", "\n".join(vn_checks.gate(self.root, "release")["errors"]))
        self.assertFalse(self.freeze()["ok"])

    def test_web_receipt_policy_allows_package_and_rejects_bare_html(self):
        self.release_fixture()
        self.project(targets=["web"])
        for kind in REVIEW_KINDS:
            self.review(kind)
        self.synthetic_engine_receipts(build_command="web_build")
        self.assertTrue(vn_checks.gate(self.root, "release")["ok"])
        self.put("release/index.html", "<html>Not the full Web runtime</html>")
        with self.assertRaisesRegex(vn_io.ProjectError, "complete Ren'Py distribution"):
            vn_project.freeze(argparse.Namespace(project=self.root, package=["release/index.html"]))
        result = self.freeze()
        self.assertTrue(result["ok"])
        self.assertEqual(result["delivery_status"], "reviewed_candidate")

    def test_empty_or_skipped_test_runs_never_qualify_even_with_zero_exit(self):
        run = self.release_fixture()
        for log in [
            "[rpytest] Test cases : 0 | 0 passed | 0 skipped\n[rpytest] Status: SKIPPED\n",
            "[rpytest] Test cases : 2 | 0 passed | 2 skipped\n[rpytest] Status: SKIPPED\n",
            "[rpytest] Test cases : 1 | 0 passed | 1 failed\n[rpytest] Status: FAILED\n",
            "A command exited successfully without a real test report.\n",
        ]:
            with self.subTest(log=log):
                self.put(run["log_path"], log)
                run["log_sha256"] = vn_io.file_hash(self.root / run["log_path"])
                self.put(f"qa/tool-runs/{run['id']}.json", run)
                self.assertIsNotNone(vn_engine.execution_error(self.root, self.get("project.json"), run, vn_io.inventory(self.root)))
                self.assertFalse(vn_checks.gate(self.root, "release")["ok"])
        self.synthetic_engine_receipts()
        self.assertTrue(vn_checks.gate(self.root, "release")["ok"])

    def test_first_runnable_candidate_cannot_freeze_without_substantive_reviews(self):
        self.release_fixture()
        for path in (self.root / "qa/reviews").glob("*.json"):
            if self.get(path.relative_to(self.root).as_posix())["kind"] in {"literary", "visual", "audio", "playthrough"}:
                path.unlink()
        result = self.freeze()
        self.assertFalse(result["ok"])
        self.assertFalse((self.root / "release/manifest.json").exists())
        for kind in ("literary", "visual", "audio", "playthrough"):
            self.assertIn(kind + " review", "\n".join(result["errors"]))
