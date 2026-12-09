---
name: qtam
description: Entry point of the Quick Technical Architecture Method (QTAM). Use when the user mentions QTAM, the Architecture Work Template or the Architecture Work Canvas without naming one action; asks how the six actions fit together, where their architecture work stands, or what to do next; wants a blank Architecture Work Template created in their project; wants to fill the one-page Canvas; or asks how an AI assistant should be used in architecture work. Reads the user's Template, reports progress per action, and points to the right skill. Sets the rule "the assistant proposes, the practitioner verifies, the stakeholder decides". Not for the detailed work of one action (qtam-vision, qtam-business, qtam-information-systems, qtam-technology, qtam-work-packages, qtam-course-of-action) nor for reviewing or auditing a filled Template (qtam-template-review).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM: entry point

Light guide to the Quick Technical Architecture Method. Keep every answer short: orient, then hand over. Never run a long task here (no full analysis, no bulk filling of the Template).

## The rule

The assistant proposes, the practitioner verifies, the stakeholder decides. Read [references/conventions.md](references/conventions.md) before proposing any content: provenance marker `AI, unverified`, identifiers, figures the assistant never fills, client data.

## What to do

1. **Explain the method** when asked: six actions, done in order and revisited when new information arrives.

   | # | Action | Template section | Skill |
   | --- | --- | --- | --- |
   | 1 | Design the Architecture Vision | Architecture Vision | qtam-vision |
   | 2 | Design the Business Architecture | Business Architecture | qtam-business |
   | 3 | Design the Information Systems Architecture | Information Systems Architecture | qtam-information-systems |
   | 4 | Design the Technology Architecture | Technology Architecture | qtam-technology |
   | 5 | Consolidate the Work Packages | Work Packages | qtam-work-packages |
   | 6 | Design the Course of Action | Course of Action | qtam-course-of-action |

   For details, read [references/method.adoc](references/method.adoc) (the full method).

2. **Start a new architecture work** when asked: copy [assets/architecture-work-template.adoc](assets/architecture-work-template.adoc) to the path the user chooses (ask; suggest `docs/architecture-work.adoc`). Then tell the user to replace the title with the name of the initiative, set their own revision and date, and remove the template revision note. If the user wants an `AGENTS.md` note for other assistants, propose its text (path of the Template, the rule, the `AI, unverified` marker) and write it only after the user agrees.

3. **Report progress** when the user points to a filled Template: for each of the six sections, say whether it is empty (only `#...#` placeholders), started, or filled, and which checkpoint lines exist in the Change Log. Then propose the next action and its skill. Do not judge quality here: a review is the job of qtam-template-review.

4. **Canvas mode** when the user wants the one-page Canvas: follow [references/canvas.md](references/canvas.md). The Canvas has tiles for actions 1, 2, 5, and 6 only.

5. **Hand over**: name the skill that fits the user's next step, and what the user should bring (notes, documents, the Template path).

## Limits

- No figures: never fill an effort, a likelihood, an impact, or a weight, and never tick a self-assessment box.
- No decision: scope, objective, retained alternative, priorities, risk acceptance, and plan approval belong to the stakeholders.
- No action outside the user's files: no messages, tickets, or changes to other systems.
- The method needs no tool; the assistant is optional.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method.adoc](references/method.adoc): the Quick Technical Architecture Method, revision 0.3.
- [references/canvas.md](references/canvas.md): Canvas tiles, questions, and their Template sections.
- [assets/architecture-work-template.adoc](assets/architecture-work-template.adoc): blank Architecture Work Template, revision 0.4.

Method, Template, and Canvas by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
