"""Check the distributed playbook, including when imported as a subtree."""

import posixpath
import re
import stat
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).absolute().parents[1]
SKILLS = ".agents/skills"
ASSIGN = f"{SKILLS}/assign-work"
REVIEW = f"{SKILLS}/review-change"
ROOT_DOCS = {"AGENTS", "CLAUDE", "PROJECT", "README"}
RULES = {"coordination", "delivery", "maintenance", "tools", "verification"}
ROUTES = {
    "README": {"AGENTS", "templates/profile"},
    "AGENTS": {f"rules/{rule}" for rule in RULES} | {
        f"{ASSIGN}/SKILL", f"{REVIEW}/SKILL", "templates/spec",
    },
    f"{ASSIGN}/SKILL": {"templates/assignment"},
    f"{REVIEW}/SKILL": {"templates/review"},
}
LINK = re.compile(r'(?<!\\)(!?)\[[^]]+\]\(([^)\s]+)(?: +"[^"]*")?\)')
HEADING = re.compile(r"^#{1,6}\s+(.+)")


def inventory(directory):
    """Walk only kit directories. Never open a path taken from Markdown."""
    for path in directory.iterdir():
        name = path.relative_to(ROOT).as_posix()
        folder = name in {"rules", "templates", ".agents", SKILLS, ASSIGN, REVIEW, "checks"}
        document = path.suffix == ".md" and (
            posixpath.dirname(name) in {"rules", "templates", ASSIGN, REVIEW}
            or name.removesuffix(".md").removesuffix(".ru") in ROOT_DOCS
        )
        if not (folder or document or name == "checks/check.py"):
            continue
        info = path.lstat()
        reparse = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        if stat.S_ISLNK(info.st_mode) or reparse:
            raise ValueError(f"{name} is a symlink or reparse point")
        if folder and stat.S_ISDIR(info.st_mode):
            yield from inventory(path)
        elif not folder and stat.S_ISREG(info.st_mode):
            yield name


def body(name, text):
    """Skip skill metadata and code examples, preserving line numbers."""
    visible = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    lines = visible.splitlines()
    start = 0
    if name.startswith(SKILLS + "/") and posixpath.basename(name) in ("SKILL.md", "SKILL.ru.md"):
        if lines[:1] != ["---"] or "---" not in lines[1:]:
            raise ValueError(f"{name} needs skill front matter")
        start = lines.index("---", 1) + 1
        fields = lines[1:start - 1]
        for key in ("name", "description"):
            values = [s.split(":", 1)[1].strip() for s in fields if s.startswith(key + ":")]
            if len(values) != 1 or not values[0].strip("'\" ") or values[0].startswith("#"):
                raise ValueError(f"{name} needs one nonempty skill {key}")
            if key == "name" and values[0] != name.split("/")[-2]:
                raise ValueError(f"{name} skill name must match its directory")

    fence = ""
    for number, line in enumerate(lines[start:], start + 1):
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = ""
        elif match := re.match(r"^ {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
        elif line.strip():
            yield number, re.sub(r"(`+).*?\1", "code", line)


def headings(lines):
    """Plain ATX headings, including Cyrillic, as used in the kit."""
    for _, line in lines:
        if match := HEADING.match(line):
            yield re.sub(r"[^\w -]", "", match[1].strip().lower()).replace(" ", "-")


def check():
    files = set(inventory(ROOT))
    docs = {
        name: list(body(name, (ROOT / name).read_text(encoding="utf-8-sig")))
        for name in sorted(files) if name.endswith(".md")
    }
    errors = [f"Missing {root}.md" for root in sorted(ROOT_DOCS) if root + ".md" not in docs]
    routes = {}
    for name, lines in docs.items():
        if name.endswith(".ru.md"):
            other = name.removesuffix(".ru.md") + ".md"
        else:
            other = name.removesuffix(".md") + ".ru.md"
        routes[name] = set()
        switch = False
        for number, line in lines:
            for image, dest in LINK.findall(line):
                if re.match(r"^(?:https?://|mailto:)", dest, re.I):
                    continue
                path, _, anchor = dest.partition("#")
                path = unquote(path.partition("?")[0])
                relative = posixpath.join(posixpath.dirname(name), path)
                target = posixpath.normpath(relative) if path else name
                if target not in files:
                    errors.append(f"{name}:{number} missing or unsafe target {dest}")
                    continue
                if anchor and target in docs and unquote(anchor) not in headings(docs[target]):
                    errors.append(f"{name}:{number} missing heading {dest}")
                if not image:
                    if number == lines[0][0] and target == other:
                        switch = True
                    routes[name].add(target)
        if not switch:
            errors.append(f"{name} needs a language switch to {other} at the top")

    for suffix in (".md", ".ru.md"):
        adapter = "CLAUDE" + suffix
        directive = "@AGENTS" + suffix
        if not any(line.strip() == directive for _, line in docs.get(adapter, [])):
            errors.append(f"{adapter} needs {directive}")
        for source, targets in ROUTES.items():
            for target in sorted(targets):
                if target + suffix not in routes.get(source + suffix, set()):
                    errors.append(f"{source}{suffix} needs a direct link to {target}{suffix}")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Checked {len(docs) // 2} document pairs, local links, routes and skill metadata.")


if __name__ == "__main__":
    try:
        check()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
