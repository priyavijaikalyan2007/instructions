<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 5076ba94-0e32-4a38-a40e-f4b9e2c77c51
Created: 2026
-->

<!-- AGENT: User-visible changes to the shared instruction repository. -->

# Changelog

## 2 January 2027: X limits, Reddit rule, and DOCUMENTATION.md encoding

- The X template now records its limits, read in a browser: 280 characters, or up to 4,000 with a paid plan; up to 4 media items; automation only through the API.
  X states no rule on generated text in posts, so X drafts are ready to post.
- The Reddit rule is confirmed against Reddit's help page, which also asks posters to disclose AI content. Source links now carry the page titles.
- DOCUMENTATION.md is valid UTF-8: a Windows-1252 dash on line 21 is replaced with a comma.

## 2 January 2027: Reddit disclosure and release notes class

- The Reddit template keeps the rewrite warning and now ends the post with a disclosure line that says an AI tool helped draft it.
  DOCUMENTS.md states the rule for any platform that allows generated text only if it is not presented as human-written. Today only Reddit has that condition.
- Release notes are now a user-facing template, at instructions/documents/user/release-notes.md.
  They follow the user-facing order and keep their metadata in a comment. DOCUMENTATION.md links to the new path.

## 1 January 2027: document templates, phase 2

- Added the other 33 templates, for 39 in total: product and architecture overviews; technical design, strategy analysis, user journey, manual test plan, postmortem, and FAQ; implementation plan, review, upstream bug, research note, runbook, release notes, and test playbook; how-to, user guide, and reference; known issue, deprecation notice, and support reply; and launch kit, press release, blog post, web and email copy, newsletter, video script, Reddit, X, LinkedIn, Instagram and Meta, YouTube, and Product Hunt.
- Recorded each platform's limits and generated-text rule from its own pages, read on 1 January 2027. Product Hunt forbids LLM-written comments and Reddit restricts AI text, so their drafts carry the rewrite warning. X limits are left to fill because help.x.com refused automated access. The Reddit rule is marked for confirmation because a second check could not reach its pages.
- Added tests that each template's class matches its folder, its metadata form matches its class, its class headings appear in order, and short records have no appendices.
- Linked TESTING.md, STRATEGY.md, DOCUMENTATION.md, SAAS.md, and CREATIVE_ASSETS.md to their templates.

## 31 December 2026: document templates, phase 1

- Added instructions/documents/DOCUMENTS.md: six document classes, length budgets, common parts, fill steps, and finishing checks.
- Added one template for each class: messaging and positioning, PRD, bug report, KB article, incident update, and Show HN.
- Each GTM template records whether its platform allows generated text. Where the platform forbids or restricts it, the agent writes the full draft with a `[REWRITE BY HAND]` warning, and the owner decides what to post.
- The Show HN template drafts the title and first comment with that warning, because Hacker News does not allow generated or AI-edited text.
- Added a repository test for template headers, copy markers, preambles, placeholders, links, and the selection table.
- Linked the templates from WORKFLOW.md, the instruction README, TESTING.md, and LITERATE_ERRORS.md.

## 29 December 2026: creative asset and strategy product choices

- Added a Creative Assets product choice for briefs, prompts, Python and Shell tools, Homebrew tools, and reviewed media.
- Added a Strategy and Research product choice for discussions, research, and analysis without source code.
- Added target guides for both choices, with a Brewfile rule and the same record model as coding repositories.
- Routed a strategy-only profile to the writing, record, and knowledge guides instead of the coding guides.

## 18 December 2026: touch and pointer gesture registry

- Added a browser touch, mouse, trackpad, and pen gesture registry beside the keyboard registry.
- Added four pointer invariants to the shared UI guide for all platforms.
- Required browser targets of 44 pixels on coarse pointers and 24 pixels on fine pointers.
- Limited hover styles to devices that support hover.
- Made a double tap or double click on a pane divider collapse the pane or restore its earlier size.

## 23 October 2026: contextual platform and language selection

