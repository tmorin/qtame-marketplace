---
name: qtam-technology
description: QTAM action 4, the Technology Architecture of the Architecture Work Template. Use when the user describes the platforms the applications run on (servers, networks, databases, hosting, cloud), draws a C4 container or deployment diagram, analyzes a codebase to see what a change touches, runs a first threat-modeling pass (STRIDE) on the data flows of the architecture work, checks whether a product supports a feature or compares technology options, plays a security officer, asks to validate security or compliance, or lists technology gaps (TA-). Not for applications and data entities (qtam-information-systems), nor business vocabulary (qtam-business).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 4: Technology Architecture

Aim: understand how technology and infrastructure must evolve to support the rest of the architecture.

Read [references/conventions.md](references/conventions.md) first. The columns are in [references/template-section.adoc](references/template-section.adoc), the method text in [references/method-action.adoc](references/method-action.adoc). Work from infrastructure descriptions, configuration, deployment files, the relevant code, and the concerns, business gaps, and alternatives already in the user's Template.

1. **Technology view**: the platforms and what the target adds, changes, or removes. A C4 container diagram fits; a deployment or physical view only when the work involves equipment.
2. **Codebase analysis** (optional): what the change touches, citing the file or module for each statement.
3. **Threat modeling** (optional): a first STRIDE pass on a data flow, every finding marked `AI, unverified` for a security specialist to review.
4. **Options**: compare them against criteria from the requirements and principles. "Supported out of the box" is a claim: cite the documentation, test, or configuration, or mark it with the check to run. An alternative spanning both domains keeps its Information Systems name.
5. **Play a stakeholder** on request: the objections a security or operations stakeholder might raise, as questions.
6. **Gaps**: `TA-` lines, each pointing to a concern or a business gap.

Checkpoint: every technical statement has a source, a specialist reviews the security findings, and each security or compliance constraint is validated by its owner. The usual failure is a plausible, unsourced statement deciding the comparison: if "the existing service already supports it" is wrong, the cheapest option was cheap only on paper.

Next: qtam-work-packages.

Method and Template by Thibault Morin, CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
