<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 63e99060-9fcd-4259-a0e9-e48b098d08ff
Created: 2027
-->

<!-- AGENT: Full-document template for a user journey: persona, trigger, steps, failure paths, success state, and surfaces. -->

# User journey template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | A flow across screens or steps needs agreement before design or testing |
| Not for | Requirements, which use the PRD template, or test steps, which use the test playbook template |
| Output | `specs/<journey>.journey.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: persona>: <fill: goal>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the journey> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to PRODUCT.md, the PRD, and designs> |

<!-- guide: Status is Draft, In review, Approved, or Superseded. Only the owner sets Approved. A superseded journey links to its replacement. -->

## Summary

<!-- guide: Five sentences at most. Who the user is, what they want, where the journey is hard today or at risk, what this journey proposes, and who decides by when. -->

## Persona and goal

<!-- guide: Link to the persona in PRODUCT.md instead of describing it again. State the goal in the user's words. -->

## Trigger and starting state

<!-- guide: What makes the user start, where they are, what they already have, and what they already know. -->

## Steps

<!-- guide: The main path from the trigger to the success state. One row for each user action. Link each step to the requirement ID that it depends on. -->

| Step | User action | System response | Pain or risk | Requirement |
| --- | --- | --- | --- | --- |
| 1 | <fill: what the user does> | <fill: what the system shows or does> | <fill: friction, confusion, or failure risk, or None> | <fill: requirement ID> |

## Alternate and failure paths

<!-- guide: Every way the journey can leave the main path: errors, cancellations, missing permissions, lost connections, and other choices. Each path needs a recovery. -->

| At step | Condition | What the user sees | Recovery |
| --- | --- | --- | --- |
| <fill: step number> | <fill: condition> | <fill: message or screen> | <fill: how the user gets back on track> |

## Success state

<!-- guide: How the user knows that they are done, and what is true in the system afterwards. -->

## Surfaces touched

<!-- guide: Each screen, app, email, notification, or API that the journey uses, on which platforms. -->

## Risks and tradeoffs

<!-- guide: The main risks to the journey and how we reduce them. The tradeoffs made, such as fewer steps against more control, and what we gave up. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Edge cases

<!-- guide: Rare conditions that need defined behavior, such as very large inputs, first use, and accessibility settings. This appendix adds detail only. It never adds a requirement. -->

## Appendix B: Wireframes or screenshots

<!-- guide: Images for the main steps, using sample data only. Write "None, because" when there are no images yet. -->

## Appendix C: Research evidence

<!-- guide: The research behind the pains and risks, with links and dates. Write "None, because" when the journey is not yet researched, and label the pains as Assumptions. -->
<!-- template:end -->
