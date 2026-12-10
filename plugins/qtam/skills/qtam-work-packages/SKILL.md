---
name: qtam-work-packages
description: QTAM action 5, the Work Packages of the Architecture Work Template. Use when the user wants a gap analysis across all domains, that is the business, information systems, and technology gaps (BA-, IS-, TA-) consolidated into work packages (WP-); checks that no gap is orphaned; groups work packages (GR-); lists their actions; finds which work package depends on which; or asks for their effort, which stays with the people who will do the work. Not for ordering work packages into phases, a roadmap, or risks (qtam-course-of-action), nor for finding new gaps within one domain.
license: CC-BY-NC-4.0
metadata:
  qtam-method-revision: "0.3"
  qtam-template-revision: "0.4"
---

# QTAM action 5: Work Packages

Aim: turn the analysis into units of work that fill the gaps, and surface hidden dependencies.

Read [references/conventions.md](references/conventions.md) first. The columns are in [references/template-section.adoc](references/template-section.adoc), the method text in [references/method-action.adoc](references/method-action.adoc). Work from the gap tables and retained alternatives of the user's Template.

1. **Gaps**: list the `BA-`, `IS-`, and `TA-` gaps of the retained alternative (fill the Alternative column only while the choice is open). Flag those still `AI, unverified`: they should be confirmed before they become work.
2. **Work packages**: `WP-` lines, each listing the gaps it fills.
3. **Coverage**: every gap is in a work package or has a note saying why not; name the orphans.
4. **Groups** (optional): only when there are too many work packages to plan one by one; first by impacted component, later by nature of work.
5. **Action List**: the actions of each work package and the work packages it depends on; flag cycles. Who does the work and the priority go in Notes only if the user gave them.

Checkpoint: each work package keeps the link to its gaps, and the people who will do the work give and review the estimates. The usual failure is a clean grouping that loses a gap and invents a figure.

Next: qtam-course-of-action.

Method and Template by Thibault Morin, CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/).
