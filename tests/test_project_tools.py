"""Independent contract tests for the local project tools.

Run from the plugin root with:
    python -m unittest discover -s tests -v

Every project and source is a tiny original fixture in a temporary directory.
Recorded Python commands test generic execution receipts, never engine gates.
Explicitly synthetic engine-receipt, review, and package fixtures exercise
bookkeeping; no fake engine is executed. These are not artistic, human, engine,
or distribution certifications. No service or media-generation tools are used.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile
import zlib


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = PLUGIN_ROOT / "skills" / "vn-direct-project" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import vn_checks
import vn_io
import vn_project
import vn_renpy
import vn_engine


SOURCE = "The cellar bell sounded once.\n\nI left the key on the stair.\n"
REVIEW_KINDS = (
    "source", "design", "literary", "visual", "audio", "accessibility",
    "runtime", "playthrough", "release",
)
GATE_ARTIFACTS = (
    "direction/source-analysis.md", "direction/characters.md",
    "source/extraction-review.md", "direction/creative-direction.md",
    "direction/experience-design.md", "direction/production-plan.md",
    "direction/character-performance.md", "direction/visual-direction.md",
    "direction/interface-design.md", "direction/style-validation.md",
    "direction/slice-plan.md", "direction/save-compatibility.md",
    "release/README.md",
)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def tiny_png(red=10):
    """Create one original RGB pixel without an imaging dependency."""
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes([0, red, 20, 30])))
            + chunk(b"IEND", b""))


class ProjectCase(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="nvs-contract-")
        self.addCleanup(temporary.cleanup)
        self.temp = Path(temporary.name)
        self.root = self.temp / "project"
        vn_project.init_project(argparse.Namespace(
            project=self.root, id="cellar-bell", title="The Cellar Bell",
            language="en"))

    def put(self, relative, value):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(value, bytes):
            path.write_bytes(value)
        elif isinstance(value, str):
            path.write_text(value, encoding="utf-8")
        else:
            path.write_text(json.dumps(value, ensure_ascii=False, indent=2)
                            + "\n", encoding="utf-8")
        return path

    def get(self, relative):
        return json.loads((self.root / relative).read_text(encoding="utf-8"))

    def project(self, **changes):
        value = self.get("project.json")
        value.update(changes)
        self.put("project.json", value)
        return value

    def imported(self, text=SOURCE, name="original.txt"):
        source = self.temp / name
        if isinstance(text, bytes):
            source.write_bytes(text)
        else:
            source.write_text(text, encoding="utf-8")
        result = vn_project.import_source(argparse.Namespace(
            project=self.root, source=source, encoding="utf-8-sig"))
        self.assertTrue(result["ok"])
        return vn_io.read_units(self.root)

    def scene(self, sid, beats, *, next_scene=None, ending=False):
        return {
            "id": sid, "source_units": ([u["id"] for u in vn_io.read_units(self.root)]
                                          if sid == "s_opening" else []),
            "purpose": "Keep the bell and the deliberate departure in tension.",
            "knowledge": {"world": [], "characters": {}, "player": [],
                          "presentation": []},
            "beats": beats, "next": next_scene, "ending": ending,
        }

    def script(self, scenes, variables=None, characters=None):
        value = {"characters": characters or [], "variables": variables or {},
                 "scenes": scenes}
        self.put("script/scenes.json", value)
        self.project(entry_scene=scenes[0]["id"])
        return value

    def valid_project(self):
        units = self.imported()
        self.project(audio_mode="silent")
        self.script([self.scene("s_opening", [
            {"id": "b_bell", "type": "say", "speaker": None,
             "text": "The cellar bell sounded once."},
            {"id": "b_departure", "type": "say", "speaker": None,
             "text": "I left the key on the stair."},
        ], ending=True)])
        self.put("source/coverage.json", [
            {"unit_id": unit["id"], "status": "retained",
             "scene_ids": ["s_opening"], "reviewed": True,
             "rationale": "Retain this sentence and its order in the two-beat scene."}
            for unit in units])
        self.put("source/notes/full.md",
                 "The bell is heard once. The narrator leaves a key; motive stays open.\n")
        self.put("source/reading-log.json", [{
            "unit_ids": [unit["id"] for unit in units],
            "notes_path": "source/notes/full.md",
        }])
        self.editorial()
        self.assert_valid()

    def editorial(self, anomalies=None):
        self.put("source/editorial-findings.md",
                 "Unit-test editorial metadata fixture: the short original sentences have no unresolved textual anomaly.\n")
        record = {"schema_version": 1,
                  "source_units_sha256": sha256((self.root / "source/units.jsonl").read_bytes()),
                  "reviewed_unit_ids": [u["id"] for u in vn_io.read_units(self.root)],
                  "findings_path": "source/editorial-findings.md", "anomalies": anomalies or []}
        self.put("source/editorial-review.json", record)
        return record

    def assert_valid(self, **kwargs):
        result = vn_checks.validate(self.root, **kwargs)
        self.assertTrue(result["ok"], result)
        return result

    def assert_invalid(self, fragment=None, **kwargs):
        result = vn_checks.validate(self.root, **kwargs)
        self.assertFalse(result["ok"], result)
        if fragment:
            self.assertIn(fragment, "\n".join(result["errors"]))
        return result

    def asset(self, aid="a_cellar", *, status="approved", red=10):
        relative = f"assets/{aid}.png"
        path = self.put(relative, tiny_png(red))
        value = {"id": aid, "kind": "background", "path": relative,
                 "status": status, "sha256": sha256(path.read_bytes()),
                 "provenance": {"method": "procedural test fixture",
                                "detail": "An original one-pixel PNG made by this test."},
                 "rights": {"status": "cleared", "basis": "Original test fixture."}}
        registry = self.get("assets/registry.json")
        registry["assets"].append(value)
        self.put("assets/registry.json", registry)
        return value

    def use_background(self, aid="a_cellar"):
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].insert(
            0, {"id": "b_background", "type": "scene", "asset": aid})
        self.put("script/scenes.json", script)

    def review(self, kind="source", *, reviewer_type="agent", scope="full",
               result="pass", methods=None, observed=None):
        findings = f"qa/evidence/{kind}-{scope}.md"
        self.put(findings, "Unit-test bookkeeping fixture only. No engine, artistic, "
                 "or human certification is claimed.\n")
        defaults = {
            "source": ["source_comparison"], "literary": ["editorial_reading"],
            "design": ["design_comparison"], "visual": ["visual_inspection"],
            "audio": ["audio_listening" if vn_checks.project_uses_audio(self.root) else "silent_experience_inspection"],
            "accessibility": ["accessibility_inspection", "runtime_interaction"],
            "runtime": ["runtime_interaction", "core_interaction_testing"],
            "playthrough": ["continuous_playthrough", "runtime_interaction"],
            "human_playtest": ["continuous_playthrough", "runtime_interaction"],
            "release": ["release_inspection", "runtime_interaction"],
        }
        evidence = []
        if kind == "visual":
            evidence = [f"qa/frames/{scope}.png"]
            self.put(evidence[0], tiny_png())
        receipt = vn_project.record_review(argparse.Namespace(
            project=self.root, kind=kind, reviewer_type=reviewer_type,
            reviewer="Unit-test identity fixture", scope=scope, result=result,
            findings_file=findings, evidence=evidence, method=defaults[kind] if methods is None else methods,
            observed=["Synthetic unit-test observation metadata only; no experience certification."] if observed is None else observed))
        return self.get(f"qa/reviews/{receipt['review_id']}.json")

    def run_command(self, code="print('execution fixture only')", *, kind="lint",
                    timeout=5, arguments=()):
        return vn_project.record_run(argparse.Namespace(
            project=self.root, label="Unit-test command; not a Ren'Py check",
            kind=kind, timeout=timeout,
            command=[sys.executable, "-c", code, *arguments]))

    def release_fixture(self, *, public=False):
        self.valid_project()
        self.project(engine_version="8.6.2.26112614", targets=["linux"],
                     ui_status="designed", ui_sources=["game/reading_ui.rpy"], public_release=public)
        compiled = vn_renpy.compile_project(self.root)
        self.assertTrue(compiled["ok"], compiled)
        self.put("game/reading_ui.rpy", 'screen test_fixture():\n    text "Fixture only"\n')
        self.put("state/tasks.json", {"local_reason": "Offline unit fixture", "tasks": [
            {"id": "t_" + skill.replace("-", "_"), "skill": skill, "owner": "fixture",
             "execution": "local", "status": "done", "outputs": ["direction/production-plan.md"],
             "evidence": "Synthetic task metadata only."}
            for group in vn_checks.ROLE_STAGES.values() for skill in group]})
        for path in GATE_ARTIFACTS:
            self.put(path, "Unit-test artifact for metadata validation only.\n")
        self.put("direction/engine-provenance.json", {
            "engine": "renpy", "source": "Synthetic unit-test provenance only",
            "verification": "Not an actual engine: this fixture tests receipt validation, never product certification."})
        for kind in REVIEW_KINDS:
            self.review(kind)
        run = self.synthetic_engine_receipts()
        # Deliberately not an engine build. The archive tests frozen-byte identity.
        package = self.root / "release" / "fixture.zip"
        with zipfile.ZipFile(package, "w") as archive:
            archive.writestr("FIXTURE.txt", "This is not a playable release.\n")
            archive.write(self.root / "game/generated_story.rpy", "game/story.rpy")
        return run

    def synthetic_engine_receipts(self, build_command="distribute"):
        """Construct retained-receipt schema fixtures without executing a mock SDK."""
        snap = vn_io.take_snapshot(self.root)
        sdk = self.temp / "synthetic-sdk-metadata-only"
        provenance = "direction/engine-provenance.json"
        last = None
        for kind in ("build", "playtest"):
            identifier = "run_fixture_" + kind
            command = [str(sdk / "renpy.sh")]
            command += ([str(sdk / "launcher"), build_command, str(self.root)] if kind == "build" else [str(self.root), "test", "fixture"])
            log = self.put(f"qa/tool-runs/{identifier}.log", "SYNTHETIC METADATA FIXTURE, NO ENGINE WAS EXECUTED.\n" +
                           ("[rpytest] Test cases : 1 | 1 passed | 0 skipped\n[rpytest] Status: PASSED\n" if kind == "playtest" else ""))
            probe = self.put(f"qa/tool-runs/{identifier}.version.log", "STDOUT\n8.6.2.26112614\nSTDERR\n")
            last = {"id": identifier, "kind": kind, "command": command, "cwd": str(self.root),
                    "status": "completed", "exit_code": 0, "snapshot_id": snap["id"],
                    "inputs_unchanged": True, "log_path": log.relative_to(self.root).as_posix(),
                    "log_sha256": sha256(log.read_bytes()),
                    "engine": {"name": "renpy", "sdk_root": str(sdk), "launcher_index": 0,
                               "launcher": command[0], "launcher_sha256": "0" * 64,
                               "sdk_files_sha256": {p: "0" * 64 for p in vn_engine.CORE_FILES},
                               "version": "8.6.2.26112614", "provenance_path": provenance,
                               "provenance_sha256": sha256((self.root / provenance).read_bytes()),
                               "version_probe": {"command": [command[0], "--version"], "exit_code": 0,
                                                 "log_path": probe.relative_to(self.root).as_posix(),
                                                 "log_sha256": sha256(probe.read_bytes())}}}
            self.put(f"qa/tool-runs/{identifier}.json", last)
        return last

    def freeze(self):
        return vn_project.freeze(argparse.Namespace(
            project=self.root, package=["release/fixture.zip"]))

    def verify_freeze(self):
        return vn_project.verify_freeze(argparse.Namespace(project=self.root))

    def cli(self, action, *arguments):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "vn_project.py"), action,
             "--project", str(self.root), *map(str, arguments)],
            text=True, capture_output=True, timeout=10)

    def assert_cli_rejection(self, completed):
        self.assertNotEqual(completed.returncode, 0, completed.stdout)
        self.assertNotIn("Traceback", completed.stderr, completed.stderr)
        try:
            value = json.loads(completed.stdout)
        except json.JSONDecodeError:
            self.fail(f"Expected a structured rejection, got {completed.stdout!r}; "
                      f"stderr={completed.stderr!r}")
        self.assertIs(value.get("ok"), False, value)
        return value


class SourceAndCoverageTests(ProjectCase):
    def test_import_preserves_original_and_normalized_text_without_claiming_reading(self):
        original = b"\xef\xbb\xbfTitle\r\n\r\nA quiet stair.\r\n\r\n\r\nLast line.\r\n"
        units = self.imported(original, "original.md")
        self.assertEqual((self.root / "source/original/original.md").read_bytes(), original)
        expected = "Title\n\nA quiet stair.\n\n\nLast line.\n"
        self.assertEqual("".join(u["text"] for u in units), expected)
        offset = 0
        for index, unit in enumerate(units, 1):
            self.assertEqual(unit["id"], f"u{index:06d}")
            self.assertEqual(unit["locator"]["char_start"], offset)
            offset += len(unit["text"])
            self.assertEqual(unit["locator"]["char_end"], offset)
            self.assertEqual(unit["sha256"], sha256(unit["text"].encode()))
        record = self.get("source/import.json")
        self.assertEqual(record["sha256"], sha256(original))
        self.assertTrue(record["extraction_review_required"])
        self.assertTrue(all(r["status"] == "pending" and not r["reviewed"]
                            for r in self.get("source/coverage.json")))
        self.assertEqual(vn_checks.validate(self.root)["metrics"]["read_units"], 0)
        before = vn_io.inventory(self.root)
        with self.assertRaises(vn_io.ProjectError):
            self.imported("Replacement text.", "replacement.txt")
        self.assertEqual(before, vn_io.inventory(self.root))

    def test_empty_import_is_rejected_before_creating_source_artifacts(self):
        with self.assertRaises(vn_io.ProjectError):
            self.imported(" \n\t\n")
        self.assertFalse((self.root / "source/units.jsonl").exists())
        self.assertEqual(list((self.root / "source/original").iterdir()), [])

    def test_docx_retains_paragraphs_tabs_and_note_text_with_review_warning(self):
        source = self.temp / "notes.docx"
        ns = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("word/document.xml", f'''<w:document xmlns:w="{ns}">
              <w:body><w:p><w:r><w:t>Key</w:t><w:tab/><w:t>stair</w:t>
              <w:br/><w:t>Again.</w:t><w:footnoteReference w:id="1"/></w:r></w:p>
              <w:p><w:r><w:t>End.</w:t></w:r></w:p></w:body></w:document>''')
            archive.writestr("word/footnotes.xml", f'''<w:footnotes xmlns:w="{ns}">
              <w:footnote w:id="1"><w:p><w:r><w:t>The missing tooth.</w:t>
              </w:r></w:p></w:footnote></w:footnotes>''')
        units, warnings = vn_io.extract_source(source)
        text = "".join(u["text"] for u in units)
        self.assertIn("Key\tstair\nAgain.[footnoteReference: 1]\n\nEnd.", text)
        self.assertIn("The missing tooth.", text)
        self.assertTrue(any(u["locator"]["part"] == "word/footnotes.xml" for u in units))
        self.assertTrue(any("layout" in warning and "notes" in warning for warning in warnings))

    def test_epub_uses_spine_order_and_exposes_image_and_note_review_limits(self):
        source = self.temp / "spine.epub"
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("META-INF/container.xml", '''<container>
              <rootfiles><rootfile full-path="Book/book.opf"/></rootfiles></container>''')
            archive.writestr("Book/book.opf", '''<package><manifest>
              <item id="a" href="a.xhtml"/><item id="b" href="b.xhtml"/>
              <item id="note" href="note.xhtml"/></manifest><spine>
              <itemref idref="b"/><itemref idref="a"/></spine></package>''')
            archive.writestr("Book/a.xhtml", "<html><p>Second stair.</p></html>")
            archive.writestr("Book/b.xhtml", '<html><head><title>Hidden title</title></head>'
                             '<p>First bell.</p><img alt="a key" src="key.png"/></html>')
            archive.writestr("Book/note.xhtml", "<p>An external note.</p>")
        units, warnings = vn_io.extract_source(source)
        text = "".join(u["text"] for u in units)
        self.assertLess(text.index("First bell."), text.index("Second stair."))
        self.assertIn("[Image: a key]", text)
        self.assertNotIn("Hidden title", text)
        self.assertEqual(units[0]["locator"]["spine"], 1)
        self.assertTrue(any("1 images" in warning for warning in warnings))
        self.assertTrue(any("outside the spine" in warning for warning in warnings))

    def test_coverage_rejects_missing_duplicate_and_unknown_source_units(self):
        self.valid_project()
        original = self.get("source/coverage.json")
        mutations = [original[:-1], original + [copy.deepcopy(original[0])],
                     original + [{**original[0], "unit_id": "u999999"}]]
        for coverage in mutations:
            with self.subTest(coverage=coverage):
                self.put("source/coverage.json", coverage)
                self.assert_invalid()

    def test_omission_needs_rationale_review_and_real_reading_notes(self):
        self.valid_project()
        coverage = self.get("source/coverage.json")
        coverage[0].update(status="omitted", scene_ids=[], rationale="", reviewed=False)
        self.put("source/coverage.json", coverage)
        self.assert_invalid("rationale")
        coverage[0]["rationale"] = "The omitted fixture sentence is documented explicitly."
        self.put("source/coverage.json", coverage)
        self.assert_invalid("editorial review is incomplete", release=True)
        coverage[0]["reviewed"] = True
        self.put("source/coverage.json", coverage)
        script = self.get("script/scenes.json")
        script["scenes"][0]["source_units"].remove(coverage[0]["unit_id"])
        script["scenes"][0]["beats"].pop(0)
        self.put("script/scenes.json", script)
        self.assert_valid()
        self.put("source/notes/full.md", "")
        result = self.assert_invalid("missing or empty note")
        self.assertEqual(result["metrics"]["read_units"], 0)

    def test_changed_imported_text_cannot_keep_its_original_hash(self):
        self.valid_project()
        units = vn_io.read_units(self.root)
        units[0]["text"] = "A replacement sentence."
        self.put("source/units.jsonl", "".join(json.dumps(u) + "\n" for u in units))
        self.assert_invalid("text changed after import")


class StateAndBranchTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.valid_project()

    def test_typed_assignments_flow_through_both_states_of_a_join(self):
        entry = self.scene("s_opening", [
            {"id": "b_set", "type": "set", "variable": "count", "value": 1},
            {"id": "b_pick", "type": "choice", "prompt": "Take the key?", "options": [
                {"id": "o_take", "text": "Take it.", "target": "s_join",
                 "when": {"variable": "count", "equals": 1}, "set": {"key": True}},
                {"id": "o_leave", "text": "Leave it.", "target": "s_join",
                 "when": {"variable": "count", "equals": 1}, "set": {"key": False}},
            ]}])
        joined = self.scene("s_join", [{"id": "b_exit", "type": "choice", "options": [
            {"id": "o_unlock", "text": "Unlock.", "target": "s_key",
             "when": {"variable": "key", "equals": True}},
            {"id": "o_walk", "text": "Walk.", "target": "s_empty",
             "when": {"variable": "key", "equals": False}},
        ]}])
        endings = [self.scene(sid, [{"id": bid, "type": "say", "text": text}], ending=True)
                   for sid, bid, text in [("s_key", "b_key", "The key turns."),
                                         ("s_empty", "b_empty", "The stairs remain quiet.")]]
        self.script([entry, joined, *endings], {"key": False, "count": 0})
        metrics = self.assert_valid()["metrics"]
        self.assertEqual(metrics["state_exploration"], "complete")
        self.assertEqual(metrics["explored_states"], 5)
        self.assertEqual(metrics["reachable_ending_states"], 2)

    def test_no_available_choice_is_a_reachable_runtime_failure(self):
        self.script([
            self.scene("s_opening", [{"id": "b_lock", "type": "choice", "options": [
                {"id": "o_locked", "text": "Unlock.", "target": "s_end",
                 "when": {"variable": "key", "equals": True}},
            ]}]),
            self.scene("s_end", [{"id": "b_end", "type": "say", "text": "Open."}], ending=True),
        ], {"key": False})
        self.assert_invalid("offers no available choice")

    def test_conditionally_unreachable_scene_is_not_hidden_by_structural_edges(self):
        self.script([
            self.scene("s_opening", [{"id": "b_pick", "type": "choice", "options": [
                {"id": "o_end", "text": "Leave.", "target": "s_end"},
                {"id": "o_hidden", "text": "Enter.", "target": "s_hidden",
                 "when": {"variable": "key", "equals": True}},
            ]}]),
            self.scene("s_end", [{"id": "b_end", "type": "say", "text": "Left."}], ending=True),
            self.scene("s_hidden", [{"id": "b_hidden", "type": "say", "text": "Hidden."}], ending=True),
        ], {"key": False})
        result = self.assert_invalid("unreachable under the actual declared conditions")
        self.assertEqual(result["metrics"]["reachable_scenes"], 3)

    def test_closed_cycle_is_rejected_but_a_cycle_with_an_exit_is_valid(self):
        opening = self.scene("s_opening", [{"id": "b_loop", "type": "say", "text": "Again."}],
                             next_scene="s_opening")
        self.script([opening])
        self.assert_invalid("cannot reach any declared ending")
        opening["next"] = None
        opening["beats"] = [{"id": "b_choose", "type": "choice", "options": [
            {"id": "o_repeat", "text": "Again.", "target": "s_opening"},
            {"id": "o_leave", "text": "Leave.", "target": "s_end"},
        ]}]
        self.script([opening, self.scene("s_end", [
            {"id": "b_end", "type": "say", "text": "Quiet."}], ending=True)])
        self.assert_valid()

    def test_bounded_exploration_never_claims_complete_coverage(self):
        script = self.get("script/scenes.json")
        script["scenes"][0].update(ending=False, next="s_end")
        script["scenes"].append(self.scene("s_end", [
            {"id": "b_end", "type": "say", "text": "Quiet."}], ending=True))
        self.put("script/scenes.json", script)
        result = self.assert_valid(state_limit=1)
        self.assertEqual(result["metrics"]["state_exploration"], "bounded")
        self.assertTrue(any("not exhaustive" in warning for warning in result["warnings"]))

    def test_boolean_and_integer_state_values_are_not_interchangeable(self):
        original = self.get("script/scenes.json")
        for value in (1, "true", None):
            with self.subTest(value=value):
                script = copy.deepcopy(original)
                script["variables"] = {"key": False}
                script["scenes"][0]["beats"].insert(0, {
                    "id": "b_set", "type": "set", "variable": "key", "value": value})
                self.put("script/scenes.json", script)
                self.assert_invalid("assignment must match a declared variable type")

    def test_choice_cannot_be_followed_by_unexecuted_beats(self):
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].insert(0, {
            "id": "b_choice", "type": "choice", "options": [
                {"id": "o_loop", "text": "Again.", "target": "s_opening"}]})
        self.put("script/scenes.json", script)
        self.assert_invalid("choice must terminate a scene")


class CompilerTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.valid_project()

    def test_dialogue_names_prompts_and_options_stay_literal(self):
        payload = 'A "key" [secret] {b}bell{/b} \\ stair\nlabel injected:'
        escaped = 'A "key" [[secret] {{b}bell{{/b} \\ stair\nlabel injected:'
        self.project(title="A [title] {i}bell")
        self.script([
            self.scene("s_opening", [
                {"id": "b_literal", "type": "say", "speaker": "c_keeper", "text": payload},
                {"id": "b_choice", "type": "choice", "prompt": "[prompt] {b}?", "options": [
                    {"id": "o_end", "text": "[option] {i}leave", "target": "s_end",
                     "set": {"memo": "[raw value]"}},
                ]}]),
            self.scene("s_end", [{"id": "b_end", "type": "say", "text": "Quiet."}], ending=True),
        ], {"memo": "[initial value]"}, [{"id": "c_keeper", "name": "[name] {b}"}])
        before = (self.root / "script/scenes.json").read_bytes()
        result = vn_renpy.compile_project(self.root)
        self.assertTrue(result["ok"], result)
        output = (self.root / "game/generated_story.rpy").read_text()
        line = next(line for line in output.splitlines() if " id vn_b_b_literal" in line)
        literal = line.strip().removeprefix("vn_c_c_keeper ").removesuffix(" id vn_b_b_literal")
        self.assertEqual(json.loads(literal), escaped)
        self.assertNotIn("\nlabel injected:", output)
        self.assertIn('Character("[[name] {{b}")', output)
        self.assertIn('narrator "[[prompt] {{b}?"', output)
        self.assertIn('"[[option] {{i}leave":', output)
        self.assertIn('default vn_v_memo = "[initial value]"', output)
        self.assertIn('$ vn_v_memo = "[raw value]"', output)
        self.assertEqual((self.root / "script/scenes.json").read_bytes(), before)
        self.assertIn('config.name = "A [[title] {{i}bell"',
                      (self.root / "game/generated_config.rpy").read_text())

    def test_recompile_preserves_custom_ui_and_rejects_edited_owned_output_atomically(self):
        self.asset()
        self.use_background()
        self.assertTrue(vn_renpy.compile_project(self.root)["ok"])
        self.put("game/reading_ui.rpy", "# Project-specific reviewed UI fixture.\n")
        self.assertTrue(vn_renpy.compile_project(self.root)["ok"])
        self.assertEqual((self.root / "game/reading_ui.rpy").read_text(),
                         "# Project-specific reviewed UI fixture.\n")
        self.put("game/generated_story.rpy", "# An independent edit that must survive.\n")
        before = {rel: (self.root / rel).read_bytes() for rel in (
            "game/generated_story.rpy", "game/generated_config.rpy",
            "game/media/a_cellar.png", "state/compiler.json")}
        self.project(title="A changed title")
        with self.assertRaises(vn_io.ProjectError):
            vn_renpy.compile_project(self.root)
        self.assertEqual(before, {rel: (self.root / rel).read_bytes() for rel in before})

    def test_unused_owned_media_is_removed_but_unowned_files_survive(self):
        self.asset()
        self.use_background()
        self.assertTrue(vn_renpy.compile_project(self.root)["ok"])
        self.put("game/media/unowned.png", tiny_png(44))
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].pop(0)
        self.put("script/scenes.json", script)
        self.assertTrue(vn_renpy.compile_project(self.root)["ok"])
        self.assertFalse((self.root / "game/media/a_cellar.png").exists())
        self.assertEqual((self.root / "game/media/unowned.png").read_bytes(), tiny_png(44))
        self.assertNotIn("game/media/a_cellar.png", self.get("state/compiler.json")["files"])

    def test_locally_edited_obsolete_media_blocks_cleanup(self):
        self.asset()
        self.use_background()
        self.assertTrue(vn_renpy.compile_project(self.root)["ok"])
        self.put("game/media/a_cellar.png", tiny_png(55))
        original_story = (self.root / "game/generated_story.rpy").read_bytes()
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].pop(0)
        self.put("script/scenes.json", script)
        with self.assertRaises(vn_io.ProjectError):
            vn_renpy.compile_project(self.root)
        self.assertEqual((self.root / "game/generated_story.rpy").read_bytes(), original_story)
        self.assertEqual((self.root / "game/media/a_cellar.png").read_bytes(), tiny_png(55))

    def test_draft_requires_real_media_and_explicit_prototype_permission(self):
        asset = self.asset(status="draft")
        self.use_background()
        with self.assertRaises(vn_io.ProjectError):
            vn_renpy.compile_project(self.root)
        self.assertTrue(vn_renpy.compile_project(self.root, allow_draft=True)["ok"])
        (self.root / asset["path"]).unlink()
        with self.assertRaises(vn_io.ProjectError):
            vn_renpy.compile_project(self.root, allow_draft=True)

    def test_unsupported_expression_is_rejected_before_generation(self):
        script = self.get("script/scenes.json")
        script["scenes"][0]["beats"].append(
            {"id": "b_camera", "type": "custom_camera", "description": "An orbit."})
        self.put("script/scenes.json", script)
        result = vn_renpy.compile_project(self.root)
        self.assertFalse(result["ok"])
        self.assertFalse((self.root / "game/generated_story.rpy").exists())

    def test_native_authoring_is_never_overwritten_by_compiler(self):
        self.put("game/native.rpy", "label start:\n    return\n")
        self.project(authoring_mode="renpy-native",
                     native_scene_map={"s_opening": "game/native.rpy"})
        self.assert_valid()
        with self.assertRaises(vn_io.ProjectError):
            vn_renpy.compile_project(self.root)
        self.assertEqual((self.root / "game/native.rpy").read_text(), "label start:\n    return\n")
        self.assertFalse((self.root / "game/generated_story.rpy").exists())


class EvidenceAndDependencyTests(ProjectCase):
    def setUp(self):
        super().setUp()
        self.valid_project()

    def test_review_is_bound_to_existing_evidence_bytes(self):
        review = self.review()
        self.assertTrue(vn_checks.review_status(self.root, review)[0])
        relative = review["evidence_paths"][0]
        self.assertEqual(review["evidence_sha256"][relative],
                         sha256((self.root / relative).read_bytes()))
        self.put(relative, "Different findings that were never part of that review.\n")
        valid, reason = vn_checks.review_status(self.root, review)
        self.assertFalse(valid)
        self.assertIn("evidence", reason)

    def test_review_scope_tracks_relevant_inputs_without_staling_on_transient_files(self):
        source_review = self.review("source")
        literary_review = self.review("literary")
        before = vn_io.take_snapshot(self.root)
        self.put("game/cache/transient.bin", b"cache")
        self.put("game/saves/slot.save", b"save")
        self.put("game/temp.rpyc", b"compiled cache")
        self.assertEqual(before["id"], vn_io.take_snapshot(self.root)["id"])
        self.put("game/staging.rpy", "# Changed visible staging.\n")
        self.assertTrue(vn_checks.review_status(self.root, source_review)[0])
        self.assertFalse(vn_checks.review_status(self.root, literary_review)[0])
        self.assertNotEqual(before["id"], vn_io.take_snapshot(self.root)["id"])

    def test_agent_cannot_be_recorded_as_human_and_slice_is_explicit(self):
        with self.assertRaises(vn_io.ProjectError):
            self.review("human_playtest", reviewer_type="agent")
        review = self.review("runtime", scope="slice")
        self.assertEqual(review["scope"], "slice")
        review["kind"] = "human_playtest"
        valid, reason = vn_checks.review_status(self.root, review)
        self.assertFalse(valid)
        self.assertIn("human", reason)

    def test_dependency_invalidation_propagates_through_cycles_and_preserves_unrelated_work(self):
        asset = self.asset()
        self.put("state/finished.txt", "Completed fixture output.\n")
        self.put("state/tasks.json", {"tasks": [
            {"id": "t_mix", "owner": "audio", "status": "done",
             "outputs": ["state/finished.txt"], "evidence": "Existing fixture output inspected."},
            {"id": "t_unrelated", "owner": "editor", "status": "todo", "outputs": []},
        ]})
        review = self.review("audio")
        edges = [
            {"from": "scene:s_opening", "to": f"asset:{asset['id']}"},
            {"from": f"asset:{asset['id']}", "to": "task:t_mix"},
            {"from": "task:t_mix", "to": f"review:{review['id']}"},
            {"from": f"review:{review['id']}", "to": "scene:s_opening"},
        ]
        self.put("state/dependencies.json", {"edges": edges})
        source_bytes = (self.root / "source/units.jsonl").read_bytes()
        result = vn_project.invalidate(argparse.Namespace(
            project=self.root, node=["scene:s_opening"], reason="A timing-relevant line changed."))
        self.assertEqual(set(result["affected"]), {
            "scene:s_opening", f"asset:{asset['id']}", "task:t_mix", f"review:{review['id']}"})
        self.assertEqual(self.get("assets/registry.json")["assets"][0]["status"], "stale")
        tasks = self.get("state/tasks.json")["tasks"]
        self.assertEqual([t["status"] for t in tasks], ["stale", "todo"])
        self.assertTrue(self.get(f"qa/reviews/{review['id']}.json")["stale"])
        self.assertEqual(self.get("state/invalidations.json")[0]["reason"],
                         "A timing-relevant line changed.")
        self.assertEqual((self.root / "source/units.jsonl").read_bytes(), source_bytes)


class CommandAndReleaseTests(ProjectCase):
    def test_command_receipt_contains_actual_exit_logs_argv_and_working_directory(self):
        literal_argument = "$(touch SHOULD_NOT_EXIST); echo not-a-shell"
        result = self.run_command(
            "import json, os, sys; print(json.dumps([os.getcwd(), sys.argv[1:]])); "
            "print('actual stderr', file=sys.stderr); sys.exit(7)",
            arguments=(literal_argument,))
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["exit_code"], 7)
        self.assertEqual(result["command"][-1], literal_argument)
        log = (self.root / result["log_path"]).read_text()
        self.assertIn(json.dumps([str(self.root), [literal_argument]]), log)
        self.assertIn("actual stderr", log)
        self.assertFalse((self.root / "SHOULD_NOT_EXIST").exists())
        self.assertEqual(result["log_sha256"], sha256((self.root / result["log_path"]).read_bytes()))
        self.assertTrue(result["inputs_unchanged"])
        self.assertEqual(self.get(f"qa/tool-runs/{result['id']}.json")["exit_code"], 7)

    def test_timeout_and_missing_executable_remain_failed_records(self):
        result = self.run_command("import time; time.sleep(3)", timeout=0.1)
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], "timeout")
        self.assertIsNone(result["exit_code"])
        self.assertTrue((self.root / result["log_path"]).is_file())
        missing = vn_project.record_run(argparse.Namespace(
            project=self.root, label="Missing executable fixture", kind="lint", timeout=1,
            command=[str(self.temp / "does-not-exist")]))
        self.assertFalse(missing["ok"])
        self.assertEqual(missing["status"], "failed_to_start")
        self.assertIsNone(missing["exit_code"])

    def test_recorded_command_detects_input_changes_during_execution(self):
        self.valid_project()
        result = self.run_command(
            "from pathlib import Path; Path('game/changed.rpy').write_text('# changed\\n')")
        self.assertTrue(result["ok"])
        self.assertFalse(result["inputs_unchanged"])

    def test_release_gate_requires_current_unmodified_execution_evidence(self):
        run = self.release_fixture()
        self.assertTrue(vn_checks.gate(self.root, "release")["ok"])
        log_path = self.root / run["log_path"]
        original_log = log_path.read_bytes()
        log_path.write_text("A replacement log.\n")
        rejected = vn_checks.gate(self.root, "release")
        self.assertFalse(rejected["ok"])
        self.assertIn("No successful recorded", "\n".join(rejected["errors"]))
        log_path.write_bytes(original_log)
        self.put("game/changed.rpy", "# A change after the recorded run.\n")
        for kind in REVIEW_KINDS:
            self.review(kind)
        rejected = vn_checks.gate(self.root, "release")
        self.assertFalse(rejected["ok"])
        self.assertIn("No successful recorded", "\n".join(rejected["errors"]))
        self.synthetic_engine_receipts()
        self.assertTrue(vn_checks.gate(self.root, "release")["ok"])

    def test_freeze_verifies_content_package_evidence_and_internal_playtest_status(self):
        self.release_fixture()
        result = self.freeze()
        self.assertTrue(result["ok"], result)
        self.assertFalse(result["human_playtest_verified"])
        self.assertTrue(self.verify_freeze()["ok"])
        manifest = self.get("release/manifest.json")
        self.assertEqual(manifest["packages"]["release/fixture.zip"],
                         sha256((self.root / "release/fixture.zip").read_bytes()))
        for relative in ("game/generated_story.rpy", "release/fixture.zip",
                         "qa/evidence/source-full.md"):
            with self.subTest(changed=relative):
                path = self.root / relative
                original = path.read_bytes()
                path.write_bytes(original + b"changed")
                self.assertFalse(self.verify_freeze()["ok"])
                path.write_bytes(original)
                self.assertTrue(self.verify_freeze()["ok"])

    def test_freeze_binds_release_notes_tasks_and_defect_records(self):
        self.release_fixture()
        self.assertTrue(self.freeze()["ok"])
        for relative in ("release/README.md", "state/tasks.json", "qa/defects.json"):
            with self.subTest(changed=relative):
                path = self.root / relative
                original = path.read_bytes()
                if relative.endswith(".md"):
                    path.write_bytes(original + b"Different release instructions.\n")
                elif relative.endswith("tasks.json"):
                    self.put(relative, {"tasks": [{"id": "t_new", "owner": "editor",
                                                  "status": "blocked", "outputs": []}]})
                else:
                    self.put(relative, [{"id": "d_new", "severity": "blocker", "status": "open",
                                         "description": "A new release-blocking fixture defect."}])
                self.assertFalse(self.verify_freeze()["ok"], f"Frozen bookkeeping changed: {relative}")
                path.write_bytes(original)

    def test_public_release_needs_full_human_record_and_major_defects_need_retest(self):
        self.release_fixture(public=True)
        result = vn_checks.gate(self.root, "release")
        self.assertFalse(result["ok"])
        self.assertIn("human_playtest", "\n".join(result["errors"]))
        self.review("human_playtest", reviewer_type="human", scope="slice")
        self.assertFalse(vn_checks.gate(self.root, "release")["ok"])
        # Synthetic human metadata is confined to this temporary unit-test fixture.
        self.review("human_playtest", reviewer_type="human", scope="full")
        result = vn_checks.gate(self.root, "release")
        self.assertTrue(result["ok"], result)
        self.assertTrue(result["human_playtest_verified"])
        defect = {"id": "d_ending", "severity": "major", "status": "accepted",
                  "description": "A recorded ending failure fixture."}
        self.put("qa/defects.json", [defect])
        result = vn_checks.gate(self.root, "release")
        self.assertFalse(result["ok"])
        self.assertIn("Unverified major defect", "\n".join(result["errors"]))
        defect["status"] = "verified"
        self.put("qa/defects.json", [defect])
        self.assertTrue(vn_checks.gate(self.root, "release")["ok"])

    def test_freeze_requires_existing_nonempty_package_under_release(self):
        self.release_fixture()
        self.put("qa/not-a-release.zip", b"fixture")
        self.put("release/empty.zip", b"")
        for packages in ([], ["release/missing.zip"], ["release/empty.zip"], ["qa/not-a-release.zip"]):
            with self.subTest(packages=packages):
                with self.assertRaises(vn_io.ProjectError):
                    vn_project.freeze(argparse.Namespace(project=self.root, package=packages))
        self.assertFalse((self.root / "release/manifest.json").exists())


class MalformedInputAndContainmentTests(ProjectCase):
    def test_path_validation_rejects_parent_absolute_windows_and_symlink_paths(self):
        for relative in ("../outside", "/tmp/outside", "C:/outside", "a\\b", "", None):
            with self.subTest(relative=relative):
                with self.assertRaises(vn_io.ProjectError):
                    vn_io.contained(self.root, relative)
        outside = self.temp / "outside"
        outside.mkdir()
        (self.root / "escape").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(vn_io.ProjectError):
            vn_io.contained(self.root, "escape/file.txt")
        (self.root / "internal-link").symlink_to(self.root / "source", target_is_directory=True)
        with self.assertRaises(vn_io.ProjectError):
            vn_io.contained(self.root, "internal-link/units.jsonl")

    def test_invalidation_rejects_symlinked_artifact_directory_before_external_mutation(self):
        outside = self.temp / "outside-assets"
        (self.root / "assets").rename(outside)
        (self.root / "assets").symlink_to(outside, target_is_directory=True)
        original = (outside / "registry.json").read_bytes()
        result = self.cli("invalidate", "--node", "scene:s_opening", "--reason", "Fixture change")
        self.assert_cli_rejection(result)
        self.assertEqual((outside / "registry.json").read_bytes(), original)

    def test_malformed_json_shapes_and_source_lines_return_structured_errors(self):
        self.valid_project()
        cases = [
            ("script/scenes.json", [], "check"),
            ("assets/registry.json", [], "check"),
            ("source/units.jsonl", "[]\n", "check"),
            ("release/manifest.json", [], "verify-freeze"),
            ("state/compiler.json", [], "compile-renpy"),
        ]
        for relative, value, action in cases:
            with self.subTest(relative=relative):
                path = self.root / relative
                original = path.read_bytes() if path.exists() else None
                self.put(relative, value)
                self.assert_cli_rejection(self.cli(action))
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

    def test_bad_archives_and_xml_return_actionable_failure_without_traceback(self):
        bad_zip = self.temp / "broken.docx"
        bad_zip.write_bytes(b"This is not a ZIP archive.")
        invalid_xml = self.temp / "broken.epub"
        with zipfile.ZipFile(invalid_xml, "w") as archive:
            archive.writestr("META-INF/container.xml", "<container>unclosed")
        for source in (bad_zip, invalid_xml):
            with self.subTest(source=source.name):
                self.assert_cli_rejection(self.cli("import-source", "--source", source))
                self.assertFalse((self.root / "source/units.jsonl").exists())
                self.assertEqual(list((self.root / "source/original").iterdir()), [])


class DeclaredInputTests(ProjectCase):
    def test_reading_notes_outside_conventional_folder_invalidate_source_review(self):
        self.valid_project()
        log = self.get("source/reading-log.json")
        log[0]["notes_path"] = "notes/reading.md"
        self.put("notes/reading.md", "The bell occurs once; the departure is deliberate.\n")
        self.put("source/reading-log.json", log)
        review = self.review("source")
        self.assertTrue(vn_checks.review_status(self.root, review)[0])
        self.put("notes/reading.md", "A revised interpretation needs a new source review.\n")
        self.assertFalse(vn_checks.review_status(self.root, review)[0])

    def test_registered_media_outside_assets_folder_is_hashed_and_reviewed(self):
        self.valid_project()
        asset = self.asset()
        registry = self.get("assets/registry.json")
        registry["assets"][0]["path"] = "resources/cellar.png"
        self.put("resources/cellar.png", (self.root / asset["path"]).read_bytes())
        self.put("assets/registry.json", registry)
        review = self.review("visual")
        self.assertIn("resources/cellar.png", vn_io.inventory(self.root))
        self.assertTrue(vn_checks.review_status(self.root, review)[0])
        self.put("resources/cellar.png", tiny_png(90))
        self.assertFalse(vn_checks.review_status(self.root, review)[0])

    def test_native_and_additional_build_sources_are_tracked_without_output_recursion(self):
        self.valid_project()
        self.put("authoring/story.rpy", "label custom_scene:\n    return\n")
        self.put("build_tools/package.py", "print('original test build instruction')\n")
        self.project(native_scene_map={"s_opening": "authoring/story.rpy"},
                     additional_inputs=["build_tools/package.py"])
        literary = self.review("literary")
        runtime = self.review("runtime")
        self.put("authoring/story.rpy", "label custom_scene:\n    pass\n    return\n")
        self.assertFalse(vn_checks.review_status(self.root, literary)[0])
        self.put("build_tools/package.py", "print('changed test build instruction')\n")
        self.assertFalse(vn_checks.review_status(self.root, runtime)[0])
        self.project(additional_inputs=["qa/snapshots"])
        with self.assertRaises(vn_io.ProjectError):
            vn_io.take_snapshot(self.root)


if __name__ == "__main__":
    unittest.main()
