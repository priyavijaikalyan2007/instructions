<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 187e1ae4-b401-419b-94bd-7e1ef6b9cea6
Created: 2026
-->

<!-- AGENT: Approved design for the document template library: classes, layout, anatomy, sections, and length budgets. -->

# Document templates design

## Problem

Agents write a different shape of design, strategy, journey, test plan, requirement, and user document in each session.
Readers cannot compare two documents of the same type, and agents spend effort on structure instead of content.
This design adds one template for each kind of document that a project initialized from this repository produces after setup.

## Approved decisions

| Question | Decision |
| --- | --- |
| Audience | Projects initialized from this repository. The templates travel with the copied `instructions/` folder. |
| Layout | Option A: one short guide, `instructions/documents/DOCUMENTS.md`, plus one file for each template. |
| Discovery | One row in the WORKFLOW.md "Select shared concerns" table. No profile selection. All templates are always available. |
| Records already defined | Out of scope: ADRs and `decisions.yaml`, `history.jsonl`, `CONVERSATION.md`, status files, and discussion summaries. |
| Initializer templates | Unchanged. `instructions/templates/repository/` stays machine-filled. The new setup templates are filled by agents. |
| Main body and appendices | Full documents keep decisions in a main body of at most about six letter or A4 pages. Detail goes to appendices. |
| Length budget | About 600 words per page. Full-document main body at most about 3,500 words. Six pages is a ceiling, not a target. |
| Appendices | The main body stands alone and links to each appendix. An appendix never adds a requirement or a decision. |
| Required sections | A required section stays in every document. When it does not apply, it says "None" and gives the reason. |
| Approval | An agent never sets the status Approved. Only the owner does. The owner is always a person. |
| Metadata | Internal documents use a visible metadata table. Published classes keep the same fields in an HTML comment. |
| Press release and FAQ | Two separate templates. |
| Channel templates | One template for each channel, because channel norms conflict. |
| Quotes and testimonials | Real, attributed, and approved by the person quoted. A working-backwards draft may hold a quote labeled `[HYPOTHETICAL]`. It must be removed before publication. |
| Bug filing | Outbound only: a template for filing a bug against an upstream project or vendor. |
| Generated text in GTM | Set for each channel by the platform rule. Where generated text is allowed, the agent writes text ready to post. Where it is not, the agent writes the full text with a warning to rewrite it by hand. The owner decides what to post. |

## Added while writing

These choices were made while writing this specification. The owner has not yet confirmed them.

| Choice | Proposal |
| --- | --- |
| Specification location | `instructions/maintenance/`, beside the other plans and reviews in this repository. |
| Placeholder grammar | `<fill: description>`, so that a check finds unfilled values without matching HTML or path notation. |
| Status values | User-facing: Draft, Published. Customer comms: Draft, Approved, Sent. GTM: Draft, Approved, Published. |
| Hypothesis label | Added to the inline labels for unconfirmed causes in bug reports and analyses. |
| Output paths | Defaults. A path recorded in project facts or a target guide takes priority, such as `playbooks/<app-name>/` in APPS.md. |
| Finishing checks | The grep and link checks in the Finishing checks section. |
| Repository test | The unit test in the Repository checks section. |
| Creative assets link | CREATIVE_ASSETS.md links to the launch kit and video script templates. |
| Rewrite warning | The marker `[REWRITE BY HAND]` in a blockquote above each draft, only where the cited rule forbids or restricts generated text. "No rule stated" and "Own channel" drafts are ready to post. |
| Disclosure line (2 January 2027) | Where a platform allows generated text only if it is not presented as human-written, such as Reddit, the draft also ends with one sentence saying an AI tool helped draft it. The owner keeps it unless they rewrite the whole text by hand. |
| Release notes class (2 January 2027) | User-facing, not a short record. The notes are published to users, so they use the user-facing order and the metadata comment. |
| Delivery | Two phases. Phase 1 writes DOCUMENTS.md, the repository test, and one template for each class for owner review. Phase 2 writes the other 33 templates. |

