<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 521958f4-f41f-4cd9-ae41-1055b488eae1
Created: 2026
-->

<!-- AGENT: Target guide for strategy, research, and analysis repositories without source code: layout, records, evidence, and confidentiality. -->

# Strategy and research

## Target scope

Repositories for strategic discussions, conversations, research, and analysis.
The output is mostly Markdown, with PDFs, documents, and spreadsheets as inputs or deliverables.
These repositories have no source code, build, or deployment.
They keep the same conversation, history, decision, and knowledge records as a coding repository.

## Topic references

| Work in scope | Existing guidance |
| --- | --- |
| Session start, records, and history | [WORKFLOW.md](../WORKFLOW.md#agent-knowledge-base-critical) |
| Writing style and audience | [LANGUAGE.md](../LANGUAGE.md) |
| File headers for Markdown | [COPYRIGHT_HEADER.md](../COPYRIGHT_HEADER.md) |
| Knowledge base formats | [KNOWLEDGE_ARCHITECTURE.md](../KNOWLEDGE_ARCHITECTURE.md) |
| Tool role assignments | [AGENT_ROLES.md](../AGENT_ROLES.md) |
| Confidential material and credentials | [SECRET_HANDLING.md](../SECRET_HANDLING.md) |

WORKFLOW.md also contains development rules. They apply only to code. Add a separate component before you add code to this repository.

## Recommended layout

```text
discussions/               Notes and summaries of strategic discussions, one file per session or topic
research/                  Research notes with cited sources
analysis/                  Analyses, options, recommendations, and supporting tables
references/                PDFs, documents, and spreadsheets, each with a Markdown summary beside it
specs/                     One status file per workstream
agentknowledge/            Concepts, decisions, and the append-only history
```

Use stable, lowercase names separated by hyphens. Start file names with an ISO date when order matters, such as `2026-03-02-pricing-review.md`.
Write your own output as Markdown. Use CSV for tables that others will import.
Do not edit a PDF, document, or spreadsheet in place. Add a new version and record the change in its summary.
Write research notes from the [research note template](../documents/records/research-note.md) and analyses from the [strategy analysis template](../documents/full/strategy-analysis.md).

## Records

Keep every record that a coding repository keeps. The triggers differ.

| Record | Content in a strategy repository |
| --- | --- |
| `CONVERSATION.md` | Every request and a summary of each response, as WORKFLOW.md requires. |
| `agentknowledge/history.jsonl` | One line for each significant discussion, research task, or analysis. The file is append-only. |
| `agentknowledge/decisions.yaml` | Each strategic decision: context, options considered, the choice, its status, and its source document. |
| `agentknowledge/concepts.yaml` | Initiatives, markets, products, and terms, each anchored to the document that defines it. |
| `agentknowledge/entities.yaml` | Organizations, markets, and other recurring subjects, when the work needs them. |
| `specs/<workstream>.status.md` | Progress, open questions, and next steps for each workstream. |
| `CHANGELOG.md` | Documents that were published, shared, or superseded. |

Record only decisions that the owner actually made. A recommendation is not a decision.
When a decision changes, set the old entry's status to Superseded and name the new entry.
Use the document path as the anchor in `concepts.yaml`, as a coding repository uses a source file.

## Evidence

Cite each external fact with a link or a document path, and the date you accessed it.
Keep facts, analysis, and assumptions in separate sections, or label each one.
State your confidence and the reason for it when evidence is incomplete or disputed.
Never present an estimate as a measurement. Show the inputs and the method.
Summarize each reference file in Markdown so that agents can search it. Name the pages or sheets that support each claim.

## Confidentiality

Strategy material is often confidential. Check the repository's visibility before every commit and push.
Keep personal data about private individuals out of the repository unless the work requires it and the owner approves.
Do not copy confidential material into prompts, tools, or services that the owner has not approved.
Never commit credentials, shared links that grant access, or exported mailboxes.
