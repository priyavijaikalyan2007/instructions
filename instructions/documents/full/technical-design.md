<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: f9b2a7a8-6d0d-4dbb-a7d7-d8e988b851e8
Created: 2027
-->

<!-- AGENT: Full-document template for a technical design: proposed design, options, decisions as ADRs, testing, rollout, and appendices. -->

# Technical design template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | A change needs an agreed technical approach before implementation starts |
| Not for | Requirements, which use the PRD template, or a task list, which uses the implementation plan template |
| Output | `specs/<topic>.design.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: topic>: technical design

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the design> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to the PRD, ARCHITECTURE.md, and ADRs> |

<!-- guide: Status is Draft, In review, Approved, or Superseded. Only the owner sets Approved. A superseded design links to its replacement. -->

## Summary

<!-- guide: Five sentences at most. The problem, why it matters now, the proposed design, the main risk, and who decides by when. A reader who stops here knows what is being asked. -->

## Context

<!-- guide: Link to the PRD and ARCHITECTURE.md instead of repeating them. List the requirement IDs that this design addresses. State the constraints that shaped the design. -->

## Goals and non-goals

### Goals

<!-- guide: Technical outcomes that the design must achieve, each one testable. -->

### Non-goals

<!-- guide: Things that a reader might expect this design to do and that it does not. -->

## Proposed design

<!-- guide: One diagram, then the components, the data flow, and the interfaces in summary. Put full interfaces and schemas in Appendix A and sequence diagrams in Appendix B. A reader must understand the design from this section alone. -->

## Options considered

<!-- guide: Every option that was seriously considered, including the chosen one. Put the detailed analysis in Appendix C. -->

| Option | Summary | Benefits | Costs | Chosen, or why not |
| --- | --- | --- | --- | --- |
| <fill: option> | <fill: one sentence> | <fill: benefits> | <fill: costs and risks> | <fill: Chosen, or the reason it was rejected> |

## Key decisions

<!-- guide: One line for each decision, with a link to its ADR ID in agentknowledge/decisions.yaml. A decision without an ADR entry is a Recommendation until the owner decides. -->

## Security, privacy, and performance

<!-- guide: What changes for authentication, authorization, personal data, secrets, and performance. Put the threat model in Appendix E and performance estimates, with inputs and method, in Appendix D. Write "None, because" for an area that this design does not change. -->

## Testing strategy

<!-- guide: How each requirement ID is tested: unit, integration, end to end, or manual playbook. Name the tests that fail before the change and pass after it. -->

## Rollout, migration, and rollback

<!-- guide: The order of deployment, feature flags, data migration, how to know that the rollout works, and how to roll back, including data. -->

## Risks and tradeoffs

<!-- guide: The main risks, their effect, and how we reduce them. The tradeoffs made in this design and what we gave up. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Interfaces and schemas

<!-- guide: Full API, function, event, and data schemas. This appendix adds detail only. It never adds a requirement or a decision. Write "None, because" when the design adds no interface. -->

## Appendix B: Sequence diagrams

<!-- guide: One sequence diagram for each flow that the design changes. Write "None, because" when no flow changes. -->

## Appendix C: Option analysis

<!-- guide: The detailed comparison behind the Options considered table, with the evidence for each benefit and cost. -->

## Appendix D: Performance estimates

<!-- guide: Each estimate with its inputs and method, labeled Estimate. Write "None, because" when performance does not change. -->

## Appendix E: Threat model

<!-- guide: Assets, entry points, threats, and mitigations. Write "None, because" when the design changes no security boundary. -->
<!-- template:end -->