## Layout

```text
instructions/documents/
  DOCUMENTS.md                 Guide: classes, budgets, common parts, how to fill, selection table, finishing checks
  setup/                       product-overview.md, architecture-overview.md, messaging.md
  full/                        prd.md, technical-design.md, strategy-analysis.md, user-journey.md,
                               manual-test-plan.md, postmortem.md, faq.md
  records/                     implementation-plan.md, review.md, bug-report.md, upstream-bug.md,
                               research-note.md, runbook.md, test-playbook.md
  user/                        how-to.md, user-guide.md, reference.md, kb-article.md, release-notes.md
  comms/                       incident-update.md, known-issue.md, deprecation-notice.md, support-reply.md
  gtm/                         launch-kit.md, press-release.md, blog-post.md, web-email-copy.md, newsletter.md,
                               video-script.md, show-hn.md, reddit.md, x.md, linkedin.md, instagram-meta.md,
                               youtube.md, product-hunt.md
```

The library has 39 templates in six classes.

## Discovery and links

Add this row to the WORKFLOW.md "Select shared concerns" table:
`Writing a requirement, design, plan, review, test plan, user document, customer message, or launch material: [DOCUMENTS.md](documents/DOCUMENTS.md)`.

These guides name a document location without a format. Each one links to the matching template and does not restate it:

| Guide | Link to |
| --- | --- |
| TESTING.md (`playbooks/`, `bugreports/`) | manual-test-plan, test-playbook, bug-report, upstream-bug |
| STRATEGY.md (`research/`, `analysis/`) | research-note, strategy-analysis |
| DOCUMENTATION.md (four categories) | how-to, user-guide, reference, kb-article, release-notes |
| SAAS.md (`specs/*.prd.md`) | prd |
| CREATIVE_ASSETS.md (briefs) | launch-kit and video-script, for media made for a launch |
| LITERATE_ERRORS.md (problem `type` URL) | kb-article |
| instructions/README.md | DOCUMENTS.md |

## Template file anatomy

Each template file has the standard repository header and AGENT line, so existing checks apply.
Below the header, a short preamble states when to use the template, when not to, the output path, and the length budget.
Agents copy only the text between `<!-- template:start -->` and `<!-- template:end -->`.
The markers follow the existing `instructions:managed:start` pattern and work around nested code fences and diagrams.

Inside the copied text:

- Values to fill use `<fill: description>`, for example `<fill: feature name>`. No other notation marks a placeholder.
- Guidance uses `<!-- guide: ... -->` comments. The agent deletes each one after it fills the section.
- An optional section has a guide comment that says when to delete it.
- The new document receives its own header under COPYRIGHT_HEADER.md.

## Common parts

Every document has these parts, in this order:

1. The header from COPYRIGHT_HEADER.md.
2. Metadata: status, owner, authors, updated, and related links.
   Internal documents show a table. User-facing, customer comms, and GTM documents keep the fields in an HTML comment.
   Related links point to `PRODUCT.md`, `ARCHITECTURE.md`, `MESSAGING.md`, and related artifacts instead of repeating them.
3. An opening section that depends on the class: Summary, What this is for, or Core message.
4. The class body.
5. Open questions, each with an owner, for full documents and short records.
6. Appendices, for full documents only, titled `## Appendix A: <title>`.

The Summary states the problem, why it matters now, the proposal, the main risk, and who decides and when.
This follows the lead order in LANGUAGE.md.

Writing rules that apply to every class:

- Follow LANGUAGE.md. The templates link to it and do not restate it.
- Label each statement that is not an established fact inline: Assumption, Estimate (with inputs and method), Hypothesis, or Recommendation.
- Cite each external fact with a link or document path and the date accessed, as STRATEGY.md requires.
- State confidence and its reason where evidence is incomplete.

## Classes and budgets

