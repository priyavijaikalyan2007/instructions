<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: f8cfa3fd-d180-41de-9f8f-95bca5c58860
Created: 2027
-->

<!-- AGENT: Short-record template for a research note: question, rated sources, cited findings, labeled interpretation, gaps, and implications. -->

# Research note template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | A question needs cited sources and findings |
| Not for | A recommendation between options, which uses the strategy analysis template |
| Output | `research/<date>-<topic>.md` |
| Budget | About 800 words. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: the question>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who asked the question> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to the discussion or analysis that uses this note> |

<!-- guide: Status is Draft until the findings are checked, then Final. A Final note is not edited: write a new note and link it. -->

## Summary

<!-- guide: Three sentences at most. The answer as far as the evidence goes, the confidence, and the largest gap. -->

## Question

<!-- guide: The question exactly as asked, and what the answer will be used for. -->

## Sources

<!-- guide: Every source used. Rate reliability from the source type, its age, and whether others confirm it. -->

| Source | Type | Date accessed | Reliability and reason |
| --- | --- | --- | --- |
| <fill: title and link or path> | <fill: primary, official, research, news, or opinion> | <fill: YYYY-MM-DD> | <fill: High, Medium, or Low, and why> |

## Findings

<!-- guide: What the sources say, each finding with its citation. Report disagreement between sources instead of choosing one silently. -->

## Interpretation

<!-- guide: What the findings mean for the question. Label each statement Assumption, Estimate, Hypothesis, or Recommendation. -->

## Gaps and confidence

<!-- guide: What the sources do not answer, the overall confidence, and the reason for it. -->

## Implications

<!-- guide: What this means for the work that asked the question, and what to research next. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
