<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: c762d4ad-fd85-4164-aa43-bfec18bb9745
Created: 2026
-->

<!-- AGENT: Full-document template for a product requirements document with numbered requirements and acceptance-criteria appendix. -->

# PRD template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | A feature needs agreed requirements before design starts |
| Not for | The technical approach. Use the technical design template for that. |
| Output | `specs/<topic>.prd.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: feature name>: product requirements

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the requirements> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to PRODUCT.md, journeys, design, and test plan> |

## Summary

<!-- guide: Five sentences at most. The problem, why it matters now, what we propose to build, the main risk, and who decides by when. A reader who stops here knows what is being asked. -->

## Problem

<!-- guide: Who has the problem, what it costs them, and how we know. Give evidence with sources: research, support data, or measurements. Label anything that is not established as an Assumption. Link personas in PRODUCT.md instead of describing them again. -->

## Goals and non-goals

### Goals

<!-- guide: Outcomes for users or the business, each one measurable through a success metric below. Not features. -->

### Non-goals

<!-- guide: What this work will not do, including things that readers could reasonably expect. Give the reason for each. -->

## Users and journeys

<!-- guide: The personas that this feature serves and the journeys that it changes. Link each journey document. Describe a journey here only in one sentence. -->

## Requirements

<!-- guide: One sentence for each requirement. Say what the product must do, not how. Number them R1, R2, and onward, and never reuse a number. Tests and playbooks cite these IDs. Must: the release fails without it. Should: important, but the release can ship without it. Could: only if time allows. Put acceptance criteria in Appendix A. -->

| ID | Requirement | Priority |
| --- | --- | --- |
| R1 | <fill: requirement> | <fill: Must, Should, or Could> |

## Success metrics

<!-- guide: How we will know the goals are met. Each metric has a current value and a target. When there is no baseline yet, write "None, because" and say how it will be measured first. -->

| Metric | Baseline | Target | Method |
| --- | --- | --- | --- |
| <fill: metric> | <fill: current value> | <fill: target and date> | <fill: how and where it is measured> |

## Scope and phases

<!-- guide: What ships first and what follows, with the requirement IDs in each phase. State what is out of scope for each phase. -->

## Dependencies

<!-- guide: Teams, systems, vendors, approvals, or other work that this depends on. Give an owner for each. Write "None, because" when there are none. -->

## Risks and tradeoffs

<!-- guide: The main risks, their effect, and how we reduce them. The tradeoffs made in these requirements and what we gave up. Link Appendix C for alternatives. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Acceptance criteria

<!-- guide: One subsection for each requirement ID. Each criterion is a testable statement, such as Given, When, Then. These criteria refine the requirements. They never add a requirement. -->

### R1

- <fill: testable criterion>

## Appendix B: Evidence

<!-- guide: Research, data, and sources that support the problem and the requirements, with links and dates accessed. -->

## Appendix C: Alternatives considered

<!-- guide: Other ways to solve the problem, and why each one was not chosen. -->

## Appendix D: Glossary

<!-- guide: Optional. Delete it when PRODUCT.md already defines every term that this document uses. -->

| Term | Meaning |
| --- | --- |
| <fill: term> | <fill: meaning> |
<!-- template:end -->
