#!/usr/bin/env python3
"""Find copies of this repo's skills on this machine and report which are out of date.

    python3 -I scripts/doctor.py                 # global folders + projects under the current folder
    python3 -I scripts/doctor.py ~/code ~/work   # global folders + projects under these folders

Global folders checked: $SKILLS_TARGETS (colon separated), $CLAUDE_CONFIG_DIR/skills,
~/.claude/skills and ~/.agents/skills. Project folders: any .claude/skills or .agents/skills
under the roots (up to 5 levels deep).

Report only. It never edits, moves or deletes anything. Exit code 1 when something is stale.
"""
import filecmp
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
SOURCE = "nolrm/skills"
# Old skill names -> new name, with a phrase from the old description to recognise our copy.
RENAMED = {"ship": ("ship-it", "Finish a change in one go")}
SKIP_DIRS = {"node_modules", ".git", "vendor", ".next", "dist", "build", ".venv", ".trash"}
MAX_DEPTH = 5


def expand(p):
    return Path(os.path.expandvars(os.path.expanduser(p)))


def global_dirs():
    dirs = []
    for t in os.environ.get("SKILLS_TARGETS", "").split(":"):
        if t:
            dirs.append(expand(t))
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        dirs.append(expand(os.environ["CLAUDE_CONFIG_DIR"]) / "skills")
    dirs += [expand("~/.claude/skills"), expand("~/.agents/skills")]
    return dirs


def project_dirs(roots):
    found = []
    for root in roots:
        root = expand(root)
        if not root.is_dir():
            continue
        base_depth = len(root.parts)
        for cur, subdirs, _ in os.walk(root):
            cur_p = Path(cur)
            if len(cur_p.parts) - base_depth >= MAX_DEPTH:
                subdirs[:] = []
            subdirs[:] = [d for d in subdirs if d not in SKIP_DIRS]
            for agent_dir in (".claude", ".agents"):
                cand = cur_p / agent_dir / "skills"
                if agent_dir in subdirs and cand.is_dir():
                    found.append(cand)
    return found


def lock_names(skills_dir, is_global):
    """Skill names the skills CLI manages from this repo for this folder."""
    if is_global:
        lock = expand("~/.agents/.skill-lock.json")
    else:
        lock = skills_dir.parent.parent / "skills-lock.json"
    try:
        data = json.loads(lock.read_text())
    except (OSError, ValueError):
        return set()
    return {
        name
        for name, meta in data.get("skills", {}).items()
        if SOURCE in str(meta.get("source", "")) or SOURCE in str(meta.get("sourceUrl", ""))
    }


def same_tree(a, b):
    cmp = filecmp.dircmp(a, b, ignore=[".DS_Store", "__pycache__"])
    if cmp.left_only or cmp.right_only or cmp.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    if mismatch or errors:
        return False
    return all(same_tree(Path(a) / d, Path(b) / d) for d in cmp.common_dirs)


def classify(path, name, managed):
    ours = SKILLS / name
    if path.is_symlink():
        real = path.resolve()
        if not real.exists():
            return "broken", "dangling link; remove it"
        if real == ours.resolve():
            return "linked", None
    if name in managed:
        return "cli", "managed by the skills CLI; update with `npx skills update`"
    return ("same", "exact copy; safe to delete if the global install covers this") if same_tree(
        path, ours
    ) else ("stale", "differs from this repo")


def check(skills_dir, is_global, results):
    names = {p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()}
    managed = lock_names(skills_dir, is_global)
    rows = []
    for entry in sorted(skills_dir.iterdir()):
        name = entry.name
        if name in names:
            rows.append((name, *classify(entry, name, managed)))
        elif name in RENAMED:
            new, marker = RENAMED[name]
            skill_md = entry / "SKILL.md"
            try:
                text = skill_md.read_text()
            except OSError:
                text = ""
            if marker in text:
                rows.append((name, "renamed", f"old copy of `{new}`; replace it with `{new}`"))
    if is_global and rows:
        present = {r[0] for r in rows}
        for name in sorted(names - present):
            rows.append((name, "missing", "not installed here; run scripts/link.sh or npx skills update -g"))
    if rows:
        results.append((skills_dir, is_global, rows))


def main():
    roots = sys.argv[1:] or ["."]
    seen = set()
    results = []
    for d in global_dirs():
        if d.is_dir() and d.resolve() not in seen:
            seen.add(d.resolve())
            check(d, True, results)
    for d in project_dirs(roots):
        if REPO in d.resolve().parents or d.resolve() in seen:
            continue
        seen.add(d.resolve())
        check(d, False, results)

    bad = {"stale", "renamed", "broken"}
    problems = 0
    for skills_dir, is_global, rows in results:
        print(f"== {skills_dir} ({'global' if is_global else 'project'})")
        for name, status, note in rows:
            print(f"  {status:<8} {name}" + (f"  - {note}" if note else ""))
            problems += status in bad
        fixes = {s for _, s, _ in rows} & (bad | {"same"})
        if fixes:
            if is_global:
                print("  fix: scripts/link.sh --replace " + str(skills_dir)
                      + "   (or: npx skills add nolrm/skills -g)")
            else:
                print("  fix: delete the copies and rely on the global install; move any "
                      "project-only rules into a <project>-<skill> skill first")
    if not results:
        print("No copies of these skills found.")
    print(f"\n{problems} problem(s) found." if problems else "\nAll copies are current.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