| Class | Opening | Body ends with | Length rule | Status values |
| --- | --- | --- | --- | --- |
| Setup | Summary | Open questions | Per template, 1,500 to 2,500 words | Draft, Current, plus a Last reviewed date |
| Full document | Summary | Risks and tradeoffs, Open questions, Appendices | Main body at most about 3,500 words | Draft, In review, Approved, Superseded |
| Short record | Summary | Open questions | At most about 800 words, no appendices | Per template |
| User-facing | What this is for | Details | No limit | Draft, Published |
| Customer comms | What is happening | What happens next | Per template, 150 to 300 words | Draft, Approved, Sent |
| GTM | Core message | Disclosures | Set by the channel | Draft, Approved, Published |

Measure a main body approximately: count the words from the title to the first `## Appendix` heading, without guide comments.
`sed '/^## Appendix/,$d' <file> | perl -0pe 's/<!--.*?-->//gs' | wc -w` gives the count. It includes the metadata table, so treat the budget as approximate.
Output paths in this design are defaults. A path in project facts or a target guide takes priority.
A superseded document links to its replacement.

## Setup class

`PROJECT.md` stays the short fact list that agents read first.
Its purpose, users, problem, value, scope, success, and architecture rows link to the setup documents.
Agents add those links when they create the setup documents.
Each setup document asks for a review when the product changes.

| Template | Output | Sections | Budget |
| --- | --- | --- | --- |
| Product overview | `PRODUCT.md` | Summary; Problem and evidence; Personas (persona, goal, context, current workaround); Key use cases; What it is and what it is not; Product principles; Success measures (north star and guardrails); Surfaces and platforms; Business model and pricing; Alternatives and how we differ; Glossary; Open questions | About 1,500 words |
| Architecture overview | `ARCHITECTURE.md` | Summary; Context diagram; Components (diagram and table: responsibility, technology, owner, source path); Two to four key flows as sequence diagrams; Data (stores, ownership, classification, retention); Cross-cutting concerns (authentication, tenancy, security boundaries, logging, errors, configuration and secrets); Deployment and environments; Quality targets; Key decisions as links to ADRs; Known limits and technical debt. Label unbuilt parts Planned. | About 2,500 words plus diagrams |
| Messaging and positioning | `MESSAGING.md` | Positioning statement; Audiences and where to reach them; Pain and promise; Three value pillars (claim, proof, message); Proof points registry (claim, evidence, source, date verified); Origin story (canonical and short); Voice and tone; Boilerplate (one line, about 25 words, about 100 words, About paragraph); Names and terms (capitalization, pronunciation, trademarks); How to discuss alternatives; Canonical links | About 1,500 words |

## Full documents

Every full document runs Summary, its body, Risks and tradeoffs, Open questions, then Appendices.

| Template | Output | Main body after Summary | Appendices |
| --- | --- | --- | --- |
| PRD | `specs/<topic>.prd.md` | Problem (who, pain, evidence); Goals and non-goals; Users and key journeys (links); Requirements R1 to Rn, one sentence each with priority Must, Should, or Could; Success metrics (metric, baseline, target, method); Scope and phases; Dependencies | Acceptance criteria for each requirement; Evidence; Alternatives considered; Glossary |
| Technical design | `specs/<topic>.design.md` | Context (links to the PRD and `ARCHITECTURE.md`); Goals and non-goals; Proposed design (diagram, components, data flow, interfaces); Options considered (summary table); Key decisions, each recorded as an ADR; Security, privacy, and performance; Testing strategy; Rollout, migration, and rollback | Full interfaces and schemas; Sequence diagram for each flow; Full option analysis; Performance estimates with inputs and method; Threat model |
| Strategy or analysis | `analysis/<date>-<topic>.md` | The question and why now; Context (cited facts); Options; Evaluation criteria and comparison; Recommendation and what would change it; Assumptions and confidence; Decision needed (who, by when) | Data; Models; Source summaries; Detailed option analysis |
| User journey | `specs/<journey>.journey.md` | Persona and goal (link to `PRODUCT.md`); Trigger and starting state; Steps table (step, user action, system response, pain or risk); Alternate and failure paths with recovery; Success state; Surfaces touched | Edge cases; Wireframes or screenshots; Research evidence |
| Manual test plan | `playbooks/<topic>.test-plan.md` | Scope (in, out, builds, links); Risk areas and priority; Approach (exploratory, scripted playbooks, accessibility, devices); Environments and test data, never real customer data; Entry and exit criteria; Owners and schedule | Test cases mapped to requirement IDs with links to playbooks; Device and browser matrix |
| Postmortem | `postmortems/<date>-<slug>.md` | Impact (who, how many, how long, data); Timeline in UTC; Detection and response; Causes (trigger and contributing factors); What went well, what went badly, where we were lucky; Action items (action, prevent, detect, or mitigate, owner, due date, link); Customer-facing summary | Logs; Graphs; Redacted chat excerpts |
| FAQ | `specs/<topic>.faq.md` | Link to the press release; External FAQ (what it is, who it is for, price, comparison, how to start, data handling); Internal FAQ (why now, customer evidence, opportunity size as an estimate, cost to build and run, dependencies, top risks and early failure signals, what we are not doing, what must be true) | Data; Financial model; Research |

