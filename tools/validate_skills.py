#!/usr/bin/env python3
"""Validate distributable skill folders and bundled resources without installation."""
import ast
import json
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("Install PyYAML in your environment to validate: python -m pip install PyYAML")

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EXPECTED = {"motion-director","realistic-ai-video","previz-kamery","igra-litsa","rezhissura-golosa","priemka-dublya","odin-svet","animation-on-twos","talking-head-rakursy","razbor-video","stili-opuscar","psychology-before-sleep","ai-video-pipeline"}

def main():
    errors = []
    actual = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    if actual != EXPECTED:
        errors.append(f"Unexpected set of skill folders: {actual ^ EXPECTED}")
    for name in sorted(EXPECTED):
        folder = SKILLS/name
        try:
            contents=(folder/"SKILL.md").read_text(encoding="utf-8")
            match = re.match(r"^---\n(.*?)\n---\n",contents,re.S)
            if not match:
                raise ValueError("No valid YAML header")
            data=yaml.safe_load(match.group(1))
            if set(data) != {"name","description"} or data["name"] != name:
                raise ValueError("Frontmatter name/description mismatch")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name) or len(name)>64:
                raise ValueError("Invalid skill name")
            if not isinstance(data["description"],str) or not data["description"].strip() or len(data["description"])>1024:
                raise ValueError("Invalid description")
            if not contents[match.end():].strip():
                raise ValueError("No skill body")
            if len(contents.splitlines())>500:
                raise ValueError("SKILL.md exceeds 500 lines")
            ui=yaml.safe_load((folder/"agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
            if not ui["display_name"].strip() or not 25 <= len(ui["short_description"]) <=64:
                raise ValueError("Invalid UI metadata")
            if f"${name}" not in ui["default_prompt"]:
                raise ValueError("Skill name absent from example prompt")
            for py in folder.rglob("*.py"):
                ast.parse(py.read_text(encoding="utf-8"), filename=str(py))
            print(f"OK {name}: {len(contents.splitlines())} lines")
        except (FileNotFoundError,ValueError,SyntaxError,KeyError,TypeError,yaml.YAMLError) as e:
            errors.append(f"{name}: {e}")
    resources = [
      "skills/odin-svet/scripts/odin_svet.py", "skills/previz-kamery/scripts/kamera.py",
      "skills/previz-kamery/scripts/Previz.tsx","skills/previz-kamery/assets/scene.json",
      "skills/priemka-dublya/scripts/priemka.py","skills/rezhissura-golosa/scripts/golos.py"]
    for f in resources:
        if not (ROOT/f).is_file():
            errors.append(f"Missing resource: {f}")
    scene = json.loads((SKILLS/"previz-kamery/assets/scene.json").read_text())
    if not scene.get("shots") or not scene.get("items"):
        errors.append("Invalid example scene")
    for p in (ROOT/"AGENTS.md",ROOT/"README.md",ROOT/"LICENSE"):
        if not p.is_file():
            errors.append(f"Missing root file: {p.name}")
    if errors:
        for err in errors: print("ERROR "+err, file=sys.stderr)
        return 1
    print(f"PASS: {len(EXPECTED)} skills; all declared resources and standard metadata present.")
    return 0

if __name__=="__main__":
    sys.exit(main())
