<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 2b694d21-cfd5-4017-9ef8-ec3e1443f6b8
Created: 2027
-->

<!-- AGENT: Customer comms template for a known-issue notice: symptom, affected versions, workaround, and fix status. -->

# Known issue template

| Field | Value |
| --- | --- |
| Class | Customer comms |
| Use when | A confirmed defect affects users and no incident is active |
| Not for | An outage in progress, which uses the incident update template |
| Output | `comms/<date>-<slug>.md` |
| Budget | About 300 words |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves the notice>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Channel: <fill: status page, email, in-app, or a list>
Related: <fill: bug report and KB article>
-->

# Known issue: <fill: symptom in the user's words>

<!-- guide: Plain and honest. Apologize once when we caused the problem. State no cause before it is confirmed. Give no date that the owner has not approved. The owner approves the notice before it is sent. -->

## What is happening

<!-- guide: The symptom as users see it, in their words, with the exact error message if there is one. -->

## Who is affected

<!-- guide: The versions, platforms, and configurations affected, so that each reader can tell whether it applies to them. -->

## What to do

<!-- guide: The workaround, as numbered steps, and its limits. When there is no workaround, say so. -->

## What happens next

<!-- guide: The fix status, such as under investigation or fixed in a named version, and where to follow it, such as a KB article or status page. -->
<!-- template:end -->
