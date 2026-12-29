<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 3d2e6e74-6d3d-41ee-a491-dd41677a30e5
Created: 2026
-->

<!-- AGENT: Approved design and implementation plan for the Creative Assets and Strategy and Research product choices. -->

# Creative asset and strategy product choices plan

> **For agents:** Execute this plan task by task. Do not tick boxes in this file: it is part of the template baseline.

**Goal:** Add two product choices to the setup interview. Creative Assets covers asset generation with Python, Shell, Markdown briefs, configuration, and Homebrew tools. Strategy and Research covers discussion, research, and analysis repositories without source code.

**Architecture:** Each choice adds one target and one target guide. The interview, guide routing, and setup placeholders follow the existing per-target tables.
A strategy-only profile routes to a short records-and-writing guide set instead of the coding guides.

## Approved decisions

| Question | Decision |
| --- | --- |
| Creative asset guidance | New guide: `instructions/creative-assets/CREATIVE_ASSETS.md`, target `creative-assets`. |
| Homebrew tools | Declare them in a root Brewfile. Scripts run `brew bundle check`. Agents install nothing without approval. |
| Strategy guidance | New guide: `instructions/strategy/STRATEGY.md`, target `strategy`. |
| Strategy routing | WORKFLOW.md, LANGUAGE.md, COPYRIGHT_HEADER.md, KNOWLEDGE_ARCHITECTURE.md, STRATEGY.md, and the existing role and secret-handling links. |
| Strategy records | The same conversation, history, decision, knowledge, status, and changelog model as coding repositories. |
| Combinations | Both choices combine freely. The short guide set applies when strategy is enabled with no part other than documentation. |
| Existing repositories | Make no change outside this repository. Owners can reconfigure with the new choices. |

## Interview contract

| Choice | Part | Default path | Platforms | Languages | Setup placeholders |
| --- | --- | --- | --- | --- | --- |
| 9 Creative Assets | creative-assets | `src/assets/library` | macOS, Linux | Python, Shell, JavaScript, TypeScript. Default: Python, Shell. | build, test, clean, run, package, plus a Brewfile checklist item |
| 10 Strategy and Research | strategy | `discussions, research, analysis, references` | none | none | none |

Strategy delivery defaults to `none`. The existing choices 1 to 8 keep their numbers.

## Tasks

- [ ] Write the two target guides in UTF-8 with the standard header and AGENT line.
- [ ] Add the products, parts, defaults, platforms, and languages to `scripts/profile_interview.py` and `scripts/profile_choices.py`.
- [ ] Map the targets in `scripts/configure_instructions.py`. Select the short common set for strategy without code.
- [ ] Add creative asset placeholders and the Brewfile checklist item in `scripts/project_scaffolding.py`. Strategy creates no operation scripts.
- [ ] Add tests for menus, routing, guide selection, and placeholders. Run the full suite.
- [ ] Update PROJECT_PROFILE_TEMPLATE.md, PROJECT_SCAFFOLDING.md, REPO.md, WORKFLOW.md, and instructions/README.md.
- [ ] Record the change in CHANGELOG.md, CONVERSATION.md, history.jsonl, decisions.yaml, and the status file. Regenerate the template baseline.

## Verification

- `python3 -m unittest discover -s scripts/tests`
- `./configure.sh --check`
- `python3 scripts/update_template_baseline.py` reports a current baseline.
- `git diff --check`
- Every new relative link resolves.
