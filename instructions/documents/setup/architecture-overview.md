<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: ce9c9095-3871-4085-9eb3-6b1378fbd88a
Created: 2027
-->

<!-- AGENT: Setup template for ARCHITECTURE.md: context, components, key flows, data, cross-cutting concerns, deployment, and decisions. -->

# Architecture overview template

| Field | Value |
| --- | --- |
| Class | Setup |
| Use when | The project needs one current description of its components, data, and deployment |
| Not for | A proposal for one change, which uses the technical design template |
| Output | `ARCHITECTURE.md` |
| Budget | About 2,500 words plus diagrams |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: product name> architecture

| Status | Owner | Authors | Updated | Last reviewed | Related |
| --- | --- | --- | --- | --- | --- |
| Draft | <fill: person who approves architecture changes> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: YYYY-MM-DD> | <fill: links to PROJECT.md, PRODUCT.md, and agentknowledge/decisions.yaml> |

<!-- guide: Describe what exists. Label each part that is not built yet "Planned". Do not describe a planned part as if it exists. -->

## Summary

<!-- guide: Three to five sentences. What the system does, its main parts, where it runs, and its most important constraint. Say who approves changes to this document. -->
<!-- guide: After you create this file, link the Architecture row of PROJECT.md to it. Keep PROJECT.md a short fact list. Review this document and update Last reviewed when the architecture changes. -->

## Context

<!-- guide: One diagram of the system, its users, and the external systems it depends on. Then one sentence for each external dependency. -->

## Components

<!-- guide: One diagram of the components and how they connect, then this table. The source path lets a reader find the code. -->

| Component | Responsibility | Technology | Owner | Source path |
| --- | --- | --- | --- | --- |
| <fill: component> | <fill: what it does> | <fill: language, framework, or service> | <fill: person or team> | <fill: path> |

## Key flows

<!-- guide: Two to four sequence diagrams for the flows that matter most, such as sign-in, the main user action, and a background job. One short paragraph under each. -->

## Data

<!-- guide: Each data store, who owns it, how its data is classified, and how long data is kept. -->

| Store | Owner | Classification | Retention |
| --- | --- | --- | --- |
| <fill: database, bucket, cache, or file> | <fill: owning component> | <fill: public, internal, confidential, or personal> | <fill: period and deletion method> |

## Cross-cutting concerns

<!-- guide: One short paragraph each for authentication, tenancy, security boundaries, logging, errors, and configuration and secrets. Link to the shared guides that apply instead of restating them. Write "None, because" for a concern that does not apply. -->

## Deployment and environments

<!-- guide: Where each component runs in each environment, how a change reaches production, and how to roll back. -->

## Quality targets

<!-- guide: Targets that the architecture must meet, such as availability, latency, and cost. Give the method so that anyone can repeat the measurement. -->

| Quality | Target | How measured |
| --- | --- | --- |
| <fill: quality> | <fill: target> | <fill: method> |

## Key decisions

<!-- guide: List the ADR IDs from agentknowledge/decisions.yaml that shaped this architecture, with one line each. Do not restate the ADR. -->

## Known limits and technical debt

<!-- guide: Limits that users or developers will reach, and debt that the team has accepted, with the reason and any plan to address it. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
