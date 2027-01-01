<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: b9800f11-f5df-45bc-b760-d9830cd0fd37
Created: 2026
-->

<!-- AGENT: User-facing template for a knowledge base article about one error code or known symptom. -->

# KB article template

| Field | Value |
| --- | --- |
| Class | User-facing |
| Use when | Users search for an error code or a known symptom |
| Not for | A walkthrough of a task, or an active incident |
| Output | `docs/kb/<ERROR_CODE>.md` for an error code, or `docs/kb/<id>-<slug>.md` for a symptom without a code |
| Budget | No limit |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.
A KB article for an error code is the page that the problem-details `type` URL in [LITERATE_ERRORS.md](../../LITERATE_ERRORS.md#5-json-structure-api-responses) points to.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves publication>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Error code: <fill: exact error code, or None>
Related: <fill: bug report, release notes, and other KB articles>
-->

# <fill: error code or symptom>: <fill: short title in the user's words>

<!-- guide: Readers arrive here from a search or an error message. So this page puts the symptom first, then the fix, then the explanation. It adapts the user-facing order: Symptoms is what this is for, Resolution is how to use it, Workaround is what to watch out for, and the sections after FAQ are the details. -->

## Symptoms

<!-- guide: Quote the exact message and error code that the user sees, so that a search finds this page. Say where it appears and what the user was trying to do. -->

## Resolution

<!-- guide: Numbered steps, one action each. Put a warning before any step that deletes data or cannot be undone. Say what the user sees when the problem is gone. When there is no fix yet, write "None, because" and point to the workaround. -->

1. <fill: step>

## Workaround

<!-- guide: Optional. Delete it when the resolution works for everyone. Otherwise give the steps and say what the workaround costs or risks. -->

## FAQ

<!-- guide: Optional. Delete it when there are no common questions yet. Write each question in the user's words. -->

### <fill: question>

<fill: answer>

## Cause

<!-- guide: Why this happens, in plain words. Do not expose internal system names, hosts, or security details. -->

## Applies to

<!-- guide: Products, versions, platforms, and plans affected. -->

## Status

<!-- guide: Fixed in a stated version, under investigation, or working as designed. Update this section when the status changes. -->

## More information

<!-- guide: Optional. Delete it when there is nothing more to add. Background, limits, and links to user guides or reference pages. -->

## Related articles

<!-- guide: Links to KB articles about related errors or symptoms. Write "None, because" when there are none. -->
<!-- template:end -->
