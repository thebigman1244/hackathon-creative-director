"""Find candidate SKILL.md files without executing them. Prefer the active host catalog."""
import argparse
import json
import os
from pathlib import Path
import re

ROLES = {
    "draft": ("copywriting",), "edit": ("copy-editing",),
    "ui": ("frontend-design",),
    "critique": ("anti-ai-slop", "unslop", "no-slop-ui", "ui-anti-slop-codex"),
    "image": ("imagegen",), "motion": ("runway",),
    "remotion": ("remotion-best-practices",),
    "chatcut": ("chatcut-plugin-basics", "create-motion-graphics", "export"),
    "video": ("video-understanding",)
}


def matches(root, names):
    # Directory names may be generated IDs or include a plugin namespace.
    # Read only metadata in one level of each trusted active root.
    if root.name == "uninstalled":
        return
    for path in sorted(root.glob("*/SKILL.md")):
        try:
            with path.open(encoding="utf-8-sig") as stream:
                header = stream.read(4096)
            frontmatter = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---(?:[ \t]*(?:\r?\n|$))",
                                   header, re.S)
            if not frontmatter:
                continue
            name = re.search(r"(?m)^name:[ \t]*([^\r\n]+)", frontmatter[1])
            if not name:
                continue
            value = name[1].strip()
            if value[:1] in ("'", '"'):
                end = value.find(value[0], 1)
                if end < 0 or (value[end + 1:].strip() and not value[end + 1:].lstrip().startswith("#")):
                    continue
                value = value[1:end]
            else:
                value = value.split("#", 1)[0].strip()
            if value.split(":")[-1] in names:
                yield str(path.resolve())
        except (OSError, UnicodeError):
            continue


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("role", choices=[*ROLES, "all"])
    cli.add_argument("roots", nargs="*", type=Path, help="additional trusted active skill roots from the catalog")
    args = cli.parse_args()
    home = Path.home()
    base = Path(os.environ.get("CODEX_HOME") or home / ".codex") / "skills"
    roots = [*args.roots, base, base / ".system", base / "remote-skills", home / ".agents" / "skills"]
    print(json.dumps({k: sorted({p for root in roots for p in matches(root, names)})
                      for k, names in ROLES.items() if args.role in ("all", k)}, indent=2))
