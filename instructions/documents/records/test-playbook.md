<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: d5371ce1-04c7-4d81-a3b1-fd83b68061ce
Created: 2027
-->

<!-- AGENT: Short-record template for a manual test playbook: preconditions, numbered steps by requirement, cleanup, and a results log. -->

# Test playbook template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | A manual test must be run the same way each time |
| Not for | Test planning, which uses the manual test plan template |
| Output | `playbooks/<topic>.playbook.md` |
| Budget | About 800 words, not counting the results log. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: topic>: test playbook

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Current | <fill: person who maintains the playbook> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: link to the test plan> |

<!-- guide: Status is Current or Superseded. A superseded playbook links to its replacement. Update the steps when the product changes, and record the change in Updated. -->

## Summary

<!-- guide: Two sentences. What the playbook checks and how long one run takes. -->

## Links

<!-- guide: The test plan and the requirement IDs that this playbook covers. -->

## Preconditions

<!-- guide: The build, device, accounts, sample data, and the steps that reset the state before each run. Never use real customer data. -->

## Steps

<!-- guide: One action for each step, with an expected result that a tester can check without judgment. -->

| Step | Action | Expected result | Requirement |
| --- | --- | --- | --- |
| 1 | <fill: action> | <fill: what the tester sees> | <fill: requirement ID> |

## Cleanup

<!-- guide: How to return accounts, data, and devices to their starting state. Write "None, because" when the run changes nothing. -->

## Results log

<!-- guide: One row for each run, newest first. Record a result for every step: Pass, Fail, or Blocked. Link a bug report for each failure. -->

| Date | Tester | Build | Device | Results | Bugs |
| --- | --- | --- | --- | --- | --- |
| <fill: YYYY-MM-DD> | <fill: person or agent session> | <fill: build> | <fill: device and OS> | <fill: for example 1 Pass, 2 Fail, 3 Blocked> | <fill: bug report links, or None> |

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
