<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: a4694cfe-62a1-4b88-9240-8ff36c73c56e
Created: 2026
-->

<!-- AGENT: Short-record template for a bug report in this project: reproduction, evidence, impact, cause, and fix. -->

# Bug report template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | Someone finds or reports a defect in this project |
| Not for | A defect in a dependency or vendor product, or a message to customers |
| Output | `bugreports/<id>-<slug>.md` |
| Budget | About 800 words. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: short symptom>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Open | <fill: person responsible for the fix> | <fill: reporter and authors> | <fill: YYYY-MM-DD> | <fill: links to the requirement, test, and customer messages> |

<!-- guide: Status moves through Open, Confirmed (reproduced), Fixed (change merged), Verified (checked on a build), and Closed. -->

## Summary

<!-- guide: Two or three sentences. What goes wrong, for whom, and how bad it is. -->

## Environment

| Item | Value |
| --- | --- |
| Build or version | <fill: build number or commit> |
| Operating system | <fill: name and version> |
| Device or browser | <fill: device, browser, and version> |
| Configuration | <fill: settings, flags, or account type that matter> |

## Steps to reproduce

<!-- guide: The shortest sequence that shows the defect, starting from a known state. Use sample data. Say how often the steps reproduce it, such as 3 of 5 attempts. -->

1. <fill: step>

## Expected and actual

### Expected

<!-- guide: What should happen. Cite the requirement ID or document that says so, when one exists. -->

### Actual

<!-- guide: What happens instead. Quote error messages and codes exactly. -->

## Evidence

<!-- guide: Link logs, screenshots, and recordings. Remove secrets, tokens, personal data, and customer data before you attach anything. Store large files beside this report and link them. -->

## Impact

<!-- guide: Who is affected, how often, and what it costs them. Say whether a workaround exists and describe it. -->

## Cause

<!-- guide: Label each statement Hypothesis or Confirmed. A cause is Confirmed only when a test or a measurement shows it. Write "None, because" the cause is not yet known, until there is a hypothesis. -->

## Fix

<!-- guide: Link the test that reproduces the defect and failed before the fix. Then link the commit or pull request, and the build where the fix was verified. Write "None, because" no fix exists yet, until there is one. -->

## Related

<!-- guide: Duplicate reports, an upstream bug filing, customer messages, and KB articles. Write "None, because" when there are none. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner |
| --- | --- |
| <fill: question> | <fill: person> |
<!-- template:end -->
