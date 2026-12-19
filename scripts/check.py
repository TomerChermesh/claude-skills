#!/usr/bin/env python3
"""Consistency checks that `claude plugin validate` does not do.

- every plugin folder under plugins/ is listed in marketplace.json, and every entry points to a real folder
- entry name == plugin.json name == folder name
- every plugin has a version, a README.md and at least one skills/<name>/SKILL.md with name + description frontmatter
- skill names are unique across the repo (they become dist/<name>.zip)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []

marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
entries = {e["name"]: e for e in marketplace.get("plugins", [])}
folders = {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()}

for name in sorted(folders - entries.keys()):
    errors.append(f"plugins/{name} is not listed in marketplace.json")

seen_skills: dict[str, str] = {}
for name, entry in sorted(entries.items()):
    if entry.get("source") != f"./plugins/{name}":
        errors.append(f"{name}: source should be ./plugins/{name}")
    plugin_dir = ROOT / "plugins" / name
    manifest_path = plugin_dir / ".claude-plugin" / "plugin.json"
    if not manifest_path.is_file():
        errors.append(f"{name}: missing .claude-plugin/plugin.json")
        continue
    manifest = json.loads(manifest_path.read_text())
    if manifest.get("name") != name:
        errors.append(f"{name}: plugin.json name is {manifest.get('name')!r}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
        errors.append(f"{name}: plugin.json needs a semver version")
    if not (plugin_dir / "README.md").is_file():
        errors.append(f"{name}: missing README.md")
    skills = sorted((plugin_dir / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append(f"{name}: no skills/<name>/SKILL.md")
    for skill_md in skills:
        skill = skill_md.parent.name
        if skill in seen_skills:
            errors.append(f"skill {skill!r} appears in both {seen_skills[skill]} and {name}")
        seen_skills[skill] = name
        text = skill_md.read_text()
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not fm:
            errors.append(f"{skill}: SKILL.md has no frontmatter")
            continue
        if not re.search(rf"^name:\s*{re.escape(skill)}\s*$", fm.group(1), re.M):
            errors.append(f"{skill}: frontmatter name must match its folder name")
        if not re.search(r"^description:\s*\S", fm.group(1), re.M):
            errors.append(f"{skill}: frontmatter needs a description")

if errors:
    print("\n".join(f"✗ {e}" for e in errors))
    sys.exit(1)
print(f"✓ {len(entries)} plugin(s), {len(seen_skills)} skill(s) consistent")
