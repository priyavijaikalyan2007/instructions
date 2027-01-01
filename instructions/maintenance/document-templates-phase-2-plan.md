<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: f19fd841-f7db-4f63-a0e5-d87087e403a1
Created: 2027
-->

<!-- AGENT: Phase 2 implementation plan for the document template library: the other 33 templates, stricter structure tests, and guide links. -->

# Document templates plan, phase 2

> **For agents:** Execute this plan task by task. Do not tick boxes in this file: it is part of the template baseline.

**Goal:** Add the other 33 templates from the design, their selection table rows, stricter structure tests, and the remaining guide links.

**Design:** [document-templates-design.md](document-templates-design.md). It is the authority for sections, budgets, and rules.
**Phase 1:** [document-templates-plan.md](document-templates-plan.md). Its six templates are the models: copy their form, not their content.
**Note, 2 January 2027:** Release notes later moved to `user/release-notes.md`, in the user-facing class. See ADR-016.

**Architecture:** No script changes. Each template is one Markdown file in its class folder under `instructions/documents/`.
`scripts/tests/test_document_templates.py` checks structure. DOCUMENTS.md lists every template in its selection table.

## Global constraints

- Every new file starts with the standard header and AGENT line. Copy the header from a phase 1 template, set `Created: 2027` and the year in both SPDX lines to 2027, and use the GUID in the file table.
- Templates follow LANGUAGE.md: plain words, short sentences, prose for reasoning, lists only for true lists.
- Copy markers are exactly `<!-- template:start -->` and `<!-- template:end -->`, one pair per template.
- Inside a body, a value to fill is `<fill: description>`. Guidance is `<!-- guide: ... -->`. Refer to other guides by repository path in backticks, never by a relative link.
- The preamble is a table with the rows Class, Use when, Not for, Output, and Budget, then the line "Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template."
- Metadata, as in phase 1:
  - Setup: a table with the columns Status, Owner, Authors, Updated, Last reviewed, and Related.
  - Full documents and short records: a table with the columns Status, Owner, Authors, Updated, and Related. Put the template's status values in a guide comment under it.
  - User-facing, customer comms, and GTM: an HTML comment at the top of the body, starting `Status: Draft`. Comms templates add a `Channel:` line. User-facing templates add a `Version:` line.
- Class headings, in this order, as the Task 1 test checks:
  - Setup and short records: `## Summary` first and `## Open questions` last. Short records have no appendices.
  - Full documents: `## Summary`, the body, `## Risks and tradeoffs`, `## Open questions`, then `## Appendix A: <title>` and onward. An appendix that does not apply says "None, because" and the reason.
  - User-facing: `## What this is for`, `## How to use it`, `## Watch out for`, `## FAQ`, `## Details`.
  - Customer comms: `## What is happening`, `## Who is affected`, `## What to do`, `## What happens next`.
  - GTM: `## Core message` before the channel sections, then `## Claims check`, `## Call to action`, `## Assets`, `## Platform limits`, and `## Disclosures` last.
- Open questions in full documents and short records: copy the table and its "None, because" guide comment from `full/prd.md`.
- GTM Core message: copy the table and guide from `gtm/show-hn.md`. Claims check, Call to action, and Disclosures: copy the Show HN guide comments, with the channel named.
- GTM Assets: a table with the columns File, Size, Alt text, and Order.
- GTM Platform limits: a table with the columns Limit, Value, Source, and Date checked. It always has a `| Generated text |` row.
  Its value is one of "Allowed", "Not allowed", "Restricted" with the restriction, "No rule stated", or "Own channel".
  Put the `[REWRITE BY HAND]` warning from DOCUMENTS.md above each draft only for "Not allowed" or "Restricted".
- Platform facts: record only what a source states, with its URL and the date you read it. Write "Not stated" otherwise.
  Never take a limit from this plan, from memory, or from an older launch kit. The links in Tasks 13 and 14 are starting points, not facts.
- Each task adds its templates' rows to the DOCUMENTS.md selection table in the same commit, in the design's layout order: setup, full, records, user, comms, then GTM.
  The row's Use when is a short form of the preamble's Use when. The existing selection-table test fails until the rows are present.
- User-facing Output cells name the default path, then "or the DOCUMENTATION.md location for its category".
- Commit after each task. Do not push.

## Files

