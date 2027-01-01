<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 388e9bc3-e97d-4d5e-9269-4a2b744ff58d
Created: 2027
-->

<!-- AGENT: User-facing template for a how-to page that completes one task, with a getting-started variant. -->

# How-to template

| Field | Value |
| --- | --- |
| Class | User-facing |
| Use when | A user needs to complete one task |
| Not for | A whole feature, which uses the user guide template, or an error code, which uses the KB article template |
| Output | `docs/how-to/<task>.md`, or the DOCUMENTATION.md location for its category |
| Budget | No limit |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves publication>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Version: <fill: product version that the steps were run against>
Related: <fill: user guide, reference, and KB articles>
-->

# How to <fill: task>

<!-- guide: Run every step and example against the stated version. Screenshots use sample data. The verified-fact rules in instructions/DOCUMENTATION.md apply. When you could not run them, say so in the Version line and keep the status Draft until someone does. -->
<!-- guide: For a getting-started page, use the title "Get started with" and the product name, reach one first success with the defaults, and move every option to Details. -->

## What this is for

<!-- guide: The outcome in one sentence, who it is for, and about how long it takes. -->

## How to use it

### Before you start

<!-- guide: What the user needs first: accounts, permissions, versions, and files. Write "Nothing" when there is nothing. -->

### Steps

<!-- guide: One action for each step, with the expected result after it. Put each warning directly before the step that it affects, not after. -->

1. <fill: action>

   <fill: what the user sees when the step worked>

## Watch out for

<!-- guide: Irreversible actions, limits, costs, and effects on other users or data. Write "None, because" when there are none. -->

## FAQ

<!-- guide: Questions that users actually ask about this task, each with a direct answer in its first sentence. Delete this section when there are none yet. -->

## Details

### Variations

<!-- guide: Other ways to do the task, such as on another platform or from the command line. Delete when there are none. -->

### How it works

<!-- guide: What happens behind the steps, for users who want to understand. Delete when it adds nothing. -->

### Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| <fill: what the user sees> | <fill: why> | <fill: what to do, or a KB article link> |

### Related

<!-- guide: Links to the user guide, reference, and other how-to pages. -->
<!-- template:end -->
