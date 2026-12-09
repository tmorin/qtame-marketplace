# Review checklist for a filled Architecture Work Template

Read-only. Each check gives what to look for and the default severity: **B** blocking before the document is presented to stakeholders, **F** to fix, **R** remark.

## 1. Document

- (F) The title still reads "Architecture Work Template" instead of the name of the initiative, or the revision and date are still the template's own (0.4, 2026-12-09).
- (R) The template revision note ("Remove this note when the template is used") is still present.
- (R) `#...#` placeholders remain in a section the Change Log says is done.
- (R) A mandatory section is empty: Stakeholders and Scope are mandatory; sections marked `#optional#` may be skipped.

## 2. Provenance

- (B) An element still carries `AI, unverified` in a document about to be presented.
- (F) A row has no source in its Notes column (Source column for the Definitions table), or a cell with several elements gives one source for all.
- (F) A diagram has no list of sources under it.
- (F) The Change Log has no `AI-assisted:` line while AI-proposed content is visible, or the line does not say who verified.

## 3. Identifiers

- (F) A concern, gap, work package, group, or phase has no identifier, or the prefix does not match its table (C-, BA-, IS-, TA-, WP-, GR-, PH-).
- (F) An identifier appears twice for different items.
- (F) A reference points to an identifier that exists nowhere.
- (R) Numbering gaps are fine (deleted items are never reused); do not ask to renumber.

## 4. Traceability chain

- (F) A gap (BA-, IS-, TA-) points to no concern and, for IS- and TA-, to no business gap.
- (F) A concern leads to no gap and no note says why it is not addressed.
- (F) A gap of the retained alternative is referenced by no work package (orphan gap).
- (F) A work package lists no gap.
- (F) A work package or group is delivered by no phase.
- (F) A phase references no work package or group.
- (F) A phase comes before a phase it depends on (one of its work packages depends on a work package of the later phase), or the dependencies form a cycle.
- (R) Groups are used for a small piece of work, or a work package appears in two groups.

## 5. Figures and boxes that only people fill

- (B) An Effort, Likelihood, Impact, or Weight value with no source naming the person who gave it.
- (B) A self-assessment box is ticked and the Change Log has no line saying who assessed it.
- (F) A precise figure (days, points, amounts) in a column whose Notes say `AI, unverified`.

## 6. Decisions

- (B) A Retained Alternative with no Validated By (a named person and role) or no date.
- (F) The criteria have no weights set by stakeholders while a benchmark is filled.
- (F) An alternative spanning both the Information Systems and Technology Architectures has two different names, or is retained twice.
- (B) A risk with no owner, or an owner that is a team, a role without a name, or a tool.
- (B) Text such as "approved" or "validated" with no Change Log line naming who approved and when.

## 7. Checkpoints in the Change Log

One line per checkpoint, with a date and who checked or approved:

- Action 1: scope and objective approved by the stakeholders.
- Action 2: vocabulary validated by a business stakeholder.
- Action 3: confirmation of the gaps the assistant spotted; retained alternative validated (also in the Retained Alternative table).
- Action 4: security findings reviewed by a specialist; retained alternative validated.
- Action 5: estimates reviewed by the people who will do the work.
- Action 6: plan approved by the stakeholder accountable for it.

Report each missing checkpoint as (F), or as (B) when the document is about to be presented as approved.

## Output

A list of findings grouped by section of this checklist, each with severity, location, problem, and the person or question that resolves it; then the counts and the missing checkpoints. No rewritten text, no proposed values.
