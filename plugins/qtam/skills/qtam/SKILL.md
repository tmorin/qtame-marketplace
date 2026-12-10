---
name: qtam
description: Entry point of QTAM, the Quick Technical Architecture Method. Use when the user mentions QTAM, the Architecture Work Template or the Architecture Work Canvas without naming one action; asks how the six actions fit together, where their architecture work stands, or what to do next; wants a blank Template created in their project; wants to fill the one-page Canvas; or asks how to use an AI assistant in architecture work. Not for the work of one action (qtam-vision to qtam-course-of-action) nor for reviewing a filled Template (qtam-template-review).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM: entry point

Orient, then hand over: keep answers short and leave the work of an action to its skill. Read [references/conventions.md](references/conventions.md) before proposing any content.

The method has six actions, done in order and revisited when new information arrives:

| # | Action | Template section and skill |
| --- | --- | --- |
| 1 | Design the Architecture Vision | Architecture Vision, qtam-vision |
| 2 | Design the Business Architecture | Business Architecture, qtam-business |
| 3 | Design the Information Systems Architecture | Information Systems Architecture, qtam-information-systems |
| 4 | Design the Technology Architecture | Technology Architecture, qtam-technology |
| 5 | Consolidate the Work Packages | Work Packages, qtam-work-packages |
| 6 | Design the Course of Action | Course of Action, qtam-course-of-action |

Depending on the request:

- **Explain the method**: answer from [references/method.adoc](references/method.adoc), reading only the part needed (one `===` heading per action, the assistant's rules under AI Assistance).
- **Start a work**: copy [assets/architecture-work-template.adoc](assets/architecture-work-template.adoc) to a path the user chooses (suggest `docs/architecture-work.adoc`); tell them to set the title, their own revision and date, and remove the template revision note.
- **Report progress** on a filled Template: per section, empty (only `#...#` placeholders), started, or filled, and which checkpoints the Change Log records; then the next action and its skill. Judging quality is qtam-template-review's job.
- **Canvas**: follow [references/canvas.md](references/canvas.md).
- **Hand over**: name the skill for the next step and what to bring (notes, documents, the Template path).

Method, Template, and Canvas by Thibault Morin, CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