| File | GUID | Task |
| --- | --- | --- |
| `scripts/tests/test_document_templates.py` | existing | 1 |
| `instructions/documents/setup/product-overview.md` | da6b2c12-b21a-48df-96b9-514190b805f5 | 2 |
| `instructions/documents/setup/architecture-overview.md` | ce9c9095-3871-4085-9eb3-6b1378fbd88a | 2 |
| `instructions/documents/full/technical-design.md` | f9b2a7a8-6d0d-4dbb-a7d7-d8e988b851e8 | 3 |
| `instructions/documents/full/strategy-analysis.md` | 24f6386c-e6f9-4d30-ba06-397d4ca5b866 | 3 |
| `instructions/documents/full/user-journey.md` | 63e99060-9fcd-4259-a0e9-e48b098d08ff | 4 |
| `instructions/documents/full/manual-test-plan.md` | a2b45bf4-6286-4f13-8bce-240ef6a5d167 | 4 |
| `instructions/documents/full/postmortem.md` | c4794190-773b-4155-ba72-79ae8d0a5596 | 5 |
| `instructions/documents/full/faq.md` | 47fd5048-f329-428e-9797-f2a8c63a5e45 | 5 |
| `instructions/documents/records/implementation-plan.md` | 39cd3fad-9d65-4db0-856d-8be28f199ddd | 6 |
| `instructions/documents/records/review.md` | ede634d0-d098-4661-b412-c74f0b47dd07 | 6 |
| `instructions/documents/records/upstream-bug.md` | c94c4179-46b9-42ce-9ece-0310c42e46bd | 7 |
| `instructions/documents/records/research-note.md` | f8cfa3fd-d180-41de-9f8f-95bca5c58860 | 7 |
| `instructions/documents/records/runbook.md` | 76011a1a-d1f2-4022-943c-412e40c6e1a2 | 8 |
| `instructions/documents/records/release-notes.md` | 1529b92a-82b1-4b81-8b8f-6cbc738c8de3 | 8 |
| `instructions/documents/records/test-playbook.md` | d5371ce1-04c7-4d81-a3b1-fd83b68061ce | 8 |
| `instructions/documents/user/how-to.md` | 388e9bc3-e97d-4d5e-9269-4a2b744ff58d | 9 |
| `instructions/documents/user/user-guide.md` | 7ca9c13b-163f-4bf5-9162-f2f519fe7b42 | 9 |
| `instructions/documents/user/reference.md` | f66835c2-7bcc-4779-b14f-93d0cfdd3314 | 9 |
| `instructions/documents/comms/known-issue.md` | 2b694d21-cfd5-4017-9ef8-ec3e1443f6b8 | 10 |
| `instructions/documents/comms/deprecation-notice.md` | 471d3898-5a61-478f-8fb6-274285e5d427 | 10 |
| `instructions/documents/comms/support-reply.md` | e9a63239-84e9-4a64-b12b-b9b0d1392011 | 10 |
| `instructions/documents/gtm/launch-kit.md` | 04f86549-8d77-4504-a694-a17bfcb6b388 | 11 |
| `instructions/documents/gtm/press-release.md` | 3c584375-84dd-48cb-8c12-03f5ce9f56ea | 11 |
| `instructions/documents/gtm/blog-post.md` | d5a78c2b-82be-4f0d-ab78-97a501bfeab9 | 11 |
| `instructions/documents/gtm/web-email-copy.md` | 538682a2-6835-4786-9be8-33e46221bdee | 12 |
| `instructions/documents/gtm/newsletter.md` | 0d95ba97-d51e-443a-9d51-34cb5c6ea714 | 12 |
| `instructions/documents/gtm/video-script.md` | 24b8acd1-a71c-4305-94bd-c7499238e869 | 12 |
| `instructions/documents/gtm/reddit.md` | 13f7e308-6643-4d3a-9fe1-acb2da2c0eaa | 13 |
| `instructions/documents/gtm/x.md` | f1ae353a-e449-4ff3-83b0-9ccb7b1611f8 | 13 |
| `instructions/documents/gtm/linkedin.md` | afbd8149-04d9-461c-8c43-9a2cace9060e | 13 |
| `instructions/documents/gtm/instagram-meta.md` | 40806cbe-6478-4478-a973-9a7041f36b4c | 14 |
| `instructions/documents/gtm/youtube.md` | c1f4f093-cfb8-4e14-b454-7efa482a61ae | 14 |
| `instructions/documents/gtm/product-hunt.md` | 70558a5b-9fbc-4403-b11b-ba733ec36a75 | 14 |
| `instructions/TESTING.md`, `instructions/strategy/STRATEGY.md`, `instructions/DOCUMENTATION.md`, `instructions/saas/SAAS.md`, `instructions/creative-assets/CREATIVE_ASSETS.md` | existing | 15 |
| Records: CHANGELOG.md, CONVERSATION.md, history.jsonl, instructions.status.md, inherited-files.json | existing | 17 |

## Tasks

### Task 1: Stricter structure tests

These tests pass on the phase 1 templates. They make each phase 2 template prove its class shape.

1. In `scripts/tests/test_document_templates.py`, add these constants after `STRAY_ANGLE`:

   ```python
   CLASS_BY_FOLDER = {
       "setup": "Setup",
       "full": "Full document",
       "records": "Short record",
       "user": "User-facing",
       "comms": "Customer comms",
       "gtm": "GTM",
   }
   PUBLISHED = {"User-facing", "Customer comms", "GTM"}
   ORDERED_HEADINGS = {
       "Setup": ("## Summary", "## Open questions"),
       "Full document": ("## Summary", "## Risks and tradeoffs", "## Open questions", "## Appendix A: "),
       "Short record": ("## Summary", "## Open questions"),
       "User-facing": ("## What this is for", "## How to use it", "## Watch out for", "## FAQ", "## Details"),
       "Customer comms": ("## What is happening", "## Who is affected", "## What to do", "## What happens next"),
       "GTM": ("## Core message", "## Claims check", "## Call to action", "## Assets", "## Platform limits", "## Disclosures"),
   }
   # The KB article puts symptoms first for readers who arrive by searching.
   # The incident update uses one block for each incident stage.
   HEADING_EXCEPTIONS = {"user/kb-article.md", "comms/incident-update.md"}
   ```

2. Add this helper after `selection_table()`:

   ```python
   def preamble_value(text, field):
       """Return one value from the preamble table, or None."""
       match = re.search(rf"(?m)^\| {re.escape(field)} \| (.+?) \|$", outside_body(text))
       return match.group(1) if match else None
   ```

