#!/usr/bin/env python3
"""Create an original engineering fixture and run a real installed Ren'Py SDK.

This optional integration test does not download an engine, generate art, or
certify an adapted work. Choose an empty --project directory. Use --headless
only where SDL's offscreen driver and an OpenGL renderer actually work.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/vn-direct-project/scripts"))
from vn_io import read_json, write_json
from vn_project import import_source, init_project, record_run
from vn_renpy import compile_project


def make_fixture(project, engine, provenance):
    init_project(argparse.Namespace(project=project, id="nvs-runtime-smoke",
                                    title="Runtime Verification", language="en"))
    source = project.parent / (project.name + "-source.txt")
    if source.exists():
        raise ValueError(f"Fixture source already exists: {source}")
    source.write_text("A window was open.\n\nI could leave it open, or close it.\n\nThe room held its breath.\n")
    import_source(argparse.Namespace(project=project, source=source, encoding="utf-8-sig"))
    version = subprocess.run([str(engine), "--version"], capture_output=True, text=True, check=True).stdout.strip()
    settings = read_json(project / "project.json")
    settings.update(entry_scene="s_start", engine_version=version, targets=[sys.platform])
    write_json(project / "project.json", settings)
    write_json(project / "direction/engine-provenance.json", read_json(provenance))
    knowledge = {"world": [], "characters": {}, "player": [], "presentation": []}

    def scene(identifier, beats, units, next_scene=None, ending=False):
        return {"id": identifier, "source_units": units,
                "purpose": "Verify literal display, typed branches and a shared ending in the actual engine.",
                "knowledge": knowledge, "beats": beats, "next": next_scene, "ending": ending}

    scenes = [
        scene("s_start", [
            {"id": "b_literal", "type": "say", "speaker": "c_narrator",
             "text": "A window was open. The label read [keep] and {wait}; neither was a command."},
            {"id": "b_choice", "type": "choice", "prompt": "The window:", "options": [
                {"id": "o_close", "text": "Close it", "target": "s_closed", "set": {"closed": True}},
                {"id": "o_open", "text": "Leave it open", "target": "s_open"}]}], ["u000001", "u000002"]),
        scene("s_closed", [{"id": "b_closed", "type": "say", "text": "I closed the window."}], [], "s_end"),
        scene("s_open", [{"id": "b_open", "type": "say", "text": "I left the window open."}], [], "s_end"),
        scene("s_end", [{"id": "b_end", "type": "say", "text": "The room held its breath."}], ["u000003"], ending=True),
    ]
    write_json(project / "script/scenes.json", {"characters": [{"id": "c_narrator", "name": "Reader"}],
                                               "variables": {"closed": False}, "scenes": scenes})
    result = compile_project(project)
    if not result["ok"]:
        raise ValueError(result)
    shutil.copyfile(ROOT / "tests/fixtures/renpy-smoke.rpy", project / "game/smoke_tests.rpy")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--engine", type=Path, required=True, help="Actual renpy.sh or executable in a complete SDK")
    ap.add_argument("--project", type=Path, required=True, help="New empty fixture directory")
    ap.add_argument("--engine-provenance", type=Path, required=True,
                    help="Existing JSON with engine='renpy', actual SDK source and how its origin was checked; copied into the fixture")
    ap.add_argument("--headless", action="store_true")
    ap.add_argument("--build", action="store_true", help="Also build a Linux package with the actual SDK launcher")
    args = ap.parse_args()
    engine, project = args.engine.resolve(), args.project.resolve()
    if not engine.is_file():
        ap.error("The actual engine executable does not exist.")
    make_fixture(project, engine, args.engine_provenance.resolve())
    runtime_prefix = ["env", "SDL_VIDEODRIVER=offscreen", "SDL_AUDIODRIVER=dummy", "RENPY_RENDERER=gl2"] if args.headless else []
    commands = [
        ("renpy-lint", "lint", [str(engine), str(project), "lint", "--error-code"]),
        ("renpy-runtime", "playtest", runtime_prefix + [str(engine), str(project), "test", "nvs_smoke", "--report-detailed", "--nopersist"]),
    ]
    if args.build:
        launcher = engine.parent / "launcher"
        if not launcher.is_dir():
            ap.error("The SDK launcher directory is required for --build.")
        commands.append(("renpy-linux-distribution", "build", [str(engine), str(launcher), "distribute", str(project),
                                                               "--destination", str(project / "release"), "--package", "linux", "--no-update"]))
    for label, kind, command in commands:
        record = record_run(argparse.Namespace(project=project, label=label, kind=kind, command=command, timeout=180,
                                              renpy_sdk=engine.parent, engine_provenance="direction/engine-provenance.json"))
        print(json.dumps(record, indent=2))
        if not record["ok"]:
            return 1
    print("Real engine checks completed. Inspect the saved logs and screenshots; these are engineering tests, not aesthetic or human-playtest evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
