<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 471d3898-5a61-478f-8fb6-274285e5d427
Created: 2027
-->

<!-- AGENT: Customer comms template for a deprecation or breaking change: what changes, who is affected, dates, and what to do. -->

# Deprecation notice template

| Field | Value |
| --- | --- |
| Class | Customer comms |
| Use when | A feature, API, or version will change incompatibly or be removed |
| Not for | Routine release notes, which use the release notes template |
| Output | `comms/<date>-<slug>.md` |
| Budget | About 300 words |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves the notice and its dates>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Channel: <fill: email, in-app, documentation banner, or a list>
Related: <fill: migration guide, release notes, and ADR>
-->

# <fill: what changes>

<!-- guide: Plain and honest. Give no date that the owner has not approved. The minimum notice period comes from project facts. The owner approves the notice before it is sent. -->

## What is happening

<!-- guide: What changes, in one sentence, and why, in one sentence. -->

## Who is affected

<!-- guide: How a reader can tell whether they are affected, such as a setting, an API call, or a version that they use. -->

## What to do

<!-- guide: The steps to move to the replacement, with a link to the migration guide. -->

## What happens next

| Milestone | Date |
| --- | --- |
| Announcement | <fill: YYYY-MM-DD> |
| Deprecation | <fill: YYYY-MM-DD> |
| Removal | <fill: YYYY-MM-DD> |

<!-- guide: After the table, say how to get help and where to send questions. -->
<!-- template:end -->