- Replaced free-text language and platform prompts with relevant selection lists in UI and plain interviews.
- Collected native app, CLI, and SDK platforms before presenting their supported source languages.
- Replaced extension language presets and arbitrary input with individual language choices.
- Preserved unlisted existing facts through an explicit Keep existing selection option.
- Rebuilt language checkboxes after platform edits and installed the shared catalog in local targets.

## 23 October 2026: UI interview navigation

- Added F5 Back and F6 Next for UI questions, including the pre-apply review.
- Preserved session drafts and rebuilt conditional questions after earlier edits.
- Required later answers and final approval to be confirmed again after relevant changes.
- Locked navigation before filesystem writes and retained sequential plain and JSON operation.

## 22 October 2026: root public documents

- Moved README.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, and SECURITY.md to the root.
- Changed initialization and completion checklists to use root public documents.
- Added previewed legacy moves, relative-link repair, preserved permissions, and conflict checks.
- Clarified public introductions, detailed project facts, and instruction-selection configuration.

## 22 October 2026: shorter setup command

- Added root configure.sh for setup and profile edits, including local target installations.
- Updated current commands and retained the previous launcher for compatibility.
- Explained role selection for each coding tool and separated readable form summaries from optional F3 diffs.
- Changed the result screen to show the apply status and project completion steps.

## 22 October 2026: project bootstrap and curses interview

- Moved project profiles, facts, refinements, conversation, and changelog files to the repository root.
- Added safe legacy migration, active reference repair, conflict checks, and preserved private file permissions.
- Added local --target-folder setup, read-only trials, and self-contained setup tools.
- Added multiple roles per tool and neutral agent entry points with preserved custom files.
- Captured optional business facts and corrected invalid answers in place.
- Generated profile-specific operation placeholders and a file-specific SETUP.md checklist.
- Standardized new backend environment names as test, dev, and prod.
- Kept single-license terms in root LICENSE and retained separate texts only when needed.
- Added ncurses forms, editable fields, selection menus, scrolling help, preview, cancellation, and plain mode.
- Verified 173 tests plus real-terminal and complete local bootstrap trials.

## 22 October 2026: extension interviews and folder bootstrap

- Replaced generic browser prompts with browser/OS, installation-channel, source, build, and release choices.
- Added explained JavaScript/TypeScript presets with CSS defaults and optional SCSS for browser and Apps Script UI.
- Changed extension defaults to src/extensions/<ecosystem>/<extension-name>/ and retained existing configured paths.
- Created approved source folders during first-time interactive setup after preview and final approval.
- Added optional source_folders metadata for explicit JSON/manual selection and safe directory restoration.
- Added terminal colors with automatic plain-text fallback and --color controls across the interview.
- Updated current Safari testing and packaging options from official Apple guidance.
- Added 21 regression tests. All 127 tests pass.

## 21 October 2026: Apps Script runtime guidance

- Added Apps Script runtime rules and examples layered on shared JavaScript conventions.
- Selected the runtime guide automatically for Apps Script Workspace runtimes and explicit Apps Script language labels.
- Kept HTTP add-ons on their actual backend language guidance and preserved unselected installed guides.
- Added five routing regression tests. All 106 selector tests pass.

## 21 October 2026: new-project initialization

- Added explained project initialization with policy templates, identity fields, and explicit license choices.
- Preserved source policies and copied MIT notices while applying selected project licenses from pinned SPDX texts.
- Added inherited-file backups, custom-file protection, source-repository protection, and offline dry runs.
- Fixed copied-script repository identification and the generated profile's relative configuration link.
- Added 22 regression and initialization tests, bringing the suite to 77 passing tests.

## 21 October 2026: extension profiles

- Added Google Workspace and browser extension guides with optional SaaS integration and linked platform sources.
- Added explained interview choices 7 and 8, profile templates, target routing, and scenario reading trees.
- Fixed default acceptance to preserve intentionally unlinked SDKs. All 55 selector tests pass.
- Deferred Microsoft Office extensions.

## 20 October 2026

- Changed the interview to six explained product categories with automatic target selection and clear project-fact prompts.
- Fixed accepted defaults so unchanged Markdown formatting is preserved.
- Added category combinations and SaaS-to-standalone transition checks, bringing the selector suite to 44 tests.

