<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 39cd3fad-9d65-4db0-856d-8be28f199ddd
Created: 2027
-->

<!-- AGENT: Short-record template for an implementation plan: approved decisions, files, interfaces, one-line tasks, verification, and rollback. -->

# Implementation plan template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | Approved requirements or a design need ordered tasks before code is written |
| Not for | The design itself, which uses the technical design template |
| Output | `specs/<topic>.plan.md` |
| Budget | About 800 words, not counting the task list. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: topic>: implementation plan

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the plan> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to the PRD, design, and status file> |

<!-- guide: Status moves through Draft, Approved (by the owner), In progress, and Done. -->

## Summary

<!-- guide: Three sentences at most. What the plan delivers, the main risk, and who approves it. -->

## Links

<!-- guide: The PRD, the design, and the ADRs that this plan implements. -->

## Approved decisions

<!-- guide: Only the decisions that the owner made, each with where it was recorded. A choice made while writing the plan is a Recommendation: list it in Open questions. -->

## Files to change

| File | Change |
| --- | --- |
| <fill: path> | <fill: create, modify, or delete, and what changes> |

## Interfaces

<!-- guide: The names, signatures, and types that later tasks depend on. A task author sees this section to learn what neighboring tasks produce. Write "None, because" when tasks share no interface. -->

## Pattern and layering check

<!-- guide: Follow the Plan step in instructions/WORKFLOW.md. Name each pattern selected from instructions/GOF_PATTERNS.md and why, or write "No pattern required - simple function/class suffices." Then confirm the layering: logic in services, transport concerns at the edges, and thin entry points. -->

## Tasks

<!-- guide: One line for each task: the change, its test, and its check. More than about 15 tasks splits into phases with one plan each. Code belongs in commits, not in this plan. -->

1. <fill: change>. Test: <fill: test that fails first>. Check: <fill: command>.

## Verification

<!-- guide: The commands that prove the whole plan works, with the expected result of each. -->

## Rollback

<!-- guide: How to undo the change, including data and configuration. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
