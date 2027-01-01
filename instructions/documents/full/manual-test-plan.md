<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: a2b45bf4-6286-4f13-8bce-240ef6a5d167
Created: 2027
-->

<!-- AGENT: Full-document template for a manual test plan: scope, risk areas, approach, environments, criteria, and test cases by requirement. -->

# Manual test plan template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | A release or feature needs planned manual testing |
| Not for | The steps of one test, which use the test playbook template |
| Output | `playbooks/<topic>.test-plan.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: topic>: manual test plan

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the plan and its exit> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to the PRD, design, and playbooks> |

<!-- guide: Status is Draft, In review, Approved, or Superseded. Only the owner sets Approved. A superseded plan links to its replacement. -->

## Summary

<!-- guide: Five sentences at most. What is tested, why manual testing is needed, the highest risk, when testing ends, and who decides that it passed. -->

## Scope

<!-- guide: What is in scope and out of scope, the builds under test, and the requirement IDs covered. Say why each out-of-scope item is excluded. -->

## Risk areas

<!-- guide: The areas most likely to fail or most costly if they fail. Priority sets the order of testing. -->

| Area | Risk | Priority | Reason |
| --- | --- | --- | --- |
| <fill: area> | <fill: what could go wrong> | <fill: High, Medium, or Low> | <fill: why> |

## Approach

<!-- guide: How each area is tested: exploratory sessions, scripted playbooks, accessibility checks, and device coverage. Link each playbook. -->

## Environments and test data

<!-- guide: The environments, accounts, and data sets used. Never use real customer data. Say how test data is created and reset. -->

## Entry and exit criteria

<!-- guide: What must be true before testing starts, such as a build and its automated tests passing. What must be true to finish, such as every High case passing and no open blocker bugs. -->

## Owners and schedule

<!-- guide: Who tests each area and by when. -->

## Risks and tradeoffs

<!-- guide: Risks to the testing itself, such as missing devices or late builds, and the coverage that was traded for time. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Test cases

<!-- guide: One row for each case. Each case maps to a requirement ID and links to the playbook that runs it. This appendix adds detail only. It never adds a requirement. -->

| ID | Requirement | Case | Playbook | Priority |
| --- | --- | --- | --- | --- |
| <fill: T1> | <fill: requirement ID> | <fill: what is checked> | <fill: playbook link> | <fill: High, Medium, or Low> |

## Appendix B: Device and browser matrix

<!-- guide: The devices, operating system versions, and browsers for each area. Write "None, because" when the product runs on one platform only. -->
<!-- template:end -->
