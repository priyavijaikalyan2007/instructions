<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: c4794190-773b-4155-ba72-79ae8d0a5596
Created: 2027
-->

<!-- AGENT: Full-document template for a blameless postmortem: impact, timeline, causes, lessons, action items, and customer summary. -->

# Postmortem template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | An incident affected users or data, or the owner chooses to review a near miss |
| Not for | Live customer updates, which use the incident update template, or a defect without an incident, which uses the bug report template |
| Output | `postmortems/<date>-<slug>.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: YYYY-MM-DD>: <fill: incident title>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the postmortem> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to incident updates, bug reports, and fixes> |

<!-- guide: Status is Draft, In review, Approved, or Superseded. Only the owner sets Approved. -->
<!-- guide: Postmortems are blameless. Describe what the system and the process allowed, not who made a mistake. Name roles, not people, in the timeline. -->

## Summary

<!-- guide: Five sentences at most. What happened, the impact, the cause, the most important action item, and who owns the actions. -->

## Impact

<!-- guide: Who was affected, how many, for how long, and what happened to their data. Give numbers with their source. Label each number that is not measured as an Estimate. -->

## Timeline

<!-- guide: Times in UTC. Include the start of the problem, detection, each response step, mitigation, and resolution. Cite the source of each entry. -->

| Time (UTC) | Event | Source |
| --- | --- | --- |
| <fill: YYYY-MM-DD HH:MM> | <fill: event> | <fill: log, alert, or chat link> |

## Detection and response

<!-- guide: How we found out, how long that took, and how the response went. Say whether an alert or a customer found it first. -->

## Causes

<!-- guide: The trigger and the contributing factors. Label each statement Confirmed or Hypothesis. Ask why until you reach causes that the team can change. -->

## What went well, what went badly, and where we were lucky

### What went well

<!-- guide: Practices and tools that limited the impact. -->

### What went badly

<!-- guide: Gaps that made the incident longer or worse. -->

### Where we were lucky

<!-- guide: Conditions that limited the impact by chance and that we cannot count on next time. -->

## Action items

<!-- guide: Each action prevents a recurrence, detects it sooner, or reduces its impact. Each action has one owner, a due date, and a tracking link. -->

| Action | Type | Owner | Due | Link |
| --- | --- | --- | --- | --- |
| <fill: action> | <fill: Prevent, Detect, or Mitigate> | <fill: person> | <fill: YYYY-MM-DD> | <fill: issue link> |

## Customer-facing summary

<!-- guide: Plain text that the Resolved block of the incident update links to or quotes. What happened, who was affected, the confirmed cause, and what we are changing. No internal names or systems. The owner approves it before it is shared. -->

## Risks and tradeoffs

<!-- guide: Risks that remain until the action items are done, and the tradeoffs in the chosen actions. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Logs

<!-- guide: Relevant log excerpts, with secrets and personal data removed. This appendix adds detail only. It never adds a cause or an action. -->

## Appendix B: Graphs

<!-- guide: Graphs of the impact and the recovery, each with its source and time range in UTC. -->

## Appendix C: Chat excerpts

<!-- guide: Excerpts that show decisions during the response. Redact names, secrets, and customer details. Write "None, because" when no excerpt is needed. -->
<!-- template:end -->
