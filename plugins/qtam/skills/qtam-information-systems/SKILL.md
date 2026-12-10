---
name: qtam-information-systems
description: QTAM action 3, the Information Systems Architecture (applications and data) of the Architecture Work Template. Use when the user maps applications and components or data objects and their relations (C4 system context included); builds the application/data matrix of which application reads or writes which entity; looks for missing, duplicated, or multi-writer data; lists information systems gaps (IS-); or generates, challenges, and compares alternative application designs with criteria, including a request to just pick one. Not for business vocabulary (qtam-business), nor hosting, infrastructure, codebase, or security (qtam-technology).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 3: Information Systems Architecture

Aim: understand the impact of the change on applications and data. Model the strict minimum: the purpose is to find gaps.

Read [references/conventions.md](references/conventions.md) first. The columns are in [references/template-section.adoc](references/template-section.adoc), the method text in [references/method-action.adoc](references/method-action.adoc). Work from inventories, data models, exports, integration documents, and the concerns and business gaps of the user's Template.

1. **Application structure**: applications and components, the data each keeps, what the target adds, changes, or retires. A C4 context diagram can complement or replace it.
2. **Information structure**: key data objects and relations, refining the business Information Map.
3. **Application/data matrix** (optional): read or write per application and entity, each cell sourced. Read it for candidate gaps: an entity with several writers, data held twice, an entity nobody handles.
4. **Gaps**: `IS-` lines, each pointing to a concern or a business gap, with the alternative it belongs to if any. A gap the assistant spots counts only once the system owner, a current document, or a test confirms it.
5. **Alternatives**: include at least one the practitioner had not listed; challenge rather than validate; derive criteria from the Vision's requirements and principles and describe in words how each alternative meets them. Weights and the choice belong to the stakeholders.

Checkpoint: the spotted gaps are confirmed, and the stakeholders weigh the criteria and choose. The usual failure is an inference turned into a gap: a column that only references data is read as duplication, and the "gap" becomes a work package and a cost that one question to the system owner would have avoided.

Next: qtam-technology.

Method and Template by Thibault Morin, CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
