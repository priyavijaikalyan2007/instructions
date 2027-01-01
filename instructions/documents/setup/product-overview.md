<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: da6b2c12-b21a-48df-96b9-514190b805f5
Created: 2027
-->

<!-- AGENT: Setup template for PRODUCT.md: problem, personas, use cases, principles, success measures, pricing, and alternatives. -->

# Product overview template

| Field | Value |
| --- | --- |
| Class | Setup |
| Use when | The project needs one description of the product, its users, and how success is measured |
| Not for | One feature, which uses the PRD template, or launch copy, which uses the messaging template |
| Output | `PRODUCT.md` |
| Budget | About 1,500 words |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: product name> product overview

| Status | Owner | Authors | Updated | Last reviewed | Related |
| --- | --- | --- | --- | --- | --- |
| Draft | <fill: person who approves product direction> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: YYYY-MM-DD> | <fill: links to PROJECT.md, ARCHITECTURE.md, and MESSAGING.md> |

## Summary

<!-- guide: Three to five sentences. What the product is, who it is for, the problem it solves, and how success is measured. Say who approves changes to this document. -->
<!-- guide: After you create this file, link these PROJECT.md rows to the matching sections: Purpose, Intended users, User problem, Expected value, Initial scope, and Success criteria. Keep PROJECT.md a short fact list. Review this document and update Last reviewed when the product changes. -->

## Problem and evidence

<!-- guide: The problem in the users' words, with the evidence for it: interviews, support tickets, usage data, or research notes. Cite each source. Label anything without evidence as an Assumption. -->

## Personas

<!-- guide: One row for each persona that the product is designed for. The current workaround shows what the product replaces. -->

| Persona | Goal | Context | Current workaround |
| --- | --- | --- | --- |
| <fill: persona name and role> | <fill: what they want to achieve> | <fill: where and when they work> | <fill: what they do today> |

## Key use cases

<!-- guide: The three to seven most important things that users do with the product, one sentence each, in order of importance. -->

1. <fill: use case>

## What it is and what it is not

<!-- guide: Two short lists. What it is not prevents scope creep: name the adjacent things that the product deliberately does not do. -->

## Product principles

<!-- guide: Three to five principles. Each one names the tradeoff that it settles, such as "Local first: we accept no sync to keep data on the device." A principle that settles no tradeoff is not useful. -->

## Success measures

<!-- guide: One north star that measures user value. Add guardrails that must not get worse while the north star improves. Give the method so that anyone can repeat the measurement. -->

| Measure | Type | Baseline | Target | Method |
| --- | --- | --- | --- | --- |
| <fill: measure> | <fill: North star or Guardrail> | <fill: current value, or Unknown> | <fill: target and date> | <fill: how it is measured> |

## Surfaces and platforms

<!-- guide: Where users meet the product: web app, native apps and their platforms, command-line tools, API, and integrations. Link to the target guides in PROJECT.md. -->

## Business model and pricing

<!-- guide: How the product earns money or why it does not, the price points, and what each tier includes. Write "None, because" for an internal or free product, with the reason. -->

## Alternatives

<!-- guide: What users choose instead, including doing nothing. Be factual and fair. Never disparage an alternative. -->

| Alternative | What users get | How we differ |
| --- | --- | --- |
| <fill: alternative> | <fill: its main benefit> | <fill: the difference that matters to our personas> |

## Glossary

<!-- guide: Product terms that users and the team must use the same way. Delete this section when no term needs a definition. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
