<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 76011a1a-d1f2-4022-943c-412e40c6e1a2
Created: 2027
-->

<!-- AGENT: Short-record template for an operational runbook: triggers, access, safety, steps with expected results, verify, rollback, escalation. -->

# Runbook template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | An operational task must be repeatable by someone on call |
| Not for | User instructions, which use the how-to template, or manual tests, which use the test playbook template |
| Output | `runbooks/<service>-<task>.md` |
| Budget | About 800 words. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: service>: <fill: task>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Current | <fill: person or team that owns the service> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to ARCHITECTURE.md, dashboards, and related runbooks> |

<!-- guide: Status is Current or Superseded. A superseded runbook links to its replacement. Test the runbook after each change to the service. -->

## Summary

<!-- guide: Two sentences. What the task does and how long it takes. -->

## When to use it

<!-- guide: The alerts, symptoms, or requests that start this task. Also say when not to use it and what to use instead. -->

## Access needed

<!-- guide: The roles and tools needed. Name each secret by its name in the secret store, never its value. Follow instructions/SECRET_HANDLING.md. -->

## Safety

<!-- guide: Read before any step. The blast radius if a step goes wrong, whether approval is needed and from whom, and the times when the task must not run. -->

## Steps

<!-- guide: One row for each step. Give the exact command, the expected result, and what to do when the result differs. Never continue after an unexpected result without reading the last column. -->

| Step | Command | Expected result | If different |
| --- | --- | --- | --- |
| 1 | <fill: command> | <fill: output or state> | <fill: stop, roll back, or escalate> |

## Verify

<!-- guide: How to confirm that the task worked, with commands and expected results. -->

## Rollback

<!-- guide: How to undo each step, in reverse order. Write "None, because" when the task changes nothing, with the reason. -->

## Escalation

<!-- guide: Who to contact, how, and when: for example, after 15 minutes without progress or at any data loss. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