Requirement IDs connect the PRD, test plan, and playbooks. No separate traceability document is needed.
Postmortems are blameless. They describe what the system and process allowed, not who made a mistake.

## Short records

Every short record runs Summary, its body, then Open questions. It has no appendices.

| Template | Output | Sections after Summary | Status values |
| --- | --- | --- | --- |
| Implementation plan | `specs/<topic>.plan.md` | Links; Approved decisions; Files to change; Interfaces; Pattern and layering check from WORKFLOW.md; Tasks, one line each with its change, test, and check; Verification commands; Rollback | Draft, Approved, In progress, Done |
| Review or audit | `reviews/<date>-<topic>.md` | Verdict (approve, changes needed, blocked); Scope (what, at which commit, and what was not reviewed); Method; Findings (ID, severity blocker, major, minor, or nit, location, finding, recommendation, status); Verification results | Open, Resolved |
| Bug report | `bugreports/<id>-<slug>.md` | Environment; Steps to reproduce; Expected and actual; Evidence, redacted and linked; Impact (who, how often, workaround); Cause labeled Hypothesis or Confirmed; Fix (failing test, commit); Related | Open, Confirmed, Fixed, Verified, Closed |
| Upstream bug filing | `bugreports/upstream/<project>-<slug>.md` | Where to file and the search for existing issues; the upstream issue template followed over ours; Minimal reproduction; Versions and environment; Expected and actual; What was ruled out; Workaround; Redaction of secrets, customer data, and internal URLs; Filed link and link to the internal bug report | Draft, Approved, Filed, Resolved upstream |
| Research note | `research/<date>-<topic>.md` | Question; Sources (source, type, date accessed, reliability); Findings with citations; Interpretation, labeled; Gaps and confidence; Implications | Draft, Final |
| Runbook | `runbooks/<service>-<task>.md` | When to use it; Access needed, with secrets kept in the secret store; Safety (blast radius, approval) before the steps; Steps (command, expected result, action on a different result); Verify; Rollback; Escalation | Current, Superseded |
| Test playbook | `playbooks/<topic>.playbook.md` | Links to the test plan and requirement IDs; Preconditions (build, device, accounts, sample data, reset); Steps (number, action, expected result, requirement ID); Cleanup; Results log (date, tester, build, device, result for each step, bug links) | Current, Superseded |

The owner approves an upstream bug filing before an agent files it.
Two parts do not count toward the 800-word budget: the plan task list and the playbook results log.
Each plan task is one line. A plan with more than about 15 tasks splits into phases with one plan each. Code belongs in commits, not plans.

## User-facing documents

User-facing documents have no length limit. Each one runs: What this is for, How to use it, Watch out for, FAQ, Details.
Every example runs against the stated version. Screenshots use sample data. DOCUMENTATION.md verified-fact rules apply.

