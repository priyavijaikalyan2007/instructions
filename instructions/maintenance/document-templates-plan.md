<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 39b91b61-6319-45b4-8b05-851d0f085ff1
Created: 2026
-->

<!-- AGENT: Phase 1 implementation plan for the document template library: guide, repository test, and one template for each class. -->

# Document templates plan, phase 1

> **For agents:** Execute this plan task by task. Do not tick boxes in this file: it is part of the template baseline.

**Goal:** Add the document template guide, a repository test, and one complete template for each of the six classes, for owner review before phase 2.

**Design:** [document-templates-design.md](document-templates-design.md). It is the authority for sections, budgets, and rules.

**Architecture:** `instructions/documents/DOCUMENTS.md` holds the shared rules and the selection table. Each template is one Markdown file in a class folder.
The installer already copies every folder under `instructions/` except `project/` and `maintenance/`, so no script changes.

## Global constraints

- Every new file starts with the standard header and AGENT line, as in this file. Use the GUIDs listed in the file table.
- Templates follow LANGUAGE.md: plain words, short sentences, prose for reasoning, lists only for true lists.
- Copy markers are exactly `<!-- template:start -->` and `<!-- template:end -->`, one pair per template.
- Inside a template body, a value to fill is `<fill: description>`. No other angle-bracket notation marks a value.
- Inside a template body, guidance is `<!-- guide: ... -->`. Refer to other guides by repository path in backticks, such as `instructions/LANGUAGE.md`, never by a relative link. A body moves when it is copied, so a relative link would break.
- The preamble before the start marker is a table with the rows Class, Use when, Not for, Output, and Budget, then one line that links to DOCUMENTS.md.
- Published classes (user-facing, customer comms, GTM) keep metadata in an HTML comment. Other classes use a visible table.
- The DOCUMENTS.md selection table lists only templates that exist. Phase 2 adds rows with its templates.

## Files

| File | GUID | Task |
| --- | --- | --- |
| `scripts/tests/test_document_templates.py` | 908973dc-811b-4050-a7f8-e531bc9018a5 | 1 |
| `instructions/documents/DOCUMENTS.md` | 510c6c60-1c6e-49cc-9b26-2c23fe90b21c | 2 |
| `instructions/documents/setup/messaging.md` | 3dab4a4d-d4f7-49dc-8353-54cebb8f4cc0 | 3 |
| `instructions/documents/full/prd.md` | c762d4ad-fd85-4164-aa43-bfec18bb9745 | 4 |
| `instructions/documents/records/bug-report.md` | a4694cfe-62a1-4b88-9240-8ff36c73c56e | 5 |
| `instructions/documents/user/kb-article.md` | b9800f11-f5df-45bc-b760-d9830cd0fd37 | 6 |
| `instructions/documents/comms/incident-update.md` | 2d122476-7a5d-4d87-9982-78816302a72e | 7 |
| `instructions/documents/gtm/show-hn.md` | bbcf0709-367a-4e24-b1df-b451e4c9b2ea | 8 |
| `instructions/WORKFLOW.md`, `instructions/README.md`, `instructions/TESTING.md`, `instructions/LITERATE_ERRORS.md` | existing | 9 |
| Records: CHANGELOG.md, CONVERSATION.md, history.jsonl, decisions.yaml, instructions.status.md, inherited-files.json | existing | 11 |

## Tasks

### Task 1: Repository test (red)

