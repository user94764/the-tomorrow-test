"""Render both paste-in prompts and verify the repository. Python 3.10+, stdlib only."""

import argparse
import difflib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OUTPUTS = {"general-learning": "learning.md", "psyc-learning": "psyc-learning.md"}
RESOURCES = {
    "general-learning": ["learning-science-principles.md"],
    "psyc-learning": ["paper-critique-rubric.md", "experimental-design-checklist.md"],
}
LINK = re.compile(r"\]\(([^)\s]+)\)")
CORE_START = "<!-- core:start -->"
CORE_END = "<!-- core:end -->"
REF_START = "<!-- resources:start -->"
REF_END = "<!-- resources:end -->"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def split_once(text: str, start: str, end: str) -> tuple[str, str, str]:
    require(text.count(start) == text.count(end) == 1, f"Expected one pair of {start} markers")
    before, rest = text.split(start)
    require(end in rest, f"Misordered markers for {start}")
    middle, after = rest.split(end)
    return before, middle, after


def read(path: Path) -> str:
    require(path.is_file(), f"Missing {path.relative_to(ROOT)}")
    data = path.read_text(encoding="utf-8")
    require(data.strip(), f"Empty {path.relative_to(ROOT)}")
    return data


def body_of(name: str, text: str) -> str:
    # This project deliberately uses a narrow, JSON-quoted subset of YAML.
    header, delimiter, body = text.partition("\n---\n")
    fields = header.splitlines()
    require(delimiter and len(fields) == 3 and fields[:2] == ["---", f"name: {name}"],
            f"{name} must have name, then description, in YAML frontmatter")
    require(fields[2].startswith("description: "), f"Missing description for {name}")
    description = json.loads(fields[2].removeprefix("description: "))
    require(isinstance(description, str) and 0 < len(description.strip()) <= 1024,
            f"Invalid description for {name}")
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64,
            f"Invalid skill name {name}")
    require(len(body.splitlines()) < 500, f"Keep {name} under the project limit of 500 lines")
    instructions, resources, tail = split_once(body, REF_START, REF_END)
    require(not tail.strip(), f"Place all instructions before the resources in {name}")
    for filename in RESOURCES[name]:
        read(SKILLS / name / "references" / filename)
        require(f"](references/{filename})" in resources, f"Missing resource link to {filename}")
    prefix, shared, extension = split_once(instructions, CORE_START, CORE_END)
    require(shared.strip() and prefix.strip().startswith("# "), f"Missing title or core in {name}")
    prompt = "\n\n".join(s.strip() for s in (prefix, shared, extension) if s.strip()) + "\n"
    require("<!--" not in prompt and "references/" not in prompt and "SKILL.md" not in prompt,
            f"Nonportable instruction in {name}")
    return prompt


def render() -> dict[Path, str]:
    general, psyc = [SKILLS / name / "SKILL.md" for name in OUTPUTS]
    master = read(general)
    _, core, _ = split_once(master, CORE_START, CORE_END)
    intro, _, extension = split_once(read(psyc), CORE_START, CORE_END)
    specialized = intro + CORE_START + core + CORE_END + extension
    result = {psyc: specialized}
    for name, text in zip(OUTPUTS, (master, specialized)):
        result[ROOT / OUTPUTS[name]] = body_of(name, text)
    return result


def check_docs() -> None:
    for required in ("README.md", "LICENSE", "CONTRIBUTING.md", "examples/demo-general-learning.md",
                     "examples/demo-psyc-learning.md", "evals/README.md"):
        read(ROOT / required)
    for page in sorted(ROOT.rglob("*.md")):
        if ".git" in page.parts:
            continue
        for link in LINK.findall(read(page)):
            url = urlsplit(link)
            if url.scheme or not url.path:
                continue
            dest = (page.parent / unquote(url.path)).resolve()
            require(dest.is_relative_to(ROOT) and dest.exists(),
                    f"Broken local link in {page.relative_to(ROOT)} -> {link}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    args = parser.parse_args()
    stale = False
    for path, expected in render().items():
        actual = path.read_text(encoding="utf-8") if path.exists() else ""
        if expected == actual:
            continue
        rel = str(path.relative_to(ROOT))
        if args.check:
            stale = True
            diff = difflib.unified_diff(actual.splitlines(), expected.splitlines(),
                                        fromfile=rel, tofile=f"{rel} (expected)", lineterm="")
            print("\n".join(diff), file=sys.stderr)
        else:
            path.write_text(expected, encoding="utf-8", newline="\n")
            print(f"Updated {rel}")
    if stale:
        print("Run python3 tools/build.py and review the diff.", file=sys.stderr)
        return 1
    check_docs()
    print("OK: both skill headers, shared instructions, references, paste-in prompts and local links.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(f"Check failed: {error}")
