<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 2d122476-7a5d-4d87-9982-78816302a72e
Created: 2026
-->

<!-- AGENT: Customer-comms template for incident updates in four stages: investigating, identified, monitoring, and resolved. -->

# Incident update template

| Field | Value |
| --- | --- |
| Class | Customer comms |
| Use when | An incident affects customers now |
| Not for | A known defect with no active incident, or a planned change |
| Output | `comms/<date>-<slug>.md`, one file for each incident with all its updates |
| Budget | About 150 words for each update |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves each update>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD HH:MM UTC>
Channel: <fill: status page, email, in-app, or a list>
Related: <fill: incident ticket, postmortem, and KB articles>
-->

# <fill: service or feature>: <fill: symptom that customers see>

<!-- guide: Write one update block for each stage, copied from the blocks below. Put the newest update first. The owner approves each update before it is sent. Write plainly and honestly. If we caused the problem, apologize once. Do not guess at a cause before it is confirmed. Do not promise a time that the owner has not approved. Delete the blocks for stages that have not happened yet. -->

## Resolved: <fill: YYYY-MM-DD HH:MM> UTC

**What happened:** <fill: the symptom, in customer terms, and that it is fixed>

**Who was affected:** <fill: customers, regions, or plans>

**Duration:** <fill: start and end time in UTC>

**Cause:** <fill: confirmed cause in plain words, or "We are still confirming the cause">

**What to do now:** <fill: any action customers must take, or "No action is needed">

**Postmortem summary:** <fill: link, or the date when it will be published>

## Monitoring: <fill: YYYY-MM-DD HH:MM> UTC

**What is happening:** <fill: the fix that is in place and what we are watching>

**Who is affected:** <fill: customers, regions, or plans>

**What to do now:** <fill: action, or "No action is needed">

**Next update:** <fill: time in UTC>

## Identified: <fill: YYYY-MM-DD HH:MM> UTC

**What is happening:** <fill: the problem that we found and what we are doing>

**Who is affected:** <fill: customers, regions, or plans>

**What to do now:** <fill: workaround, or "No action is needed">

**Next update:** <fill: time in UTC>

## Investigating: <fill: YYYY-MM-DD HH:MM> UTC

**What is happening:** <fill: the symptom that customers see>

**Who is affected:** <fill: customers, regions, or plans, or "We are confirming who is affected">

**What to do now:** <fill: workaround, or "No action is needed">

**Next update:** <fill: time in UTC>
<!-- template:end -->
