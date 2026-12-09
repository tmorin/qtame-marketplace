---
name: qtam-information-systems
description: QTAM action 3, the Information Systems Architecture section of the Architecture Work Template (applications and data). Use when the user wants to map applications and components and how they are split (Application Structure viewpoint, C4 system or solution context); describe the data objects and their relations (Information Structure viewpoint); build the application/data matrix of which application reads or writes which entity; find missing, duplicated, or multi-writer data; list information systems gaps (IS-1...); or generate, challenge, and compare alternative application designs with criteria and a benchmark. Proposes candidates; a detected gap enters the analysis only once confirmed, and the stakeholders weigh the criteria and choose. Not for business vocabulary (qtam-business), nor servers, hosting, networks, containers, codebase analysis, or threat modeling (qtam-technology).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 3: Information Systems Architecture

Goal of the action: understand the impact of the change on applications and data, and confirm that changes in the other domains matter to the stakeholders.

First read [references/conventions.md](references/conventions.md). The rule: the assistant proposes, the practitioner verifies, the stakeholder decides.

## Inputs to ask for

- Application inventories, data models, exports, integration documentation (classify and anonymize client data; use an approved service).
- The user's Template: Concerns (C-) and business gaps (BA-), which the IS gaps point to.

## Steps

1. **Application structure**: propose the applications and components, the data each keeps, and what the target adds, changes, or retires. C4 context diagrams can complement or replace the viewpoint. Model the strict minimum: the purpose is to find gaps.
2. **Information structure**: the key data objects and their relations, as a refinement of the business Information Map.
3. **Application/Data Matrix** (optional): applications in rows, entities in columns, read or write in each cell, each cell with its source. Read it for candidate gaps: an entity written by several applications, data held twice, an entity no application handles.
4. **Gap Analysis**: one line per gap, `IS-1` onwards, with the alternative if any, and the concern (`C-...`) or business gap (`BA-...`) it answers. Every gap the assistant spots stays `AI, unverified` until the system owner, an up-to-date document, or a test confirms it.
5. **Alternatives**: generate alternatives, including at least one the practitioner had not listed. Challenge a design by asking what is missing or what contradicts a constraint, never by validating it. Propose criteria derived from the requirements and principles of the Vision; leave the Weight column to the stakeholders; describe how each alternative meets each criterion in words, marked `AI, unverified`. Never fill the Retained Alternative, Validated By, or Date: that is the stakeholders' decision.

## Checkpoint (human)

- A gap spotted by the assistant enters the analysis only once confirmed.
- The stakeholders weigh the criteria and choose the alternative; the retained alternative names the stakeholder who validated it.

## Typical mistake to catch

An inference becomes a gap: a column that only references data is read as duplicated data, and the "gap" would turn into a work package and a cost. One question to the system owner settles it.

## Next

Platforms, infrastructure, security: qtam-technology.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method-action.adoc](references/method-action.adoc): the method text for this action and the AI Assistance rules.
- [references/template-section.adoc](references/template-section.adoc): the Template conventions and the Information Systems Architecture section.

Method and Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
