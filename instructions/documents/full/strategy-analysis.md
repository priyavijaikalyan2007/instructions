<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 24f6386c-e6f9-4d30-ba06-397d4ca5b866
Created: 2027
-->

<!-- AGENT: Full-document template for a strategy analysis: question, options, evaluation, recommendation, assumptions, and decision needed. -->

# Strategy analysis template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | The owner needs a recommendation between options |
| Not for | Collecting sources without a recommendation, which uses the research note template |
| Output | `analysis/<date>-<topic>.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: the question>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who decides> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to research notes, discussions, and earlier analyses> |

<!-- guide: Status is Draft, In review, Approved, or Superseded. Only the owner sets Approved. A superseded analysis links to its replacement. -->

## Summary

<!-- guide: Five sentences at most. The question, why it matters now, the recommendation, the main risk, and who decides by when. A reader who stops here knows what is being asked. -->

## The question and why now

<!-- guide: The decision to make, stated as a question with a clear answer. Say what changed to make it urgent and what it costs to wait. -->

## Context

<!-- guide: The facts that the reader needs, each with a citation and the date accessed. Keep interpretation out of this section. -->

## Options

<!-- guide: One paragraph for each option. Always include doing nothing. Each option must be something that the owner can actually choose. -->

## Evaluation

<!-- guide: State the criteria and their weights, if any, before the comparison. Then compare every option against every criterion. Put detailed analysis in Appendix D. -->

| Option | <fill: criterion> | <fill: criterion> | <fill: criterion> |
| --- | --- | --- | --- |
| <fill: option> | <fill: result> | <fill: result> | <fill: result> |

## Recommendation

<!-- guide: Label it Recommendation. Give the reasons from the evaluation. State what evidence would change the recommendation. -->

## Assumptions and confidence

<!-- guide: Every assumption that the recommendation depends on, with a confidence level, the reason for it, and how to test it. -->

| Assumption | Confidence | Reason | How to test |
| --- | --- | --- | --- |
| <fill: assumption> | <fill: High, Medium, or Low> | <fill: reason> | <fill: test or evidence to collect> |

## Decision needed

<!-- guide: Who decides, by when, and what happens if no decision is made by then. -->

## Risks and tradeoffs

<!-- guide: The main risks of the recommended option and how to reduce them. What the recommendation gives up compared with the other options. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Data

<!-- guide: Tables and data behind the evaluation, with sources. Use CSV files beside this document for tables that others will import. This appendix adds detail only. It never adds a recommendation. -->

## Appendix B: Models

<!-- guide: Each model with its inputs, method, and outputs, labeled Estimate. Write "None, because" when the analysis uses no model. -->

## Appendix C: Source summaries

<!-- guide: A short summary of each important source, with its link and the date accessed. -->

## Appendix D: Detailed option analysis

<!-- guide: The full reasoning for each option against each criterion. -->
<!-- template:end -->