| Template | Output | What this is for | How to use it | Watch out for | Details |
| --- | --- | --- | --- | --- | --- |
| How-to | `docs/how-to/<task>.md` | Outcome, audience, time needed | Prerequisites, then numbered steps with one action each and expected results | Warnings before the step they affect; irreversible actions; limits and costs | Variations; how it works; troubleshooting (symptom, cause, fix); related |
| User guide | `docs/guides/<feature>.md` | What the feature does, who uses it, when not to | Key terms, then common tasks or links to how-tos | Permissions; data effects; limits | Settings; behaviors; keyboard and accessibility; troubleshooting |
| Reference | `docs/reference/<area>.md` | Scope and version | Minimal working example; how to read an entry | Authentication; rate limits; breaking-change policy; deprecated items | One entry per endpoint, command, or option: synopsis, parameters (name, type, required, default, description), output, errors (code, meaning, fix), example |
| KB article | `docs/kb/<ERROR_CODE>.md` or `docs/kb/<id>-<slug>.md` | Symptoms: exact message and code, where it appears | Resolution steps | Workaround and its caveats | Cause; Applies to; Status (fixed in a version or under investigation); More information; related articles |
| Release notes | `docs/releases/<version>.md` | The main change, any action users must take, date and platforms | New; Improved | Breaking changes and what to do; Deprecations; Known issues | Fixed; Security fixes; related. `CHANGELOG.md` stays the developer record. |

The how-to template has a getting-started variant that reaches a first success without options.
A generated reference, such as one from OpenAPI, is wrapped by the template and not rewritten by hand.
A KB article for an error code is the target of the problem-details `type` URL in LITERATE_ERRORS.md.

## Customer comms

Output: `comms/<date>-<slug>.md`. Each message states what is happening, who is affected, what to do, and what happens next.
The tone is plain and honest. Apologize once when we caused the problem. Do not guess a cause before it is confirmed.
Do not promise a date that the owner has not approved. The owner approves every message before it is sent.
Each template records its channel: status page, email, or in-app.

| Template | Fields | Length |
| --- | --- | --- |
| Incident update | Stage variants Investigating, Identified, Monitoring, Resolved. Each: title (service, symptom), time in UTC, affected users, impact, what to do now, next update time. Resolved adds duration, confirmed cause, and a link to the postmortem summary. | About 150 words per update |
| Known-issue notice | Symptom in the user's words; affected versions and platforms; workaround; fix status and where to follow it | About 300 words |
| Deprecation or breaking change | What changes and why in one sentence; how to tell if you are affected; announcement, deprecation, and removal dates; what to do; contact | About 300 words |
| Support reply | Their problem restated; what we found and on which version; workaround; next steps without unapproved dates; contact; a hidden internal footer with the bug link | About 250 words |

The minimum deprecation notice period comes from project facts, not the template.

## GTM

Output: `marketing/<product>/`, following the layout of the Monoleaf launch kit.
A kit may group short channel posts into one `posts.md`. The templates stay separate.

Every GTM template has these parts:

- Core message from `MESSAGING.md`: audience, pain, promise, and proof.
- Claims check: each claim with its source in the proof points registry or a verified fact.
- One call to action.
- Assets: file, size, alt text, and display order.
- Platform limits: value, source URL, and date checked. Agents check a limit again when its date is more than about 90 days old.
  A Generated text row records whether the platform allows generated or AI-edited text.
  When the rule forbids or restricts it, each draft carries a `[REWRITE BY HAND]` warning. Own channels say "Own channel".
- Disclosures: synthetic voice or media, sample data, and affiliation.

The owner approves each item before it is posted.

