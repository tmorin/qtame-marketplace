# QTAM skills for AI assistants

Skills for the **Quick Technical Architecture Method (QTAM)**: a light, step-by-step approach to technical architecture, from the vision of a change to the plan that delivers it, documented in the **Architecture Work Template**.

The plugin is optional. The method needs no tool, and the skills are independent of any training material: everything they need (the method, the template, the conventions) is inside each skill folder.

## The rule

**The assistant proposes, the practitioner verifies, the stakeholder decides.**

- Every element the assistant proposes cites its source, or carries the marker `AI, unverified` until a person has checked it.
- The assistant never fills an effort, a likelihood, an impact, or the weight of a criterion, and never ticks a self-assessment box of the Template.
- The assistant informs; it does not act: no message sent, no ticket opened, nothing marked "approved".
- Each action ends with a checkpoint done by a person and recorded in the Change Log of the Template.

## The eight skills

| Skill | What it does |
| --- | --- |
| `qtam` | Entry point: explains the six actions, creates a blank Template in your project, reports where your work stands, fills the one-page Canvas, and points to the right skill. Never runs a long task. |
| `qtam-vision` | Action 1, Architecture Vision: interview notes sorted into stakeholders, concerns, drivers, goals, requirements, and principles, with sources; interview questions; scope and SMART objective drafted, never decided. |
| `qtam-business` | Action 2, Business Architecture: business vocabulary with a source per term, synonyms raised as questions, Information Map, business gaps linked to concerns. |
| `qtam-information-systems` | Action 3, Information Systems Architecture: applications, data objects, application/data matrix, candidate gaps confirmed before they count, alternatives challenged, criteria left for stakeholders to weigh. |
| `qtam-technology` | Action 4, Technology Architecture: platforms, containers and deployment, codebase analysis, a first threat-modeling pass for a specialist to review, options compared with a source for every claim. |
| `qtam-work-packages` | Action 5, Work Packages: gaps consolidated into work packages, no orphan gap, optional groups, dependencies; the Effort column stays for the people who will do the work. |
| `qtam-course-of-action` | Action 6, Course of Action: phases checked against dependencies, deliverables, candidate risks; likelihood, impact, owners, and approval stay human. |
| `qtam-template-review` | Read-only review of your filled Template: provenance, identifiers, the chain concern → gap → work package → phase, figures and boxes only people may fill, checkpoints. Reports; never edits. |

The skills do not call each other. You move from one action to the next yourself, and the only shared state is your own filled Template, in your own repository.

## Installation

In Claude Code:

```
/plugin marketplace add <owner>/qtame-marketplace
/plugin install qtam@qtame-marketplace
```

Replace `<owner>` with the GitHub account that hosts this repository.

The skills follow the Agent Skills format (`SKILL.md` with `name` and `description`, references in relative paths). With another assistant that reads Agent Skills, copy the folders of `plugins/qtam/skills/` where that assistant looks for skills. Each folder is self-contained.

## Limits

- The skills contain only text: no hooks, no scripts run on your machine, no server, no subagent.
- They send nothing anywhere. Your assistant's own service still processes what you give it: classify interview notes, documents, and code first, use only a service your organization has approved, and anonymize when needed.
- An assistant can drop a condition, merge two terms, or state a fact without a source. The checkpoints are there to catch it; they work only if a person does them.
- The skills do not replace stakeholders, specialists (security, compliance), or the people who estimate the work.
- The skills come with no promise about time or cost.

## Versions

| Source | Revision |
| --- | --- |
| Quick Technical Architecture Method | 0.3 (`sources/The-Quick-Technical-Architecture-Method.0.3.adoc`) |
| Architecture Work Template | 0.4 (`sources/The-Architecture-Work-Template.0.4.adoc`) |
| Architecture Work Canvas | 0.2 (tile questions in `shared/canvas.md`) |

The method, the template, and the Canvas are also published, with their rendered versions, at https://qtam.morin.io/?s=plugin.

## License

The method, the template, the Canvas, and these skills are © Thibault Morin and licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. The full text is in [LICENSE](LICENSE).

- You may use, share, and adapt them for non-commercial purposes, with attribution and a link to the license.
- Use at work: the license is about the purpose of the use, not about who uses it. A use primarily intended for commercial advantage or monetary compensation is not covered, for example reselling the skills, bundling them into a paid product or service, or delivering paid client work with them. If your use at work may be commercial, ask the author for permission first. This note is not legal advice; the license text prevails.

## Maintenance

- `naming.env` is the one place for the marketplace name, the plugin name, and the GitHub owner. After changing it: `python3 scripts/naming.py --apply`.
- `sources/` holds dated copies of the method and the template; `shared/` holds the conventions and the Canvas questions. `python3 scripts/vendor.py` copies them into each skill folder; `--check` compares the copies by fingerprint.
- `python3 scripts/validate.py` runs every local check (JSON, frontmatter, names, forbidden words and links, license, copies, trigger tests). It uses the Python standard library only and no network.
- `tests/triggers.yml` lists requests that should and should not trigger each skill. Run them by hand in a fresh session before a release.