Create `scripts/tests/test_document_templates.py` with this content after the standard Python header comment block
(copy the block from `scripts/tests/test_configure_instructions.py` and use this file's GUID):

```python
# COMPONENT: Document template library tests
# PURPOSE: Keep template headers, markers, preambles, placeholders, the selection table, and links consistent.
# RELATES: instructions/documents/DOCUMENTS.md, instructions/maintenance/document-templates-design.md
# FLOW: Library files -> structural assertions.

from pathlib import Path
import re
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
LIBRARY = ROOT / "instructions" / "documents"
GUIDE = LIBRARY / "DOCUMENTS.md"
START = "<!-- template:start -->"
END = "<!-- template:end -->"
PREAMBLE_FIELDS = ("Class", "Use when", "Not for", "Output", "Budget")
HEADER = re.compile(
    r"\A<!--\n(?:SPDX-FileCopyrightText: .+\n)+SPDX-License-Identifier: .+\nRepository: instructions\n"
    r"File GUID: [0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\nCreated: \d{4}\n-->\n\n"
    r"<!-- AGENT: .+ -->\n")
LINK = re.compile(r"\]\(<?([^\s)>]+)>?\)")
EXTERNAL = ("https:", "http:", "mailto:", "#")
STRAY_ANGLE = re.compile(r"<(?!fill: |!--|/?(?:br|kbd|details|summary)\b)[A-Za-z]")


def templates():
    """Return every template file, which is every Markdown file except the guide."""
    return sorted(path for path in LIBRARY.rglob("*.md") if path != GUIDE)


def body(text):
    """Return the text that agents copy into a new document."""
    return text.split(START, 1)[1].split(END, 1)[0]


def outside_body(text):
    """Return the preamble and any text after the end marker."""
    if START not in text:
        return text
    return text.split(START, 1)[0] + text.split(END, 1)[1]


def selection_table():
    """Return the 'Select a template' section of the guide."""
    text = GUIDE.read_text()
    return text.split("## Select a template", 1)[1].split("\n## ", 1)[0]


class DocumentTemplateTests(unittest.TestCase):
    """Check the structure that agents rely on when they copy and fill a template."""

    def test_library_has_guide_and_templates(self):
        self.assertTrue(GUIDE.is_file())
        self.assertTrue(templates())

    def test_every_file_has_standard_header(self):
        for path in [GUIDE, *templates()]:
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                self.assertRegex(path.read_text(), HEADER)

    def test_every_template_has_one_ordered_marker_pair(self):
        for path in templates():
            text = path.read_text()
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                self.assertEqual((text.count(START), text.count(END)), (1, 1))
                self.assertLess(text.index(START), text.index(END))

    def test_every_preamble_names_required_fields(self):
        for path in templates():
            preamble = path.read_text().split(START, 1)[0]
            for field in PREAMBLE_FIELDS:
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), field=field):
                    self.assertRegex(preamble, rf"(?m)^\| {re.escape(field)} \| .+ \|$")

    def test_selection_table_lists_exactly_the_templates(self):
        listed = {(LIBRARY / unquote(target)).resolve() for target in LINK.findall(selection_table())}
        self.assertEqual(listed, {path.resolve() for path in templates()})

    def test_relative_links_outside_bodies_resolve(self):
        for path in [GUIDE, *templates()]:
            for target in LINK.findall(outside_body(path.read_text())):
                if target.startswith(EXTERNAL):
                    continue
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), target=target):
                    self.assertTrue((path.parent / unquote(target.split("#")[0])).exists())

    def test_bodies_contain_no_relative_links(self):
        for path in templates():
            for target in LINK.findall(body(path.read_text())):
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), target=target):
                    self.assertTrue(target.startswith(EXTERNAL))

    def test_bodies_mark_values_only_with_fill(self):
        for path in templates():
            for line in body(path.read_text()).splitlines():
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), line=line):
                    self.assertIsNone(STRAY_ANGLE.search(line))


if __name__ == "__main__":
    unittest.main()
```

Run `python3 -m unittest discover -s scripts/tests -p test_document_templates.py`. Expect failures, because the library does not exist.

### Task 2: DOCUMENTS.md

Write `instructions/documents/DOCUMENTS.md`. AGENT line: "Guide to the document template library: classes, budgets, common parts, filling, selection, and finishing checks."
Sections, in order:

1. `# Document templates`. Two short paragraphs: what the library is for, and that an agent reads this guide and then only the template it needs.
2. `## Classes`. The classes table from the design (class, opening, ends with, length rule, status values). Then the measurement rule and the `sed ... | wc -w` command, the rule that six pages is a ceiling, and the main-body and appendix rules.
3. `## Common parts`. The six common parts from the design, the Summary content, the metadata rule for published classes, and owner approval.
4. `## Writing rules`. Link to LANGUAGE.md. Inline labels: Assumption, Estimate, Hypothesis, Recommendation. Citation with access date. Confidence. Real and approved quotes only; `[HYPOTHETICAL]` only in internal drafts.
5. `## Fill a template`. Numbered steps: select a row; copy between the markers to the output path; add the header from COPYRIGHT_HEADER.md; fill each `<fill: ...>` value; delete each guide comment after its section is done; keep required sections, writing "None, because ..." when they do not apply; delete optional sections that do not apply; write links relative to the output file; set Status, never to Approved.
   State that output paths are defaults and that a path in project facts or a target guide takes priority.
6. `## Select a template`. Table: Template (relative link), Class, Use when, Output. Phase 1 rows only: messaging, PRD, bug report, KB article, incident update, Show HN.
7. `## Finishing checks`. The commands from the design: guide comments, `<fill:`, `[HYPOTHETICAL]` for GTM, word count, links.
8. `## Records defined elsewhere`. One sentence each: ADRs and `decisions.yaml`, `history.jsonl`, `CONVERSATION.md`, and status files follow WORKFLOW.md, not this library.

Run the test. Expect failures only for the missing templates.

### Task 3: Messaging template

Write `setup/messaging.md`. Preamble: Class Setup; Use when the product's audience, promise, and proof need one source for all GTM copy; Not for a single launch, which uses the GTM launch kit; Output `MESSAGING.md`; Budget about 1,500 words.
Body headings, in order, with a guide comment under each:
title `# <fill: product name> messaging and positioning`; metadata table (Status, Owner, Authors, Updated, Last reviewed, Related);
`## Summary`; `## Positioning statement` (the for, who, is a, that, unlike, it form); `## Audiences` (table: audience, what they care about, where to reach them);
`## Pain and promise`; `## Value pillars` (table: pillar, claim, proof ID, message; three rows); `## Proof points` (table: ID P1 onward, claim, evidence, source, date verified);
`## Origin story` with `### Canonical` and `### Short`; `## Voice and tone` (table: use, avoid); `## Boilerplate` with `### One line`, `### About 25 words`, `### About 100 words`, `### About paragraph`;
`## Names and terms` (capitalization, pronunciation, trademarks); `## Alternatives` (factual, never disparaging); `## Canonical links`; `## Open questions` (table: question, owner).
The Proof points guide states that every GTM claims check cites a proof ID from this table.

### Task 4: PRD template

Write `full/prd.md`. Preamble: Class Full document; Use when a feature needs agreed requirements before design; Not for technical approach, which uses technical-design; Output `specs/<topic>.prd.md`; Budget main body about 3,500 words, appendices unlimited.
Body: title `# <fill: feature name>: product requirements`; metadata table (Status, Owner, Authors, Updated, Related);
`## Summary`; `## Problem`; `## Goals and non-goals` with `### Goals` and `### Non-goals`; `## Users and journeys`;
`## Requirements` (table: ID, requirement, priority Must, Should, or Could; IDs R1 onward, one sentence each); `## Success metrics` (table: metric, baseline, target, method);
`## Scope and phases`; `## Dependencies`; `## Risks and tradeoffs`; `## Open questions` (table: question, owner, needed by);
`## Appendix A: Acceptance criteria` (one subsection per requirement ID; the guide forbids new requirements here); `## Appendix B: Evidence`; `## Appendix C: Alternatives considered`; `## Appendix D: Glossary`.

### Task 5: Bug report template

Write `records/bug-report.md`. Preamble: Class Short record; Use when a defect in this project is found or reported; Not for a defect in a dependency, which uses upstream-bug (phase 2), or for customer messages; Output `bugreports/<id>-<slug>.md`; Budget about 800 words, no appendices.
Body: title `# <fill: short symptom>`; metadata table (Status Open, Confirmed, Fixed, Verified, or Closed; Owner; Authors; Updated; Related);
`## Summary`; `## Environment` (table: build, OS, device, configuration); `## Steps to reproduce` (numbered); `## Expected and actual` with `### Expected` and `### Actual`;
`## Evidence` (redacted and linked; no secrets or customer data); `## Impact` (who, how often, workaround); `## Cause` (each statement labeled Hypothesis or Confirmed);
`## Fix` (failing test, commit or pull request); `## Related`; `## Open questions`.

### Task 6: KB article template

Write `user/kb-article.md`. Preamble: Class User-facing; Use when users search for an error code or a known symptom; Not for a task walkthrough, which uses how-to (phase 2); Output `docs/kb/<ERROR_CODE>.md` or `docs/kb/<id>-<slug>.md`; Budget no limit.
Body: hidden metadata comment (Status Draft or Published, Owner, Authors, Updated, Related, Error code);
title `# <fill: error code or symptom>: <fill: short title>`; `## Symptoms` (exact message and code, where it appears); `## Resolution` (numbered steps);
`## Workaround` (optional, with caveats); `## FAQ` (optional); `## Cause`; `## Applies to`; `## Status`; `## More information`; `## Related articles`.
A guide comment states that this order adapts the user-facing order because readers arrive by searching, and that the page is the target of the problem-details `type` URL in `instructions/LITERATE_ERRORS.md`.

### Task 7: Incident update template

Write `comms/incident-update.md`. Preamble: Class Customer comms; Use when an incident affects customers; Not for a known defect without an active incident, which uses known-issue (phase 2); Output `comms/<date>-<slug>.md`, one file per incident; Budget about 150 words per update.
Body: hidden metadata comment (Status Draft, Approved, or Sent; Owner; Authors; Updated; Related; Channel);
title `# <fill: service>: <fill: symptom>`; a guide comment: copy the block for the current stage, put the newest update first, and get owner approval before each send.
Four blocks, each a level-two heading `## <stage>: <fill: YYYY-MM-DD HH:MM> UTC` for Investigating, Identified, Monitoring, and Resolved, each with the bold labels What is happening, Who is affected, What to do now, Next update.
The Resolved block replaces Next update with Duration, Cause (confirmed only), and Postmortem summary.

### Task 8: Show HN template

Before writing, read <https://news.ycombinator.com/showhn.html> and <https://news.ycombinator.com/newsguidelines.html>. Record only limits and rules that a cited source states, with the date accessed.
Write `gtm/show-hn.md`. Preamble: Class GTM; Use when the product is something people can try now; Not for announcements, fundraising, or sign-up pages; Output `marketing/<product>/show-hn.md`; Budget title within the stated limit, first comment about 250 words.
Body: hidden metadata comment (Status Draft, Approved, or Published; Owner; Authors; Updated; Related);
`# Show HN: <fill: product name>`; `## Core message` (audience, pain, promise, proof IDs from `MESSAGING.md`); `## Submission` (table: Title `Show HN: <fill: name> – <fill: what it does>`, URL);
`## First comment` (why, how it works, what is hard, an open question, how to try it, license and price); `## Claims check` (table: claim, proof ID or verified fact);
`## Call to action`; `## Assets`; `## Platform limits` (table: limit, value, source, date checked); `## Posting checklist`; `## Disclosures`.

### Task 9: Discovery links

- `instructions/WORKFLOW.md`, Select shared concerns table: add the row from the design.
- `instructions/README.md`: after the line that selects PERSISTENCE.md and UI_UX.md, add `Use [document templates](documents/DOCUMENTS.md) for designs, requirements, plans, reviews, test plans, user documents, customer messages, and launch material.`
- `instructions/TESTING.md`, after the playbooks and bugreports line: `Write bug reports from the [bug report template](documents/records/bug-report.md).`
- `instructions/LITERATE_ERRORS.md`, section 5, after the JSON example: `Point type at a knowledge base article written from the [KB article template](documents/user/kb-article.md).`

Run the test. Expect it to pass.

### Task 10: Trial fill

In the session scratchpad, fill each phase 1 template once and run the finishing checks on the result. Do not commit these samples.
Use Monoleaf for messaging and Show HN, with facts from `~/Work/pvk2007/rapid/marketing/monoleaf/`. Use the document template library for the PRD.
Use `DOC_WRITE_LOCK_COLLISION` from LITERATE_ERRORS.md for the KB article. Label the bug report and incident update samples as examples.
Fix each template problem that the fill shows. Give the owner the sample paths for review.

### Task 11: Records and verification

- CHANGELOG.md: a dated entry for the guide and the six templates.
- CONVERSATION.md: the request and a summary of the result.
- `agentknowledge/history.jsonl`: one line with the files and a summary.
- `agentknowledge/decisions.yaml`: ADR-014, "Add a document template library with six classes and copy markers".
- `instructions/maintenance/instructions.status.md`: a dated section that names phase 2 as next.
- Run `python3 scripts/update_template_baseline.py --apply` last, after every other file is final.

## Verification

- `python3 -m unittest discover -s scripts/tests`
- `./configure.sh --check`
- `python3 scripts/update_template_baseline.py` reports a current baseline.
- `git diff --check`
- Each phase 1 sample passes the finishing checks.

## Phase 2

After owner review of phase 1, write a phase 2 plan for the other 33 templates, their selection table rows, and the remaining guide links from the design.
For each GTM template, read the platform's own rule on generated text and record it in the Generated text row.
