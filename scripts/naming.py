#!/usr/bin/env python3
"""Names of the marketplace, the plugin, and the GitHub owner, kept in naming.env.

  python3 scripts/naming.py           # print the names and whether the files agree
  python3 scripts/naming.py --apply   # rewrite marketplace.json, plugin.json, the plugin
                                      # folder, and the README to match naming.env
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
README = ROOT / "README.md"


def load_names():
    names = {}
    for line in (ROOT / "naming.env").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            key, _, value = line.partition("=")
            names[key.strip()] = value.strip()
    for key in ("MARKETPLACE_NAME", "PLUGIN_NAME", "GITHUB_OWNER"):
        if not names.get(key):
            sys.exit(f"naming.env: {key} is missing")
    return names


def current_names():
    data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    readme = README.read_text(encoding="utf-8")
    m = re.search(r"/plugin marketplace add (\S+)/(\S+)", readme)
    return {
        "MARKETPLACE_NAME": data["name"],
        "PLUGIN_NAME": data["plugins"][0]["name"],
        "GITHUB_OWNER": m.group(1) if m else None,
    }


def mismatches():
    want, have = load_names(), current_names()
    problems = [f"{k}: naming.env says {want[k]!r}, files say {have[k]!r}" for k in want if want[k] != have.get(k)]
    plugin_json = ROOT / "plugins" / want["PLUGIN_NAME"] / ".claude-plugin" / "plugin.json"
    if not plugin_json.exists():
        problems.append(f"missing {plugin_json.relative_to(ROOT)}")
    elif json.loads(plugin_json.read_text(encoding="utf-8"))["name"] != want["PLUGIN_NAME"]:
        problems.append("plugin.json name differs from PLUGIN_NAME")
    return problems


def apply():
    want, have = load_names(), current_names()
    old_plugin_dir = ROOT / "plugins" / have["PLUGIN_NAME"]
    new_plugin_dir = ROOT / "plugins" / want["PLUGIN_NAME"]
    if old_plugin_dir != new_plugin_dir:
        old_plugin_dir.rename(new_plugin_dir)
    data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    data["name"] = want["MARKETPLACE_NAME"]
    data["plugins"][0]["name"] = want["PLUGIN_NAME"]
    data["plugins"][0]["source"] = f"./plugins/{want['PLUGIN_NAME']}"
    MARKETPLACE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    pj = new_plugin_dir / ".claude-plugin" / "plugin.json"
    pdata = json.loads(pj.read_text(encoding="utf-8"))
    pdata["name"] = want["PLUGIN_NAME"]
    pj.write_text(json.dumps(pdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    readme = README.read_text(encoding="utf-8")
    readme = readme.replace(f"{have['GITHUB_OWNER']}/{have['MARKETPLACE_NAME']}",
                            f"{want['GITHUB_OWNER']}/{want['MARKETPLACE_NAME']}")
    readme = readme.replace(f"{have['PLUGIN_NAME']}@{have['MARKETPLACE_NAME']}",
                            f"{want['PLUGIN_NAME']}@{want['MARKETPLACE_NAME']}")
    readme = re.sub(rf"(?<![\w-]){re.escape(have['MARKETPLACE_NAME'])}(?![\w-])", want["MARKETPLACE_NAME"], readme)
    README.write_text(readme, encoding="utf-8")
    print("applied:", want)


if __name__ == "__main__":
    if "--apply" in sys.argv:
        apply()
    problems = mismatches()
    print("names:", load_names())
    for p in problems:
        print("MISMATCH", p)
    sys.exit(1 if problems else 0)
