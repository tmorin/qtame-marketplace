#!/usr/bin/env python3
"""Copy the dated sources into each skill folder (one self-contained copy per skill).

Inputs (in this repository):
  sources/The-Quick-Technical-Architecture-Method.<rev>.adoc
  sources/The-Architecture-Work-Template.<rev>.adoc
  shared/conventions.md, shared/canvas.md

Outputs: the files listed by plan() under plugins/<plugin>/skills/*/.
The text is copied as written by the author; the only changes are:
  - the :pdf-theme: and :pdf-fontsdir: attributes are dropped (they point to the
    author's render folder);
  - links to the Open Group publications are turned into plain text (those pages
    may ask for an account), the reference names are kept;
  - excerpts get a one-line header comment saying where they come from.

Usage:
  python3 scripts/vendor.py           # write the copies
  python3 scripts/vendor.py --check   # exit 1 if a copy differs (fingerprint check)
No network access, standard library only.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from naming import load_names  # noqa: E402

ACTIONS = {
    # skill: (method heading, template heading)
    "qtam-vision": ("Design the Architecture Vision", "Architecture Vision"),
    "qtam-business": ("Design the Business Architecture", "Business Architecture"),
    "qtam-information-systems": ("Design the Information Systems Architecture", "Information Systems Architecture"),
    "qtam-technology": ("Design the Technology Architecture", "Technology Architecture"),
    "qtam-work-packages": ("Consolidate the Work Packages", "Work Packages"),
    "qtam-course-of-action": ("Design the Course of Action", "Course of Action"),
}


def latest(pattern):
    files = sorted((ROOT / "sources").glob(pattern))
    if len(files) != 1:
        sys.exit(f"vendor: expected exactly one sources/{pattern}, found {len(files)}")
    return files[0]


def clean(text):
    text = re.sub(r"^:pdf-(theme|fontsdir):.*\n", "", text, flags=re.M)
    # link:https://pubs.opengroup.org/...[Label] -> Label
    text = re.sub(r"link:https?://pubs\.opengroup\.org/[^\[\s]*\[([^\]]*)\]", r"\1", text)
    # bibliography entries: "(may require a free Open Group account): https://pubs..." -> ", published by The Open Group"
    text = re.sub(r" \(may require a free Open Group account\): https?://pubs\.opengroup\.org/\S*",
                  ", published by The Open Group", text)
    return text


def attr(text, name):
    m = re.search(rf"^:{name}:\s*(.+)$", text, flags=re.M)
    return m.group(1).strip() if m else "?"


def title(text):
    return re.search(r"^= (.+)$", text, flags=re.M).group(1).strip()


def section(text, level, heading):
    """Return the block starting at a heading of the given level whose title ends with `heading`."""
    marks = "=" * level
    lines = text.splitlines(keepends=True)
    start = None
    for i, line in enumerate(lines):
        m = re.match(rf"^{marks} (.+)$", line.rstrip("\n"))
        if m and m.group(1).strip().endswith(heading):
            start = i
            break
    if start is None:
        sys.exit(f"vendor: heading '{heading}' (level {level}) not found")
    end = len(lines)
    for j in range(start + 1, len(lines)):
        m = re.match(r"^(=+) ", lines[j])
        if m and len(m.group(1)) <= level:
            end = j
            break
    # do not carry an anchor or block attribute that belongs to the next section
    while end > start + 1 and re.match(r"^\[.*\]\s*$", lines[end - 1]):
        end -= 1
    return "".join(lines[start:end]).rstrip() + "\n"


def header(src, what):
    return (f"// {what} of \"{title(src)}\", revision {attr(src, 'revnumber')} ({attr(src, 'revdate')}),\n"
            f"// by {attr(src, 'author')}, licensed under CC BY-NC 4.0.\n"
            f"// Copied by scripts/vendor.py: do not edit here, edit the source and copy again.\n\n")


def with_contents(text, threshold=300):
    """Prefix a long copy with its headings and line numbers, so a reader can jump to one section."""
    lines = text.splitlines()
    if len(lines) <= threshold:
        return text
    heads = [(i, m.group(1), m.group(2)) for i, line in enumerate(lines)
             if (m := re.match(r"^(={2,3}) (.+)$", line))]
    offset = len(heads) + 2  # the comment block added above the text
    toc = ["// Contents (line numbers in this file):"]
    toc += [f"// {i + 1 + offset:>4}  {'  ' * (len(marks) - 2)}{head}" for i, marks, head in heads]
    return "\n".join(toc) + "\n\n" + text


def plan():
    names = load_names()
    skills = ROOT / "plugins" / names["PLUGIN_NAME"] / "skills"
    method = clean(latest("The-Quick-Technical-Architecture-Method.*.adoc").read_text(encoding="utf-8"))
    template = clean(latest("The-Architecture-Work-Template.*.adoc").read_text(encoding="utf-8"))
    conventions = (ROOT / "shared" / "conventions.md").read_text(encoding="utf-8")
    canvas = (ROOT / "shared" / "canvas.md").read_text(encoding="utf-8")

    ai_section = section(method, 2, "AI Assistance")
    tpl_conventions = section(template, 3, "Conventions")

    out = {}
    for skill in ["qtam", *ACTIONS, "qtam-template-review"]:
        out[skills / skill / "references" / "conventions.md"] = conventions
    out[skills / "qtam" / "references" / "method.adoc"] = with_contents(method)
    out[skills / "qtam" / "references" / "canvas.md"] = canvas
    out[skills / "qtam" / "assets" / "architecture-work-template.adoc"] = template
    out[skills / "qtam-template-review" / "references" / "template.adoc"] = with_contents(template)
    for skill, (m_head, t_head) in ACTIONS.items():
        out[skills / skill / "references" / "method-action.adoc"] = (
            header(method, "Excerpt (one action and the AI Assistance section)")
            + section(method, 3, m_head) + "\n" + "[[ai-assistance]]\n" + ai_section)
        out[skills / skill / "references" / "template-section.adoc"] = (
            header(template, "Excerpt (Conventions and one section)")
            + tpl_conventions + "\n" + section(template, 2, t_head))
    return out


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main():
    check = "--check" in sys.argv
    bad = 0
    for path, text in plan().items():
        rel = path.relative_to(ROOT)
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if check:
            if current is None or sha(current) != sha(text):
                print(f"DIFFERS {rel}")
                bad += 1
            else:
                print(f"ok      {rel} {sha(text)[:12]}")
        elif current != text:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"wrote   {rel}")
    if check and bad:
        print(f"{bad} vendored file(s) differ from sources/ and shared/: run python3 scripts/vendor.py")
        sys.exit(1)


if __name__ == "__main__":
    main()
