---
name: qtam-business
description: QTAM action 2, the Business Architecture section of the Architecture Work Template. Use when the user wants to build or consolidate the business vocabulary (the Definitions table, with a source for each term) from documents or interviews; spot synonyms or a word used with two meanings; draw the baseline and target Information Map of business terms and how they relate; describe the optional Organization or Product viewpoints (teams, roles, responsibilities, offers, services, channels); or list business gaps (BA-1...) between baseline and target, each linked to a concern. Proposes; the vocabulary belongs to the business and is validated by a business stakeholder. Not for data objects, databases, or the application/data matrix (qtam-information-systems), stakeholder concerns or interviews (qtam-vision), nor work packages (qtam-work-packages).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 2: Business Architecture

Goal of the action: a small set of views of the business landscape (baseline, target, or both) to understand what must change and how the change affects the business.

First read [references/conventions.md](references/conventions.md). The rule: the assistant proposes, the practitioner verifies, the stakeholder decides.

## Inputs to ask for

- Business documents, process descriptions, interview notes (classify and anonymize client data; use an approved service).
- The user's Template, in particular the Concerns table of the Architecture Vision (the gaps point to it).

## Steps

1. **Definitions**: one line per term, written the way the business says it, with its source (document or person, and when) in the Source column. Start with the few words that come up everywhere. Prefer the business word over the system word (a system's "user" is not necessarily the business's "customer" or "learner").
2. **Synonyms and double meanings**: list them as questions for a business stakeholder. Never merge two terms silently.
3. **Information Map**: propose the terms and their relations for the baseline and the target; every term must exist in the Definitions table.
4. **Optional views**, only when the change needs them: Organization (who holds which responsibility, what moves between baseline and target) and Product (what is offered, which services, agreements, and channels it relies on, which exist and which are missing).
5. **Gap Analysis**: one line per gap, `BA-1` onwards, baseline versus target, with the concerns it answers (`C-...`) and the source in Notes. A gap the assistant proposes stays `AI, unverified` until confirmed.

## Checkpoint (human)

- A business stakeholder validates the vocabulary; the validation is a line of the Change Log.
- Each term keeps its source in the Definitions table.
- A gap proposed by the assistant enters the analysis only once confirmed.

## Typical mistake to catch

The vocabulary of the systems replaces the vocabulary of the business: the word chosen comes from the longest document, not from the person who owns its meaning, and two terms are merged when the distinction was the point.

## Next

Applications and data: qtam-information-systems.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method-action.adoc](references/method-action.adoc): the method text for this action and the AI Assistance rules.
- [references/template-section.adoc](references/template-section.adoc): the Template conventions and the Business Architecture section.

Method and Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
