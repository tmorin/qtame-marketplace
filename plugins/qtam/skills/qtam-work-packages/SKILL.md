---
name: qtam-work-packages
description: QTAM action 5, the Work Packages section of the Architecture Work Template. Use when the user wants a gap analysis across all domains, consolidating the gaps of the business, information systems, and technology architectures (BA-, IS-, TA-) into work packages (WP-1...); check that every gap is covered by a work package and none is orphaned; propose optional groups of work packages (GR-1...) by impacted component or nature of work; list the actions per work package; or detect which work package depends on which for the Action List. Never fills the Effort column and never assigns people: the effort is estimated by those who will do the work. Not for ordering work packages into phases, a roadmap, milestones, or risks (qtam-course-of-action), nor for finding new gaps inside one domain (qtam-business, qtam-information-systems, qtam-technology).
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 5: Work Packages

Goal of the action: turn the analysis into units of work that fill the gaps, and surface hidden dependencies.

First read [references/conventions.md](references/conventions.md). The rule: the assistant proposes, the practitioner verifies, the stakeholder decides.

## Inputs to ask for

- The user's Template with the Gap Analysis tables of the Business, Information Systems, and Technology Architectures, and the retained alternatives.

## Steps

1. **List all the gaps** (BA-, IS-, TA-) of the retained alternative. Fill the Alternative column only when the choice is still open and the work packages are needed to compare alternatives. Report any gap still marked `AI, unverified`: it should be confirmed before it becomes work.
2. **Define the work packages**: each fills one or more gaps and lists them in Gap References. Identifiers `WP-1` onwards, continuing the user's numbering.
3. **Coverage check**: every gap appears in at least one work package, or a note says why it is not addressed. List orphan gaps explicitly.
4. **Group** (optional): only when there are too many work packages to plan one by one; first by impacted component, later by nature of work. `GR-1` onwards. A small piece of work needs no groups.
5. **Action List**: the actions expected to fill the gaps, and the dependencies between work packages (the work packages that must be completed first). Flag cycles. Leave the Effort cell as its placeholder; offer the questions that help the team estimate (what is unknown, what was done before, what is reused). In Notes, write who does the work and the priority only if the user gave them.

## Checkpoint (human)

- Each work package keeps the link to its gaps.
- The people who will do the work review the estimates; the review is a line of the Change Log.
- Responsibilities are assigned by a person, not by the assistant.

## Typical mistake to catch

A clean grouping loses a gap and invents a figure: a gap from the consolidated list is referenced by no work package, and each package carries a precise effort nobody gave.

## Next

Phases, plan, and risks: qtam-course-of-action.

## References

- [references/conventions.md](references/conventions.md): rules shared by all QTAM skills.
- [references/method-action.adoc](references/method-action.adoc): the method text for this action and the AI Assistance rules.
- [references/template-section.adoc](references/template-section.adoc): the Template conventions and the Work Packages section.

Method and Template by Thibault Morin, licensed under CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
