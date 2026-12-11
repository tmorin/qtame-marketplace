#!/usr/bin/env python3
"""Local checks for the QTAM marketplace. Standard library only, no network.

  python3 scripts/validate.py

Exit 0 when every check passes (warnings and the lexical proxy do not fail the run).
"""
import json
import re
import subprocess
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import naming  # noqa: E402

EXPECTED_SKILLS = [
    "qtam", "qtam-vision", "qtam-business", "qtam-information-systems", "qtam-technology",
    "qtam-work-packages", "qtam-course-of-action", "qtam-template-review",
]
PORTABLE_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^(?!.*--)[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")

# Words that must not appear (case-sensitive patterns are marked with (?-i)).
FORBIDDEN_EVERYWHERE = [
    (r"\budemy\b", "Udemy"), (r"\bitil\b", "ITIL"), (r"\bpeoplecert\b", "PeopleCert"),
    (r"(?-i:\b6C\b)", "6C"), (r"(?-i:\bADRs?\b)", "ADR"), (r"architecture decision record", "ADR"),
]
AI_TOOL_NAMES = [
    r"\bclaude\b", r"\banthropic\b", r"\bchatgpt\b", r"\bgpt-?\d", r"\bopenai\b", r"\bcopilot\b",
    r"\bgemini\b", r"\bcursor\b", r"\bcodex\b", r"\bmistral\b", r"\bllama\b", r"\bperplexity\b",
    r"\bheygen\b", r"\bdeepseek\b", r"\bwindsurf\b",
]
PROMISES = [r"save[sd]? time", r"time[- ]saving", r"\bfaster\b", r"\b\d+x\b", r"\bboost", r"productiv",
            r"efficien", r"in minutes", r"instantly"]
# Hosts that ask for an e-mail or an account, or that are promotional.
FORBIDDEN_HOSTS = ["udemy.", "opengroup.org", "mailchimp", "substack", "beehiiv", "convertkit",
                   "forms.gle", "typeform", "linkedin.com", "dev.to", "youtube.", "youtu.be"]
SKILL_LINK_HOSTS = {"creativecommons.org", "c4model.com"}
README_LINK_HOSTS = {"creativecommons.org", "qtam.morin.io"}

errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def rel(p):
    return str(Path(p).relative_to(ROOT))


# ---------------------------------------------------------------- manifests
def check_manifests():
    names = naming.load_names()
    mp = ROOT / ".claude-plugin" / "marketplace.json"
    try:
        market = json.loads(mp.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"marketplace.json: invalid JSON ({e})")
        return None
    for key in ("name", "owner", "plugins"):
        if key not in market:
            err(f"marketplace.json: missing '{key}'")
    if not market.get("owner", {}).get("name"):
        err("marketplace.json: owner.name is required")
    if not re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", market.get("name", "")) or ".." in market.get("name", ""):
        err("marketplace.json: invalid marketplace name")
    known = {"$schema", "name", "owner", "plugins", "description", "version", "metadata",
             "forceRemoveDeletedPlugins", "allowCrossMarketplaceDependenciesOn", "renames"}
    for k in market:
        if k not in known:
            warn(f"marketplace.json: unknown top-level field '{k}'")
    plugins = market.get("plugins", [])
    if len(plugins) != 1:
        err(f"marketplace.json: expected exactly one plugin, found {len(plugins)}")
    entry = plugins[0] if plugins else {}
    src = entry.get("source", "")
    if not isinstance(src, str) or not src.startswith("./") or ".." in src:
        err("marketplace.json: plugin source must be a relative path starting with ./ without ..")
        return None
    pdir = ROOT / src
    pj = pdir / ".claude-plugin" / "plugin.json"
    try:
        plugin = json.loads(pj.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{rel(pj)}: invalid or missing JSON ({e})")
        return None
    if plugin.get("name") != entry.get("name"):
        err("plugin.json name differs from the marketplace entry name")
    for n in (entry.get("name", ""), plugin.get("name", "")):
        if re.match(r"^(claude|anthropic|anthropics|cc-plugin)-", n) or n in {"claude", "anthropic", "claude-code"}:
            err(f"reserved plugin name '{n}'")
    if plugin.get("license") != "CC-BY-NC-4.0":
        err("plugin.json: license must be CC-BY-NC-4.0")
    for p in naming.mismatches():
        err(f"naming.env: {p}")
    for forbidden in ("hooks", "agents", "commands", ".mcp.json", ".lsp.json", "bin", "monitors", "CLAUDE.md"):
        if (pdir / forbidden).exists():
            err(f"plugin must not contain {forbidden} (no hooks, MCP, subagents, commands, executables)")
    for k in ("hooks", "mcpServers", "agents", "commands", "lspServers"):
        if k in plugin or k in entry:
            err(f"manifest must not declare '{k}'")
    print(f"ok  manifests: marketplace '{market['name']}', plugin '{plugin['name']}' {plugin.get('version')}")
    return pdir


# ---------------------------------------------------------------- frontmatter
def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        err(f"{rel(path)}: no frontmatter on the first line")
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        err(f"{rel(path)}: frontmatter not closed")
        return {}, text
    fm, body = text[4:end], text[end + 5:]
    data, parent = {}, None
    for line in fm.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^(\s*)([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            err(f"{rel(path)}: cannot parse frontmatter line: {line!r}")
            continue
        indent, key, value = m.groups()
        value = value.strip()
        if ": " in value and value[:1] not in ("\"", "'"):
            err(f"{rel(path)}: unquoted ': ' in '{key}' breaks strict YAML")
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if indent and parent:
            data[parent][key] = value
        else:
            if value == "":
                data[key], parent = {}, key
            else:
                data[key], parent = value, None
    return data, body


def check_skills(pdir):
    skills_dir = pdir / "skills"
    found = sorted(p.parent for p in skills_dir.glob("*/SKILL.md"))
    names, descriptions = [], {}
    for sdir in found:
        path = sdir / "SKILL.md"
        fm, body = parse_frontmatter(path)
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not NAME_RE.match(name):
            err(f"{rel(path)}: name '{name}' breaks the Agent Skills naming rules")
        if name != sdir.name:
            err(f"{rel(path)}: name '{name}' differs from its folder '{sdir.name}'")
        if not (1 <= len(desc) <= 1024):
            err(f"{rel(path)}: description length {len(desc)} not in 1..1024")
        if "<" in desc or ">" in desc:
            err(f"{rel(path)}: angle brackets in description")
        for k in fm:
            if k not in PORTABLE_KEYS:
                err(f"{rel(path)}: frontmatter key '{k}' is not portable (Agent Skills)")
        if fm.get("license") != "CC-BY-NC-4.0":
            err(f"{rel(path)}: license must be CC-BY-NC-4.0")
        md = fm.get("metadata", {})
        if not isinstance(md, dict) or not md.get("qtam-method-revision") or not md.get("qtam-template-revision"):
            err(f"{rel(path)}: metadata must give qtam-method-revision and qtam-template-revision")
        if len(body.splitlines()) > 500:
            err(f"{rel(path)}: body over 500 lines")
        if "${CLAUDE_" in body:
            err(f"{rel(path)}: uses a ${{CLAUDE_...}} variable; use relative paths for portability")
        for target in re.findall(r"\]\(([^)#\s]+)\)", body):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (sdir / target).exists():
                err(f"{rel(path)}: link to missing file {target}")
        for other in EXPECTED_SKILLS:
            if other != name and other in body and other not in desc and other not in ("qtam",):
                pass  # mentioning other skills in the body is allowed (hand-over)
        names.append(name)
        descriptions[name] = desc
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        err(f"duplicate skill names: {sorted(dupes)}")
    if sorted(names) != sorted(EXPECTED_SKILLS):
        err(f"skills found {sorted(names)} differ from expected {sorted(EXPECTED_SKILLS)}")
    print(f"ok  {len(names)} skills, unique names, portable frontmatter" if not dupes else "")
    for n, d in descriptions.items():
        print(f"    {n:<26} description {len(d):>4} chars")
    return descriptions


# ---------------------------------------------------------------- words and links
def scan_text(path, patterns, label):
    text = path.read_text(encoding="utf-8", errors="replace")
    for pat, name in patterns:
        for m in re.finditer(pat, text, flags=re.I):
            line = text.count("\n", 0, m.start()) + 1
            err(f"{rel(path)}:{line}: forbidden {label} '{name}' ({m.group(0)!r})")


def links(text):
    return re.findall(r"(?:https?://|mailto:)[^\s)\]\[>\"'`]+", text)


def host_of(url):
    m = re.match(r"https?://([^/?#]+)", url)
    return m.group(1).lower() if m else url


def check_words_and_links(pdir):
    skill_files = [p for p in (pdir / "skills").rglob("*") if p.is_file()]
    words = FORBIDDEN_EVERYWHERE + [(p, p.strip("\\b")) for p in AI_TOOL_NAMES]
    promises = [(p, p) for p in PROMISES]
    for p in skill_files:
        scan_text(p, words, "word")
        scan_text(p, promises, "promise")
        for url in links(p.read_text(encoding="utf-8", errors="replace")):
            host = host_of(url)
            if url.startswith("mailto:") or host not in SKILL_LINK_HOSTS:
                err(f"{rel(p)}: external link not allowed in a skill: {url}")
    others = [ROOT / "README.md", ROOT / ".claude-plugin" / "marketplace.json",
              pdir / ".claude-plugin" / "plugin.json", ROOT / "tests" / "triggers.yml"]
    for p in others:
        scan_text(p, FORBIDDEN_EVERYWHERE, "word")
    scan_text(ROOT / "README.md", promises, "promise")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for url in links(readme):
        host = host_of(url)
        if url.startswith("mailto:") or host not in README_LINK_HOSTS:
            err(f"README.md: link not allowed: {url}")
        if host == "qtam.morin.io" and "s=plugin" not in url:
            err(f"README.md: site link without the source parameter s=plugin: {url}")
    for p in [*skill_files, ROOT / "README.md", ROOT / ".claude-plugin" / "marketplace.json",
              pdir / ".claude-plugin" / "plugin.json"]:
        for url in links(p.read_text(encoding="utf-8", errors="replace")):
            if any(h in url.lower() for h in FORBIDDEN_HOSTS):
                err(f"{rel(p)}: forbidden host in {url}")
    for line in readme.splitlines():
        if "marketplace add" in line and "<owner>" not in line and "/" in line:
            warn("README: the marketplace add command names a real owner; check it is decided")
    print(f"ok  forbidden words, promises, and links scanned in {len(skill_files)} skill files and the README"
          if not [e for e in errors if "forbidden" in e or "link" in e] else "")


# ---------------------------------------------------------------- license
def check_license():
    lic = ROOT / "LICENSE"
    if not lic.exists():
        err("LICENSE is missing")
        return
    text = lic.read_text(encoding="utf-8")
    if not text.startswith("Attribution-NonCommercial 4.0 International") or "Section 1 -- Definitions." not in text:
        err("LICENSE does not look like the official CC BY-NC 4.0 legal code")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "CC BY-NC 4.0" not in readme or "at work" not in readme.lower():
        err("README: the license section must name CC BY-NC 4.0 and address use at work")
    if "s=plugin" not in readme:
        err("README: missing the site link with its source parameter")
    print("ok  LICENSE (CC BY-NC 4.0 legal code) and README license notice")


# ---------------------------------------------------------------- vendored copies
def check_vendor():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "vendor.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        err("vendored copies differ from sources/ and shared/:\n" + r.stdout)
    else:
        n = sum(1 for line in r.stdout.splitlines() if line.startswith("ok"))
        print(f"ok  {n} vendored copies match sources/ and shared/ (sha256)")


# ---------------------------------------------------------------- trigger tests
def parse_cases(path):
    cases = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if not s.startswith("- {"):
            continue
        body = s[3:-1] if s.endswith("}") else None
        if body is None:
            err(f"{rel(path)}:{i}: case must be one flow mapping on one line")
            continue
        case = {}
        for m in re.finditer(r'(\w+):\s*("(?:[^"\\]|\\.)*"|[^,]+)\s*(?:,|$)', body):
            k, v = m.group(1), m.group(2).strip()
            case[k] = v[1:-1] if v.startswith('"') else v
        case["line"] = i
        cases.append(case)
    return cases


STOP = set("""a an the and or of to in for on with by from as at is are be it its this that these those
which what when where who how do does not no never use user users wants want when skill qtam template
architecture work section action one each their them they his her your you my our me i we us can
should only all any into than then there here so if but also only like via per under over own
""".split())


def tokens(text):
    out = []
    for w in re.findall(r"[a-z][a-z0-9-]+", text.lower()):
        w = w.strip("-")
        if w in STOP or len(w) < 3:
            continue
        for suf in ("ies", "es", "s", "ing", "ed"):
            if w.endswith(suf) and len(w) - len(suf) >= 4:
                w = w[: -len(suf)]
                break
        out.append(w)
    return out


def positive_part(desc):
    return re.split(r"\bNot for\b", desc)[0]


def check_triggers(descriptions):
    path = ROOT / "tests" / "triggers.yml"
    cases = parse_cases(path)
    valid = set(EXPECTED_SKILLS) | {"none"}
    per = {s: {"positive": 0, "other": 0} for s in EXPECTED_SKILLS}
    for c in cases:
        if c.get("skill") not in valid or c.get("kind") not in {"positive", "negative", "confusion"} or not c.get("prompt"):
            err(f"triggers.yml:{c['line']}: needs skill, kind, prompt with valid values")
            continue
        exp = c.get("expect", c["skill"] if c["kind"] == "positive" else None)
        if exp not in valid:
            err(f"triggers.yml:{c['line']}: expect '{exp}' is not a skill or none")
        c["expect"] = exp
        if c["skill"] in per:
            per[c["skill"]]["positive" if c["kind"] == "positive" else "other"] += 1
    for s, n in per.items():
        if n["positive"] < 4 or n["other"] < 1:
            err(f"triggers.yml: {s} needs at least 4 positive and 1 negative or confusion case (has {n})")
    pairs = {frozenset((c["skill"], c["expect"])) for c in cases if c.get("kind") == "confusion"}
    for a, b in (("qtam-business", "qtam-information-systems"), ("qtam-information-systems", "qtam-technology"),
                 ("qtam-work-packages", "qtam-course-of-action")):
        if frozenset((a, b)) not in pairs:
            err(f"triggers.yml: no confusion case between {a} and {b}")
    print(f"ok  {len(cases)} trigger cases, every skill has positive and negative cases")

    # Description overlap (distinct words shared by two descriptions, positive part only).
    bags = {s: set(tokens(positive_part(d))) for s, d in descriptions.items()}
    print("    description overlap (Jaccard of content words, positive part):")
    worst = 0.0
    for a, b in combinations(sorted(bags), 2):
        j = len(bags[a] & bags[b]) / max(1, len(bags[a] | bags[b]))
        worst = max(worst, j)
        if j >= 0.15:
            print(f"      {a} / {b}: {j:.2f} shared={sorted(bags[a] & bags[b])}")
        if j >= 0.30:
            warn(f"descriptions of {a} and {b} overlap ({j:.2f})")
    print(f"      highest pair: {worst:.2f}")

    # Lexical proxy: route each prompt to the description with the most shared content words.
    df = {}
    for b in bags.values():
        for w in b:
            df[w] = df.get(w, 0) + 1
    hits = total = 0
    misses = []
    for c in cases:
        if c.get("expect") in (None,) or "note" in c and c["expect"] == c["skill"] and c["kind"] == "negative":
            continue  # behaviour cases (trigger then refuse) are not routing cases
        words = set(tokens(c["prompt"]))
        scores = {s: sum(1.0 / df[w] for w in words & bags[s]) for s in bags}
        best = max(scores, key=scores.get)
        guess = best if scores[best] >= 0.5 else "none"
        total += 1
        if guess == c["expect"]:
            hits += 1
        else:
            misses.append(f"      line {c['line']}: expected {c['expect']}, proxy {guess}: {c['prompt']}")
    print(f"    lexical proxy (not the model): {hits}/{total} routed as expected")
    for m in misses:
        print(m)


def main():
    pdir = check_manifests()
    if pdir is None:
        report()
        return
    descriptions = check_skills(pdir)
    check_words_and_links(pdir)
    check_license()
    check_vendor()
    check_triggers(descriptions)
    report()


def report():
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{'FAILED' if errors else 'PASSED'}: {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