3. Add these tests to `DocumentTemplateTests`:

   ```python
   def test_template_class_matches_folder(self):
       for path in templates():
           folder = path.relative_to(LIBRARY).parts[0]
           with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
               self.assertEqual(preamble_value(path.read_text(), "Class"), CLASS_BY_FOLDER[folder])

   def test_metadata_form_matches_class(self):
       for path in templates():
           text = path.read_text()
           copied = body(text).lstrip("\n")
           with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
               if preamble_value(text, "Class") in PUBLISHED:
                   self.assertTrue(copied.startswith("<!--\nStatus: "))
               else:
                   self.assertRegex(copied, r"(?m)^\| Status \| Owner \| Authors \| Updated \|")

   def test_class_headings_appear_in_order(self):
       for path in templates():
           name = path.relative_to(LIBRARY).as_posix()
           if name in HEADING_EXCEPTIONS:
               continue
           text = path.read_text()
           copied = body(text)
           with self.subTest(path=name):
               positions = []
               for heading in ORDERED_HEADINGS[preamble_value(text, "Class")]:
                   match = re.search(rf"(?m)^{re.escape(heading)}", copied)
                   self.assertIsNotNone(match, heading)
                   positions.append(match.start())
               self.assertEqual(positions, sorted(positions))

   def test_short_records_have_no_appendices(self):
       for path in templates():
           text = path.read_text()
           if preamble_value(text, "Class") == "Short record":
               with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                   self.assertNotRegex(body(text), r"(?m)^## Appendix")
   ```

4. Run `python3 -m unittest scripts.tests.test_document_templates`. Expect OK with 13 tests.
5. Change `| Class | Full document |` to `| Class | Short record |` in `full/prd.md`. Run the tests. Expect failures in the folder and appendix tests. Restore the file with `git checkout`.
6. Commit: `test: check class, metadata, and heading order for every template`.

### Task 2: Setup templates

Each setup Summary guide asks for three to five sentences: what the document covers, the most important fact, and who approves changes.
Each template has a guide under its Summary that says: after creating the file, link the matching `PROJECT.md` rows to it, and keep `PROJECT.md` a short fact list.
The same guide says: review this document and update Last reviewed when the product changes.

**`setup/product-overview.md`.** Use when the project needs one description of the product, its users, and how success is measured.
Not for one feature, which uses prd, or launch copy, which uses messaging. Output `PRODUCT.md`. Budget about 1,500 words.
Body: `# <fill: product name> product overview`; metadata; `## Summary`; `## Problem and evidence`;
`## Personas` (table: persona, goal, context, current workaround); `## Key use cases` (numbered, one sentence each); `## What it is and what it is not`;
`## Product principles` (three to five, each naming the tradeoff that it settles); `## Success measures` (table: measure, north star or guardrail, baseline, target, method);
`## Surfaces and platforms`; `## Business model and pricing`; `## Alternatives` (table: alternative, what users get, how we differ; factual); `## Glossary`; `## Open questions`.
PROJECT.md rows to link: Purpose, Intended users, User problem, Expected value, Initial scope, and Success criteria.

**`setup/architecture-overview.md`.** Use when the project needs one current description of its components, data, and deployment.
Not for a proposal for one change, which uses technical-design. Output `ARCHITECTURE.md`. Budget about 2,500 words plus diagrams.
Body: `# <fill: product name> architecture`; metadata; `## Summary`; `## Context` (one diagram of the system, its users, and external systems);
`## Components` (diagram and table: component, responsibility, technology, owner, source path); `## Key flows` (two to four sequence diagrams);
`## Data` (table: store, owner, classification, retention); `## Cross-cutting concerns` (authentication, tenancy, security boundaries, logging, errors, configuration and secrets);
`## Deployment and environments`; `## Quality targets` (table: quality, target, how measured); `## Key decisions` (ADR IDs from `agentknowledge/decisions.yaml`, not restated);
`## Known limits and technical debt`; `## Open questions`. A guide under the title says: label each part that is not built yet "Planned". PROJECT.md row to link: Architecture.

Add both selection rows. Run the tests. Commit: `feat: add product and architecture overview templates`.

### Task 3: Technical design and strategy analysis

Full documents. Budget for both: main body about 3,500 words, appendices unlimited. Status: Draft, In review, Approved, Superseded.
Each Summary guide is the one in `full/prd.md`, adjusted to the document.

**`full/technical-design.md`.** Use when a change needs an agreed technical approach before implementation.
Not for requirements, which use prd, or a task list, which uses implementation-plan. Output `specs/<topic>.design.md`.
Body: `# <fill: topic>: technical design`; metadata; `## Summary`; `## Context` (links to the PRD and `ARCHITECTURE.md`, and the requirement IDs addressed);
`## Goals and non-goals` with `### Goals` and `### Non-goals`; `## Proposed design` (diagram, components, data flow, interfaces in summary; full detail in Appendix A);
`## Options considered` (table: option, summary, benefits, costs, chosen or why not); `## Key decisions` (each a link to its ADR ID; a decision without an ADR is a recommendation);
`## Security, privacy, and performance`; `## Testing strategy` (mapped to requirement IDs); `## Rollout, migration, and rollback`; `## Risks and tradeoffs`; `## Open questions`;
`## Appendix A: Interfaces and schemas`; `## Appendix B: Sequence diagrams`; `## Appendix C: Option analysis`; `## Appendix D: Performance estimates` (inputs and method); `## Appendix E: Threat model`.

**`full/strategy-analysis.md`.** Use when the owner needs a recommendation between options.
Not for collecting sources without a recommendation, which uses research-note. Output `analysis/<date>-<topic>.md`.
Body: `# <fill: question>`; metadata; `## Summary`; `## The question and why now`; `## Context` (cited facts with dates accessed);
`## Options` (one paragraph each, including doing nothing); `## Evaluation` (criteria, then a comparison table of options against criteria);
`## Recommendation` (labeled Recommendation, with what would change it); `## Assumptions and confidence` (table: assumption, confidence, reason, how to test);
`## Decision needed` (who, by when, and what happens without a decision); `## Risks and tradeoffs`; `## Open questions`;
`## Appendix A: Data`; `## Appendix B: Models`; `## Appendix C: Source summaries`; `## Appendix D: Detailed option analysis`.

