<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: ede634d0-d098-4661-b412-c74f0b47dd07
Created: 2027
-->

<!-- AGENT: Short-record template for a review or audit: verdict, scope, method, findings with severity, and verification. -->

# Review template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | Code, a document, or a system needs a recorded review or audit |
| Not for | One defect, which uses the bug report template |
| Output | `reviews/<date>-<topic>.md` |
| Budget | About 800 words. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# Review: <fill: topic>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Open | <fill: person who acts on the findings> | <fill: reviewers, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to the change, design, or system reviewed> |

<!-- guide: Status is Open until every blocker and major finding is resolved or accepted by the owner, then Resolved. -->

## Summary

<!-- guide: Three sentences at most. The verdict, the most important finding, and what must happen next. -->

## Verdict

<!-- guide: Approve, Changes needed, or Blocked, with the reason in one or two sentences. -->

## Scope

<!-- guide: What was reviewed, at which commit or version, and what was not reviewed. A reader must not assume that unreviewed parts passed. -->

## Method

<!-- guide: How the review was done: reading, tests run, tools, checklists, and the time spent. -->

## Findings

<!-- guide: One row for each finding, most severe first. Severity is Blocker (must fix before release), Major (should fix), Minor (fix when convenient), or Nit (style). Status is Open, Fixed, or Accepted by the owner. Write "None, because" when there are no findings. -->

| ID | Severity | Location | Finding | Recommendation | Status |
| --- | --- | --- | --- | --- | --- |
| <fill: F1> | <fill: Blocker, Major, Minor, or Nit> | <fill: file and line, or section> | <fill: what is wrong and its effect> | <fill: what to do> | <fill: Open> |

## Verification

<!-- guide: The commands run and their results, and the checks that confirmed each fix. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