| Template | Sections |
| --- | --- |
| Launch kit index (`README.md`) | Start here; Core story (pain, origin, what it is, audience, proof, price, links) that every channel uses; Media by use; Provenance (builds, sample data, fonts, models) per CREATIVE_ASSETS.md; Channel schedule (channel, file, date, owner, status); Numbered launch steps with source links; After launch (response window, signals to watch) |
| Press release | Headline; Subhead; Dateline and lead; Problem; Solution; Leader quote; How to start; Customer quote; Availability and price; Call to action; About; Media contact. About 500 words. |
| Blog post | Title and slug; Meta description; Open Graph image and alt text; Hook; Problem; What we built and how it works; What was hard or what we learned; Call to action; Byline. About 800 to 1,500 words. |
| Web and email copy | Landing page (hero, subhead, call to action, three benefits with proof, FAQ, closing call to action); App store listing (name, subtitle, description, keywords, screenshot captions); Launch email (subject, preheader, body, call to action, plain-text version, legal footer from project facts) |
| Newsletter | Subject; Preheader; Opening line; Lead story; Two to four short items (headline, two sentences, link); What is next; Plain-text version; Legal footer |
| Video script | Lengths, aspect ratios, and edits; Scene table (timecode, duration, visual, narration, on-screen text, audio); Scenes in the short edit; Caption files; Disclosures |
| Show HN | Eligibility against the Show HN rules; Title `Show HN: <Name> – <what it does>`; URL to the product or repository without a sign-up wall; Maker's first comment (why, how it works, what is hard, an open question, how to try it, license and price). Hacker News does not allow generated text, so the title and comment are drafts with a rewrite warning. No marketing language; No request for votes; Be present to answer |
| Reddit | Table for each subreddit (rules and date checked, self-promotion policy, flair, title variant); Body that gives value first and discloses the maker; Disclosure line for AI help; First comment |
| X | Single post; Optional thread of numbered posts that each stand alone; Media and alt text; Link placement; Tag accounts only with permission |
| LinkedIn | Hook in the first two lines before "see more"; Story; Call to action and link; Media; At most three hashtags |
| Instagram and Meta | Asset brief link; Formats (feed 4:5, reel or story 9:16); First caption line; Caption; Call to action (link in bio or link sticker); Hashtags; Alt text; Burned-in captions |
| YouTube | Title; Description (two-line hook with link, chapters with timestamps, links, disclosures); Altered or synthetic content setting; Tags; Thumbnail; Caption files; Pinned comment; End screen; Schedule and visibility |
| Product Hunt | Field table that mirrors the submission form; Description; First comment; Gallery (order, file, description); Thumbnail; Video link; Launch-day checklist; No request for votes |

Platform limits are researched when each template is written and recorded with source and date.

## Finishing checks

DOCUMENTS.md ends with checks that an agent runs before it reports a document as finished:

- `grep -n '<!-- guide:' <file>` returns nothing.
- `grep -n '<fill:' <file>` returns nothing.
- For GTM files, `grep -n '\[HYPOTHETICAL\]' <file>` returns nothing before publication.
- For full documents and short records, the approximate word count is within budget.
- Every relative link resolves.

## Repository checks

Add a unit test in `scripts/tests/` that checks each file under `instructions/documents/`:

- The standard header and AGENT line are present.
- Each template has exactly one start marker and one end marker, in order.
- Each template appears in the DOCUMENTS.md selection table, and each table row names an existing template.

## Out of scope

- Changes to `instructions/templates/repository/` and the initializer.
- Profile choices that select document templates.
- Inbound issue templates such as `.github/ISSUE_TEMPLATE`.
- Rewriting existing documents in this repository to the new templates.

## Records

Update CHANGELOG.md, CONVERSATION.md, `agentknowledge/history.jsonl`, `agentknowledge/decisions.yaml`, and `instructions/maintenance/instructions.status.md`.
Regenerate the template baseline with `python3 scripts/update_template_baseline.py --apply`.

## Verification

- `python3 -m unittest discover -s scripts/tests`
- `./configure.sh --check`
- `python3 scripts/update_template_baseline.py` reports a current baseline.
- `git diff --check`
- Every new relative link resolves.