- Added a profile interview/editor with preview, JSON updates, read-only checks, SDK validation, and project-content preservation.
- Added 35 isolated CLI integration tests, including the five reading scenarios.

- Added README reading trees for standalone native apps, native SaaS clients, web SaaS, static websites, and CLI tools.

- Changed instruction layout to instructions/, with project-owned context and maintenance records in separate subdirectories.
- Removed three fully merged local and remote branches after confirming PRs #1 and #2 were merged.

- Added manual project profiles and templates separating scope choices, project facts, and local instruction refinements.
- Connected optional native SaaS clients and generated Swift SDKs, with framework-specific implementation scopes.
- Clarified literate dialogs for failed commands and inline or persistent form errors.
- Validated ten fresh-context routing and error-presentation cases without changing existing code examples.

- Restored language and target callouts in shared guides, with links to current canonical instruction sections.
- Added a fresh-context audit of native Apple instruction selection, coverage, and remaining scope conflicts.

## 18 October 2026

- Added shared repository, persistence, UI/UX, and selectable component-profile guides from existing lessons and the supplied UI experience source.
- Removed the retired catch-all and old UI/UX guides, folded their lessons into canonical subjects, and updated incoming references.
- Trimmed instructions/PERFORMANCE.md and redirect-only sections while preserving code examples and shared engineering policies.

- Removed a private-project EF snapshot update mandate from the shared backend guidance after PR review.

- Changed AGENTS.md to select target guides separately from language guides and support several targets within one repository.
- Grouped existing instructions under backend, frontend, SaaS, native apps, CLI tools, static websites, static assets, and SDK references.
- Preserved existing engineering rules, code examples, topic anchors, and shared policies. Closed a missing frontend Markdown fence.

## 17 October 2026

- Added 13 root-level language guides and task-based language selection in AGENTS.md.
- Changed common topic guides to link to language-specific conventions and examples while retaining shared policies and existing anchors.
- Moved all 184 GoF examples into the matching language guides and preserved existing code examples and testing thresholds.

## 16 October 2026

- Completed the reviewed in-place instruction updates through a direct merge into main authorized by the owner.

- Changed AGENTS.md to describe project models without private repository references and permit CDN delivery of static assets outside air-gapped deployments.

- Changed project choices, stacks, and layouts for SaaS, native Apple apps, component libraries, websites, and local tools.
- Changed shared style to four spaces, no tabs, one type per file, 120-character lines, and Allman braces within language syntax limits.
- Added detailed Python, Swift, Go, Java, and Rust examples for names, comments, markers, tests, and all 23 GoF patterns.
- Changed logging guidance to preserve useful diagnostic context through field policies and stable scoped HMAC identifiers.

## 15 October 2026

- Changed existing language conventions to cover Swift, Go, Rust, and Java without reorganizing instruction files.
- Changed existing guides to include reusable lessons from apps, identity, and theme, and corrected unsafe secret-logging examples.

## 14 October 2026

- Added a cross-repository instruction review, source inventory, and proposed migration plan for owner review.


## 21 October 2026

- Changed: Organized target and language guides into named folders and retained every shared Development requirement.
- Changed: Profile selection now generates current scope links and installs nested shared guides without deleting inactive files.
- Added: Language, tenant, clipboard, temporary-storage, memory, swap, and dump security guidance with primary-source references.
- Fixed: AI security examples now use explicit trust boundaries, strict output validation, and scoped data policies.

## 21 October 2026: Workspace setup correction

- Fixed: Replace generic Workspace questions with host, model, runtime, account, and distribution choices.
- Added: Build, asset, host-test, and release guidance for the selected Workspace model.
- Fixed: Allow explicit planned source paths and recognize JavaScript/TypeScript language input.

## 21 October 2026: recommended component layouts

- Added: Named src/<type>/<component-name>/ defaults in each profile guide, with root test/ for cross-component tests.
- Added: Service-owned database source, toolchain exceptions, static-source boundaries, and additive setup conventions.
- Changed: New-profile interviews suggest conventional paths while preserving configured paths and planned-source confirmation.
