---
name: qtam-vision
description: QTAM action 1, the Architecture Vision section of the Architecture Work Template. Use when the user wants to summarize stakeholder interview notes; sort them into stakeholders, concerns (C-1...), drivers, goals, outcomes, requirements, and principles; build the Stakeholder Map, the Concerns table, or the Motivation view; prepare questions for the next stakeholder interview; describe the scope of the architecture work (breadth, depth, time period, domains); or draft a SMART objective. Drafts with sources; never decides the scope or the objective and never ticks the self-assessment boxes. Not for business vocabulary or glossaries (qtam-business), applications and data (qtam-information-systems), infrastructure or security (qtam-technology), nor for orientation in the method (qtam).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 1: Architecture Vision

Goal of the action: everyone knows what success looks like, and the scope of the analysis is approved before the work begins.

First read [references/conventions.md](references/conventions.md). The rule: the assistant proposes, the practitioner verifies, the stakeholder decides.

## Inputs to ask for

- Interview notes, meeting minutes, or documents (remind the user once to classify and anonymize client data, and to use an approved service).
- The path of the user's Architecture Work Template, if one exists.

## Steps

1. **Summarize and sort** the notes into the two tables of the section (columns in [references/template-section.adoc](references/template-section.adoc)):
   - Stakeholder Map: one line per stakeholder, with drivers, goals, outcomes, and the source of each element in Notes.
   - Concerns: one line per concern, with an identifier (`C-1`, continuing the user's numbering), the stakeholder who raised it, its requirements and principles, and the source in Notes.
   Keep a requirement with its reason (for example a legal obligation). Keep a principle as a principle; do not turn it into a requirement. When two stakeholders contradict each other, keep both lines and flag the tension: resolving it is not the assistant's job.
2. **Prepare interview questions** for what is missing: a goal with no driver, a concern with no requirement, a stakeholder never heard directly.
3. **Motivation view**: optionally propose the list of elements and relations for a diagram; every element must already exist in the two tables.
4. **Scope**: describe what the notes say about breadth, depth, time period, and architecture domains, and list the open questions. Leave the Self-Assessment column untouched. Defining the scope stays human.
5. **SMART objective**: draft one objective marked `AI, unverified`, with the part that matches each criterion, and the questions that would make it measurable and time-bound. Leave the boxes unticked. The objective is negotiated with the stakeholders.

## Checkpoint (human)

- Every element of the motivation view cites its source: who said it, and when, the document, or the practitioner.
- The summary was reread against the raw notes: no condition was lost.
- The stakeholders approve the scope and the objective; the approval is a line of the Change Log, written by the person who records it.

## Typical mistake to catch

A tidy summary drops a condition or merges a principle with a requirement, so a conflict between two stakeholders disappears without anyone deciding. Check each line against the notes: a line without "who said it" goes back to the notes.

## Next

Business vocabulary and business gaps: qtam-business.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method-action.adoc](references/method-action.adoc): the method text for this action and the AI Assistance rules.
- [references/template-section.adoc](references/template-section.adoc): the Template conventions and the Architecture Vision section.

Method and Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
