---
name: qtam-technology
description: QTAM action 4, the Technology Architecture section of the Architecture Work Template. Use when the user wants to describe the platforms the applications run on (servers, networks, databases, middleware, hosting, cloud), draw a C4 container or deployment diagram or the optional Physical viewpoint for equipment; analyze a codebase to see what the change touches; run a first threat-modeling pass (STRIDE, DREAD) for a specialist to review; compare technology options with criteria; play a security officer to anticipate objections; or list technology gaps (TA-1...). Every technical statement cites a source or stays unverified; validating a security or compliance constraint stays human. Not for mapping applications to data entities or application alternatives (qtam-information-systems), nor business vocabulary (qtam-business).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 4: Technology Architecture

Goal of the action: understand how technology and infrastructure must evolve, and confirm that these changes support the rest of the architecture and matter to the stakeholders.

First read [references/conventions.md](references/conventions.md). The rule: the assistant proposes, the practitioner verifies, the stakeholder decides.

## Inputs to ask for

- Infrastructure descriptions, configuration, deployment files, the codebase or its relevant part (classify client data and code; use an approved service; anonymize when needed).
- The user's Template: Concerns (C-), business gaps (BA-), and the retained or open alternatives of the Information Systems Architecture.

## Steps

1. **Technology view**: the platforms, what the target adds, changes, or removes. A C4 container diagram fits here. Use the Physical viewpoint or a C4 deployment diagram only when the work involves equipment.
2. **Codebase analysis** (optional): what the change touches in the code. Cite the file, module, or version for every statement.
3. **Threat modeling** (optional): a first STRIDE pass on a data flow; DREAD only as a rough aid, it is subjective. Mark every finding `AI, unverified`: a specialist reviews the security findings.
4. **Options**: compare technology options against criteria taken from the requirements and principles. "Supported out of the box" is a claim: give its source (versioned documentation, a test, a configuration) or mark it `AI, unverified` with the check to run. Leave the Weight column, Retained Alternative, Validated By, and Date to the stakeholders. An alternative that spans both domains keeps the name used in the Information Systems Architecture.
5. **Play a stakeholder** on request: raise the objections a security or operations stakeholder might raise, to prepare a meeting. These are questions, not their answers.
6. **Gap Analysis**: one line per gap, `TA-1` onwards, with the alternative if any, and the concern or business gap it answers.

## Checkpoint (human)

- Each technical statement cites its source.
- A specialist reviews the security findings; the review is a line of the Change Log.
- A security or compliance constraint is validated by the person who owns it.

## Typical mistake to catch

A plausible statement with no source decides the comparison: if "the existing service already supports it" is wrong, the cheapest option was cheap only on paper.

## Next

Turn the gaps into work packages: qtam-work-packages.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method-action.adoc](references/method-action.adoc): the method text for this action and the AI Assistance rules.
- [references/template-section.adoc](references/template-section.adoc): the Template conventions and the Technology Architecture section.

Method and Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