Add both selection rows. Run the tests. Commit: `feat: add technical design and strategy analysis templates`.

### Task 4: User journey and manual test plan

Full documents, with the budget and status values from Task 3.

**`full/user-journey.md`.** Use when a flow across screens or steps needs agreement before design or testing.
Not for requirements, which use prd, or test steps, which use test-playbook. Output `specs/<journey>.journey.md`.
Body: `# <fill: persona>: <fill: goal>`; metadata; `## Summary`; `## Persona and goal` (link to the persona in `PRODUCT.md`); `## Trigger and starting state`;
`## Steps` (table: step, user action, system response, pain or risk, requirement ID); `## Alternate and failure paths` (table: at step, condition, what the user sees, recovery);
`## Success state`; `## Surfaces touched`; `## Risks and tradeoffs`; `## Open questions`;
`## Appendix A: Edge cases`; `## Appendix B: Wireframes or screenshots` (sample data only); `## Appendix C: Research evidence`.

**`full/manual-test-plan.md`.** Use when a release or feature needs planned manual testing.
Not for the steps of one test, which use test-playbook. Output `playbooks/<topic>.test-plan.md`.
Body: `# <fill: topic>: manual test plan`; metadata; `## Summary`; `## Scope` (in scope, out of scope, builds, requirement IDs);
`## Risk areas` (table: area, risk, priority, reason); `## Approach` (exploratory, scripted playbooks, accessibility, devices);
`## Environments and test data` (the guide forbids real customer data); `## Entry and exit criteria`; `## Owners and schedule`; `## Risks and tradeoffs`; `## Open questions`;
`## Appendix A: Test cases` (table: ID, requirement ID, case, playbook link, priority); `## Appendix B: Device and browser matrix`.

Add both selection rows. Run the tests. Commit: `feat: add user journey and manual test plan templates`.

### Task 5: Postmortem and FAQ

Full documents, with the budget and status values from Task 3.

