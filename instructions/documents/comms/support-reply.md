<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: e9a63239-84e9-4a64-b12b-b9b0d1392011
Created: 2027
-->

<!-- AGENT: Customer comms template for a support reply: problem restated, findings, workaround, next steps, and a hidden bug link. -->

# Support reply template

| Field | Value |
| --- | --- |
| Class | Customer comms |
| Use when | Replying to one customer's report |
| Not for | A message to many customers, which uses the known issue or incident update template |
| Output | `comms/<date>-<slug>.md` |
| Budget | About 250 words |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves the reply>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Channel: <fill: email, support portal, or in-app>
Related: <fill: support ticket and KB article>
-->

# Re: <fill: the customer's subject>

<!-- guide: Plain and honest. Apologize once when we caused the problem. State no cause before it is confirmed. Give no date that the owner has not approved. The owner approves the reply before it is sent. Send only the text under the headings: the headings structure the draft. -->

## What is happening

<!-- guide: Restate their problem so that they know we understood it. Then say what we found and on which version. -->

## Who is affected

<!-- guide: Whether the problem is specific to them or known more widely. Never include another customer's details. -->

## What to do

<!-- guide: The workaround, as numbered steps. When there is none, say so. -->

## What happens next

<!-- guide: What we will do next, when they will hear from us if the owner approved a time, and how to reach us. -->

<!-- Internal, not sent: bug report <fill: link>. -->
<!-- template:end -->