**`full/postmortem.md`.** Use after an incident that affected users or data, or a near miss that the owner chooses to review.
Not for live customer updates, which use incident-update, or a defect without an incident, which uses bug-report. Output `postmortems/<date>-<slug>.md`.
A guide under the title says: postmortems are blameless; describe what the system and process allowed, not who made a mistake.
Body: `# <fill: YYYY-MM-DD>: <fill: incident title>`; metadata; `## Summary`; `## Impact` (who, how many, how long, data affected);
`## Timeline` (table: time in UTC, event, source); `## Detection and response`; `## Causes` (trigger and contributing factors, each labeled Confirmed or Hypothesis);
`## What went well, what went badly, and where we were lucky` with three level-three headings; `## Action items` (table: action, prevent, detect, or mitigate, owner, due date, link);
`## Customer-facing summary` (plain text that the incident update's Resolved block links to); `## Risks and tradeoffs`; `## Open questions`;
`## Appendix A: Logs`; `## Appendix B: Graphs`; `## Appendix C: Chat excerpts` (redacted).

**`full/faq.md`.** The Amazon-style FAQ that goes with a working-backwards press release.
Use when a proposed product or feature is argued working backwards. Not for a published help FAQ, which is a section of a user-facing document. Output `specs/<topic>.faq.md`.
Body: `# <fill: product or feature>: FAQ`; metadata; `## Summary`; `## Press release` (link to the press-release draft);
`## External FAQ` with one level-three heading per question: What is it? Who is it for? How much does it cost? How is it different from the alternatives? How do I start? What happens to my data?
`## Internal FAQ` with one level-three heading per question: Why now? What customer evidence do we have? How big is the opportunity? What does it cost to build and run?
What does it depend on? What are the top risks, and which early signals would show failure? What are we not doing? What must be true for this to succeed?
The guides for opportunity and cost require the Estimate label with inputs and method. `## Risks and tradeoffs`; `## Open questions`;
`## Appendix A: Data`; `## Appendix B: Financial model`; `## Appendix C: Research`.

Add both selection rows. Run the tests. Commit: `feat: add postmortem and FAQ templates`.

### Task 6: Implementation plan and review

Short records. Budget about 800 words, no appendices. The status values go in the guide comment under the metadata table.

**`records/implementation-plan.md`.** Status: Draft, Approved, In progress, Done. Use when approved requirements or a design need ordered tasks before code.
Not for the design itself, which uses technical-design. Output `specs/<topic>.plan.md`. Budget about 800 words, not counting the task list.
Body: `# <fill: topic>: implementation plan`; metadata; `## Summary`; `## Links` (PRD, design, ADRs); `## Approved decisions` (only the owner's decisions);
`## Files to change` (table: file, change); `## Interfaces` (names and signatures that later tasks depend on); `## Pattern and layering check` (the check in `instructions/WORKFLOW.md`);
`## Tasks` (numbered, one line each: change, test, check); `## Verification` (commands); `## Rollback`; `## Open questions`.
The Tasks guide says: more than about 15 tasks splits into phases with one plan each, and code belongs in commits, not in the plan.

**`records/review.md`.** Status: Open, Resolved. Use when code, a document, or a system needs a recorded review or audit.
Not for one defect, which uses bug-report. Output `reviews/<date>-<topic>.md`.
Body: `# Review: <fill: topic>`; metadata; `## Summary`; `## Verdict` (Approve, Changes needed, or Blocked, with the reason);
`## Scope` (what, at which commit or version, and what was not reviewed); `## Method`;
`## Findings` (table: ID F1 onward, severity blocker, major, minor, or nit, location, finding, recommendation, status); `## Verification` (commands and results); `## Open questions`.

Add both selection rows. Run the tests. Commit: `feat: add implementation plan and review templates`.

### Task 7: Upstream bug and research note

Short records, with the budget from Task 6.

**`records/upstream-bug.md`.** Status: Draft, Approved, Filed, Resolved upstream. Use when a defect is in a dependency, platform, or vendor and we report it to them.
Not for a defect in this project, which uses bug-report. Output `bugreports/upstream/<project>-<slug>.md`.
A guide under the title says: the owner approves the filing before an agent files it.
Body: `# <fill: upstream project>: <fill: short symptom>`; metadata; `## Summary`;
`## Where to file` (tracker link, search terms used, and links to close matches; when an issue matches, add to it instead of filing a new one);
`## Upstream template` (when upstream has an issue template, follow its sections over ours); `## Minimal reproduction`; `## Versions and environment`;
`## Expected and actual`; `## What was ruled out`; `## Workaround`; `## Redaction check` (checklist: no secrets, no customer data, no internal URLs or host names);
`## Filing` (issue link, date filed, and the internal bug report link); `## Open questions`.

**`records/research-note.md`.** Status: Draft, Final. Use when a question needs cited sources and findings.
Not for a recommendation, which uses strategy-analysis. Output `research/<date>-<topic>.md`.
Body: `# <fill: question>`; metadata; `## Summary`; `## Question`; `## Sources` (table: source, type, date accessed, reliability and reason);
`## Findings` (each with a citation); `## Interpretation` (each statement labeled); `## Gaps and confidence`; `## Implications`; `## Open questions`.

Add both selection rows. Run the tests. Commit: `feat: add upstream bug and research note templates`.

### Task 8: Runbook, release notes, and test playbook

Short records, with the budget from Task 6.

**`records/runbook.md`.** Status: Current, Superseded. Use when an operational task must be repeatable by someone on call.
Not for user instructions, which use how-to, or manual tests, which use test-playbook. Output `runbooks/<service>-<task>.md`.
Body: `# <fill: service>: <fill: task>`; metadata; `## Summary`; `## When to use it` (triggers, and when not to use it);
`## Access needed` (roles, and secrets by name in the secret store, never values; see `instructions/SECRET_HANDLING.md`); `## Safety` (blast radius and approval, before any step);
`## Steps` (table: step, command, expected result, action on a different result); `## Verify`; `## Rollback`; `## Escalation` (who, how, and when); `## Open questions`.

**`records/release-notes.md`.** Status: Draft, Published. Use when a version ships to users.
Not for the developer record, which stays in `CHANGELOG.md`. Output `docs/releases/<version>.md`, or the DOCUMENTATION.md release notes location.
Body: `# <fill: product> <fill: version>`; metadata; `## Summary`; `## Version and date`; `## New`; `## Improved`; `## Fixed`;
`## Breaking changes` (with what to do); `## Deprecations` (with dates and a link to the deprecation notice); `## Known issues` (with KB or notice links);
`## Security fixes` (with advisory IDs); `## Open questions`.
New through Security fixes are optional: each guide says to delete the section when it has nothing. The Open questions guide says to resolve every question before Published.

**`records/test-playbook.md`.** Status: Current, Superseded. Use when a manual test must be run the same way each time.
Not for test planning, which uses manual-test-plan. Output `playbooks/<topic>.playbook.md`. Budget about 800 words, not counting the results log.
Body: `# <fill: topic>: test playbook`; metadata; `## Summary`; `## Links` (test plan and requirement IDs);
`## Preconditions` (build, device, accounts, sample data, reset steps); `## Steps` (table: step, action, expected result, requirement ID); `## Cleanup`;
`## Results log` (table: date, tester, build, device, result for each step, bug links; newest first); `## Open questions`.

Add the three selection rows. Run the tests. Commit: `feat: add runbook, release notes, and test playbook templates`.

### Task 9: How-to, user guide, and reference

User-facing. Budget: no limit. Status: Draft, Published. A guide under the title of each says:
every example runs against the stated version, screenshots use sample data, and the verified-fact rules in `instructions/DOCUMENTATION.md` apply.

**`user/how-to.md`.** Use when a user needs to complete one task. Not for a whole feature, which uses user-guide, or an error code, which uses kb-article.
Output `docs/how-to/<task>.md`, or the DOCUMENTATION.md location for its category.
Body: metadata comment; `# How to <fill: task>`; `## What this is for` (outcome, audience, time needed);
`## How to use it` with `### Before you start` (prerequisites) and `### Steps` (numbered, one action each, the expected result after each; each warning goes directly before the step it affects);
`## Watch out for` (irreversible actions, limits, costs); `## FAQ`;
`## Details` with `### Variations`, `### How it works`, `### Troubleshooting` (table: symptom, cause, fix), and `### Related`.
A guide under the title gives the getting-started variant: title `# Get started with <fill: product>`, reach one first success with defaults, and move every option to Details.

**`user/user-guide.md`.** Use when users need to understand a feature and its settings. Not for one task, which uses how-to, or exact parameters, which use reference.
Output `docs/guides/<feature>.md`, or the DOCUMENTATION.md location for its category.
Body: metadata comment; `# <fill: feature>`; `## What this is for` (what it does, who uses it, when not to use it);
`## How to use it` with `### Key terms` and `### Common tasks` (short steps or links to how-tos); `## Watch out for` (permissions, data effects, limits); `## FAQ`;
`## Details` with `### Settings` (table: setting, default, effect), `### Behaviors`, `### Keyboard and accessibility`, and `### Troubleshooting`.

**`user/reference.md`.** Use when users need exact details of an API, a command-line tool, or configuration. Not for a task, which uses how-to.
Output `docs/reference/<area>.md`, or the DOCUMENTATION.md location for its category.
Body: metadata comment; `# <fill: area> reference`; `## What this is for` (scope and version);
`## How to use it` with `### Minimal example` and `### How to read an entry`; `## Watch out for` (authentication, rate limits, breaking-change policy, deprecated items); `## FAQ`;
`## Details` with one entry block `### <fill: endpoint, command, or option>`: synopsis, parameters (table: name, type, required, default, description), output, errors (table: code, meaning, fix, with KB links), and example.
A guide under Details says: wrap a generated reference, such as one from OpenAPI, with this template; do not rewrite it by hand.

Add the three selection rows. Run the tests. Commit: `feat: add how-to, user guide, and reference templates`.

### Task 10: Known issue, deprecation notice, and support reply

Customer comms. Status: Draft, Approved, Sent. Output `comms/<date>-<slug>.md`. The metadata comment has a Channel line.
A guide under the title of each says: plain and honest; apologize once when we caused the problem; state no cause before it is confirmed;
give no date that the owner has not approved; the owner approves the message before it is sent.

**`comms/known-issue.md`.** Use when a confirmed defect affects users and no incident is active. Not for an outage in progress, which uses incident-update. Budget about 300 words.
Body: `# Known issue: <fill: symptom in the user's words>`; `## What is happening` (the symptom in the user's words);
`## Who is affected` (versions and platforms); `## What to do` (the workaround); `## What happens next` (fix status, and where to follow it, such as a KB article or status page).

**`comms/deprecation-notice.md`.** Use when a feature, API, or version will change incompatibly or be removed. Not for routine release notes. Budget about 300 words.
Body: `# <fill: what changes>`; `## What is happening` (what changes and why, one sentence each); `## Who is affected` (how to tell);
`## What to do` (steps and a migration link); `## What happens next` (table: milestone Announcement, Deprecation, or Removal, date; then the contact).
The guide says: the minimum notice period comes from project facts.

**`comms/support-reply.md`.** Use when replying to one customer's report. Not for a message to many customers. Budget about 250 words.
Body: `# Re: <fill: the customer's subject>`; `## What is happening` (their problem restated, what we found, and on which version);
`## Who is affected` (whether the problem is specific to them or known more widely, with no other customer's details);
`## What to do` (the workaround); `## What happens next` (next steps and the contact).
After the last section, a hidden comment: `<!-- Internal, not sent: bug report <fill: link>. -->`.

Add the three selection rows. Run the tests. Commit: `feat: add known issue, deprecation notice, and support reply templates`.

### Task 11: Launch kit, press release, and blog post

GTM, own channels. The Generated text row value is "Own channel". Status: Draft, Approved, Published.
Use the Monoleaf kit at `~/Work/pvk2007/rapid/marketing/` as the model of a complete kit. It is not a source of facts.

**`gtm/launch-kit.md`.** Use when a launch uses more than one channel. Not for one channel, which uses that channel's template.
Output `marketing/<product>/README.md`. Budget about 1,500 words, not counting the channel schedule.
Body: metadata comment; `# <fill: product> launch kit`; `## Start here` (what is in the kit and the order to use it);
`## Core message` (the core story that every channel uses: pain, origin, what it is, audience, proof IDs, price, links);
`## Channel schedule` (table: channel, file, date, owner, status); `## Launch steps` (numbered, with source links); `## After launch` (response window, signals to watch);
`## Claims check`; `## Call to action`; `## Assets` (media by use, with a Used in column);
`## Platform limits` (the Generated text row says "Set by each channel file"); `## Disclosures` (provenance per `instructions/creative-assets/CREATIVE_ASSETS.md`: builds, sample data, fonts, models, synthetic media).

**`gtm/press-release.md`.** Use when announcing a launch to the press, or as the working-backwards draft that goes with faq.
Not for a blog post. Output `marketing/<product>/press-release.md`. Budget about 500 words of release text.
Body: metadata comment; `# <fill: headline>`; `## Core message`;
`## Release` with `### Subhead`, `### Dateline and lead`, `### Problem`, `### Solution`, `### Leader quote`, `### How to start`, `### Customer quote`, `### Availability and price`, `### About <fill: organization>`, and `### Media contact`;
`## Claims check`; `## Call to action`; `## Assets`; `## Platform limits` (Generated text: Own channel; add a row for the distribution service when one is used); `## Disclosures`.
The quote guides say: quotes are real, attributed, and approved; an internal working-backwards draft may label a quote `[HYPOTHETICAL]`, and it is removed before publication.

**`gtm/blog-post.md`.** Use when publishing an article on the project's own blog. Not for release notes. Output `marketing/<product>/blog-<slug>.md`. Budget about 800 to 1,500 words of article text.
Body: metadata comment; `# <fill: title>`; `## Core message`; `## Post details` (table: slug, meta description, Open Graph image, alt text, byline);
`## Post` with `### Hook`, `### Problem`, `### What we built and how it works`, and `### What was hard or what we learned`;
`## Claims check`; `## Call to action`; `## Assets`; `## Platform limits` (Generated text: Own channel); `## Disclosures`.

Add the three selection rows. Run the tests. Commit: `feat: add launch kit, press release, and blog post templates`.

### Task 12: Web and email copy, newsletter, and video script

GTM, own channels, as in Task 11.

**`gtm/web-email-copy.md`.** Use when a launch needs landing page, app store listing, or launch email copy. Output `marketing/<product>/web-email-copy.md`. Budget set by each surface's limits.
Body: metadata comment; `# <fill: product> web and email copy`; `## Core message`;
`## Landing page` (hero, subhead, primary call to action, three benefits with proof IDs, FAQ, closing call to action);
`## App store listing` (optional; table: store, field, value, limit; for name, subtitle or short description, description, keywords, and screenshot captions);
`## Launch email` (subject, preheader, body, call to action, plain-text version, legal footer from project facts);
`## Claims check`; `## Call to action`; `## Assets`; `## Platform limits` (store field limits with sources; Generated text rows for the page and email, Own channel, and for each store as its rules state); `## Disclosures`.
Starting points: <https://developer.apple.com/app-store/product-page/> and <https://support.google.com/googleplay/android-developer/>.

**`gtm/newsletter.md`.** Use when sending a periodic update to subscribers. Output `marketing/<product>/newsletter-<date>.md`. Budget about 600 words.
Body: metadata comment; `# <fill: subject>`; `## Core message`;
`## Issue` with `### Subject`, `### Preheader`, `### Opening line`, `### Lead story`, `### Short items` (two to four, each a headline, two sentences, and a link), `### What is next`, and `### Legal footer` (postal address and unsubscribe, from project facts);
`## Plain-text version`; `## Claims check`; `## Call to action`; `## Assets`; `## Platform limits` (Generated text: Own channel); `## Disclosures`.

**`gtm/video-script.md`.** Use when a launch needs a video. Not for upload fields, which use youtube. Output `marketing/<product>/video-script.md`. Budget set by the edit lengths.
Body: metadata comment; `# <fill: product> video script`; `## Core message`; `## Edits` (table: edit, length, aspect ratio, use);
`## Scenes` (table: scene, timecode, duration, visual, narration, on-screen text, audio); `## Short edit` (which scenes it uses); `## Captions` (one caption file for each edit);
`## Claims check`; `## Call to action`; `## Assets`; `## Platform limits` (Generated text: Own channel); `## Disclosures` (synthetic voice or media, and sample data, per `instructions/creative-assets/CREATIVE_ASSETS.md`).

Add the three selection rows. Run the tests. Commit: `feat: add web and email copy, newsletter, and video script templates`.

### Task 13: Reddit, X, and LinkedIn

GTM, third-party platforms. First read each platform's current rules. Fill the Platform limits rows from what the sources state, with the date read.
Set the Generated text row from the platform's rule, and add the `[REWRITE BY HAND]` warning above each draft only when the rule forbids or restricts generated text.
Starting points, to follow to the current pages:
Reddit <https://redditinc.com/policies/reddit-rules> and each subreddit's rules;
X <https://help.x.com/en/rules-and-policies/x-rules> and <https://help.x.com/en/rules-and-policies/x-automation>;
LinkedIn <https://www.linkedin.com/legal/professional-community-policies> and <https://www.linkedin.com/help/linkedin>.

**`gtm/reddit.md`.** Use when a launch fits the rules of specific subreddits. Not for subreddits whose rules forbid the post. Output `marketing/<product>/reddit.md`. Budget set by the platform limits.
Body: metadata comment; `# Reddit: <fill: product>`; `## Core message`;
`## Subreddits` (table: subreddit, rules link and date checked, self-promotion rule, generated-text rule, flair, title variant; the guide says to drop a subreddit whose rules forbid the post);
`## Post` with `### Title` and `### Body` (value first; the maker says who they are); `## First comment`;
`## Claims check`; `## Call to action`; `## Assets`; `## Platform limits` (Generated text: the sitewide rule, plus "see the Subreddits table"); `## Disclosures`.
The guide above Post says: when any target subreddit restricts generated text, put the warning above the drafts and name those subreddits.

**`gtm/x.md`.** Use when announcing on X. Output `marketing/<product>/x.md`. Budget set by the platform limits.
Body: metadata comment; `# X: <fill: product>`; `## Core message`; `## Single post`; `## Thread` (optional; numbered posts that each stand alone);
`## Link placement`; `## Claims check`; `## Call to action`; `## Assets` (with alt text); `## Platform limits`; `## Disclosures`.
The Single post guide says: tag an account only with its owner's permission.

**`gtm/linkedin.md`.** Use when announcing on LinkedIn. Output `marketing/<product>/linkedin.md`. Budget set by the platform limits.
Body: metadata comment; `# LinkedIn: <fill: product>`; `## Core message`;
`## Post` with `### Hook` (the lines shown before "see more"), `### Story`, and `### Link and hashtags` (at most three hashtags);
`## Claims check`; `## Call to action`; `## Assets`; `## Platform limits`; `## Disclosures`.

Add the three selection rows. Run the tests. Commit: `feat: add Reddit, X, and LinkedIn templates`.

### Task 14: Instagram and Meta, YouTube, and Product Hunt

GTM, third-party platforms, researched as in Task 13.
Starting points: Instagram and Meta <https://help.instagram.com/> and <https://transparency.meta.com/policies/community-standards/>;
YouTube <https://support.google.com/youtube/> (upload fields and the altered or synthetic content setting); Product Hunt <https://www.producthunt.com/launch> and <https://help.producthunt.com/>.

**`gtm/instagram-meta.md`.** Use when a launch has visual assets for Instagram or Facebook. Output `marketing/<product>/instagram-meta.md`. Budget set by the platform limits.
Body: metadata comment; `# Instagram and Meta: <fill: product>`; `## Core message`; `## Formats` (table: placement feed, reel, or story, aspect ratio, asset file, asset brief link);
`## Caption` with `### First line`, `### Caption`, and `### Hashtags`; `## Alt text`; `## Claims check`; `## Call to action` (link in bio or link sticker);
`## Assets` (the guide requires burned-in captions for video); `## Platform limits` (including any AI label rule); `## Disclosures`.

**`gtm/youtube.md`.** Use when uploading a launch video to YouTube. Not for the script, which uses video-script. Output `marketing/<product>/youtube.md`. Budget set by the platform limits.
Body: metadata comment; `# YouTube: <fill: video title>`; `## Core message`;
`## Upload fields` with `### Title`, `### Description` (a two-line hook with the link, chapters with timestamps, links, disclosures), `### Tags`, `### Thumbnail`, `### Altered or synthetic content setting`, and `### Schedule and visibility`;
`## Captions`; `## Pinned comment`; `## End screen`; `## Claims check`; `## Call to action`; `## Assets`; `## Platform limits`; `## Disclosures`.

**`gtm/product-hunt.md`.** Use when launching on Product Hunt. Output `marketing/<product>/product-hunt.md`. Budget set by the platform limits.
Body: metadata comment; `# Product Hunt: <fill: product>`; `## Core message`; `## Submission fields` (table mirroring the current form: field, value, limit);
`## Description`; `## First comment` (the maker's comment); `## Gallery` (table: order, file, description); `## Thumbnail`; `## Video link`;
`## Launch-day checklist` (no request for votes); `## Claims check`; `## Call to action`; `## Assets`; `## Platform limits`; `## Disclosures`.

Add the three selection rows. Run the tests. Commit: `feat: add Instagram and Meta, YouTube, and Product Hunt templates`.

### Task 15: Guide links

Each guide links to its templates and does not restate them.

- `instructions/TESTING.md`: replace the line "Write bug reports from the [bug report template](documents/records/bug-report.md)." with
  `Write bug reports from the [bug report template](documents/records/bug-report.md) and upstream filings from the [upstream bug template](documents/records/upstream-bug.md).`
  and, on the next line, `Plan manual testing with the [manual test plan template](documents/full/manual-test-plan.md), and write each procedure from the [test playbook template](documents/records/test-playbook.md).`
- `instructions/strategy/STRATEGY.md`: after the paragraph under the Recommended layout code block, add
  `Write research notes from the [research note template](../documents/records/research-note.md) and analyses from the [strategy analysis template](../documents/full/strategy-analysis.md).`
- `instructions/DOCUMENTATION.md`: directly under `## Documentation Categories`, add
  `Write each page from a [document template](documents/DOCUMENTS.md): [how-to](documents/user/how-to.md), [user guide](documents/user/user-guide.md), [reference](documents/user/reference.md), [KB article](documents/user/kb-article.md), or [release notes](documents/records/release-notes.md). The locations below take priority over the template output paths.`
- `instructions/saas/SAAS.md`: after "Keep user documentation in docs/, requirements in specs/, and operational procedures in playbooks/.", add
  `Write requirements from the [PRD template](../documents/full/prd.md).`
- `instructions/creative-assets/CREATIVE_ASSETS.md`: after the first paragraph of "Briefs, prompts, and configuration", add
  `For media made for a launch, start from the [launch kit](../documents/gtm/launch-kit.md) and [video script](../documents/gtm/video-script.md) templates.`

Check that every new link resolves:

```sh
python3 - <<'EOF'
import re
from pathlib import Path
for name in ["TESTING.md", "strategy/STRATEGY.md", "DOCUMENTATION.md", "saas/SAAS.md", "creative-assets/CREATIVE_ASSETS.md"]:
    path = Path("instructions") / name
    for target in re.findall(r"\]\(((?:\.\./)?documents/[^)#]+)", path.read_text()):
        assert (path.parent / target).exists(), (name, target)
print("links ok")
EOF
```

Expect `links ok`. Run all tests. Commit: `docs: link guides to their document templates`.

### Task 16: Trial fill

In the session scratchpad, fill these templates and run the finishing checks and the word count on each. Do not commit the samples.

| Template | Subject |
| --- | --- |
| product-overview | Monoleaf, from `~/Work/pvk2007/rapid/src/monoleaf/README.md` |
| technical-design | The Task 1 test change in this plan |
| postmortem | A labeled example incident |
| implementation-plan | Task 15 of this plan |
| upstream-bug | A labeled example against a public project |
| runbook | Refreshing the template baseline in this repository |
| how-to | Exporting notes in Monoleaf |
| known-issue | A labeled example |
| launch-kit, linkedin, product-hunt | Monoleaf. Compare with the existing kit and list each difference. |
| press-release with faq | This template library, as a working-backwards draft |

Fix each template problem that the fill shows, and run the tests again. Give the owner the absolute sample paths.
Report the platform rules found in Tasks 13 and 14, with each Generated text value, for owner review.

### Task 17: Records and verification

- CHANGELOG.md: a dated entry for phase 2.
- CONVERSATION.md: the owner's approval of phase 1 and a summary of phase 2.
- `agentknowledge/history.jsonl`: one line with the files and a summary.
- `instructions/maintenance/instructions.status.md`: a dated section. Name owner review as next.
- Add an ADR only if the owner makes a new architectural decision during this phase.
- Run `python3 scripts/update_template_baseline.py --apply` last, after every other file is final.

## Verification

- `python3 -m unittest discover -s scripts/tests`
- `./configure.sh --check`
- `python3 scripts/update_template_baseline.py` reports a current baseline.
- `git diff --check`
- `find instructions/documents -name '*.md' ! -name DOCUMENTS.md | wc -l` prints 39.
- Each trial-fill sample passes the finishing checks.
