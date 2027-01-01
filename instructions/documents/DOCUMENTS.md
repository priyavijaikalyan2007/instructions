<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 510c6c60-1c6e-49cc-9b26-2c23fe90b21c
Created: 2026
-->

<!-- AGENT: Guide to the document template library: classes, budgets, common parts, filling, selection, and finishing checks. -->

# Document templates

This library gives each kind of document that a project writes one fixed shape.
Requirements, designs, reviews, test plans, user documents, customer messages, and launch material use these templates.
When two documents of the same kind have the same sections, a reader can compare them and find each part quickly.

Read this guide, then read only the template that the task needs. Do not load the whole library.

## Classes

Each template belongs to one class. The class sets the opening section, the closing sections, the length, and the status values.

| Class | Opening | Ends with | Length rule | Status values |
| --- | --- | --- | --- | --- |
| Setup | Summary | Open questions | 1,500 to 2,500 words, set by each template | Draft, Current, plus a Last reviewed date |
| Full document | Summary | Risks and tradeoffs, Open questions, Appendices | Main body at most about 3,500 words | Draft, In review, Approved, Superseded |
| Short record | Summary | Open questions | At most about 800 words, no appendices | Set by each template |
| User-facing | What this is for | Details | No limit | Draft, Published |
| Customer comms | What is happening | What happens next | 150 to 300 words, set by each template | Draft, Approved, Sent |
| GTM | Core message | Disclosures | Set by the channel | Draft, Approved, Published |

Setup documents are written once, when a project starts, and reviewed when the product changes.
The other classes are written again and again during ongoing work.

A full document has a main body and appendices. The main body holds what a reader needs to decide: goals, options, the recommendation, tradeoffs, risks, and open questions.
The appendices hold the evidence and detail. The main body must stand alone and must link to each appendix.
An appendix never adds a requirement or a decision that the main body does not state.

The main body of a full document is about six pages of letter or A4 paper at most. The budget is a ceiling, not a target.
Stop writing when the reader has what they need to decide. Do not add text to reach a length.

Measure a main body approximately. Count the words from the title to the first `## Appendix` heading, without guide comments:

```sh
sed '/^## Appendix/,$d' <file> | perl -0pe 's/<!--.*?-->//gs' | wc -w
```

The count includes the metadata table. Treat each budget as approximate.

## Common parts

Every document has these parts, in this order:

1. The file header from [COPYRIGHT_HEADER.md](../COPYRIGHT_HEADER.md).
2. Metadata: status, owner, authors, updated, and related links.
3. The opening section of its class: Summary, What this is for, What is happening, or Core message.
4. The body of its template.
5. Open questions, each with an owner, in full documents and short records.
6. Appendices, titled `## Appendix A: <title>`, in full documents only.

Internal documents show the metadata as a table. User-facing documents, customer comms, and GTM material are published or sent.
They keep the same fields in an HTML comment under the header, so that the fields do not appear to readers.

The owner is always the person who decides. An agent can be an author but never the owner.
An agent never sets the status Approved. Only the owner does. A superseded document links to its replacement.

Related links point to `PRODUCT.md`, `ARCHITECTURE.md`, `MESSAGING.md`, and other documents instead of repeating their content.

In a full document or a short record, the Summary states the problem, why it matters now, the proposal, the main risk, and who decides and by when.
A setup template says what its own Summary contains.
This follows the lead order in [LANGUAGE.md](../LANGUAGE.md#write-for-technical-leaders).

## Writing rules

Follow [LANGUAGE.md](../LANGUAGE.md). The templates do not repeat its rules.

- Label each statement that is not an established fact where it appears: Assumption, Estimate, Hypothesis, or Recommendation.
- Give the inputs and the method for each Estimate. Never present an estimate as a measurement.
- Cite each external fact with a link or a document path and the date you accessed it.
- State your confidence and the reason for it when evidence is incomplete or disputed.
- A recommendation is not a decision. Record only the decisions that the owner made.
- Quotes and testimonials must be real, attributed, and approved by the person quoted.
  An internal working-backwards draft may hold a quote labeled `[HYPOTHETICAL]`. Remove it before anything is published.

## Generated text in launch material

Some platforms do not allow generated or AI-edited text. Each GTM template records the platform rule in a Generated text row of its Platform limits table, with the source and the date checked.

- When the platform forbids or restricts generated text, still write the full text.
  Put a warning directly above each draft, outside the text to paste:

  ```markdown
  > **[REWRITE BY HAND]** <fill: the platform rule, in one sentence>. Rewrite this draft in your own words before you post it.
  ```

- When the platform allows generated text only if it is not presented as human-written, also end the text with a disclosure line:
  one plain sentence that says an AI tool helped draft it. The owner keeps the line unless they rewrite the whole text by hand.

- In all other cases, write text that is ready to post. The row says "Allowed" or "No rule stated" with the source and date checked.
  For the project's own channels, such as a blog, newsletter, or press release, the row says "Own channel".

The owner decides what to post. Only the owner removes a warning.

## Fill a template

1. Select a template from the table below. Read its preamble: use it only for the stated purpose.
2. Copy the text between `<!-- template:start -->` and `<!-- template:end -->` to the output path. Do not copy the markers.
3. Add the file header from COPYRIGHT_HEADER.md at the top of the new file, with a new file GUID.
4. Replace each `<fill: ...>` value. The description inside the marker says what the value is.
5. Write each section. Delete each `<!-- guide: ... -->` comment when its section is complete.
6. Keep every required section. When a required section does not apply, write "None, because" and the reason.
7. Delete an optional section when its guide comment says it does not apply.
8. Write each relative link from the location of the new file.
9. Set the status. Use Draft or In review until the owner approves.
10. Run the finishing checks.

Output paths in the table are defaults. A path in the project facts or in a target guide takes priority.
For example, a native app can keep its playbooks under `playbooks/<app-name>/`.

## Select a template

| Template | Class | Use when | Output |
| --- | --- | --- | --- |
| [Product overview](setup/product-overview.md) | Setup | The project needs one description of the product, its users, and how success is measured | `PRODUCT.md` |
| [Architecture overview](setup/architecture-overview.md) | Setup | The project needs one current description of its components, data, and deployment | `ARCHITECTURE.md` |
| [Messaging and positioning](setup/messaging.md) | Setup | The product needs one source of audience, promise, proof, and story for all launch material | `MESSAGING.md` |
| [PRD](full/prd.md) | Full document | A feature needs agreed requirements before design starts | `specs/<topic>.prd.md` |
| [Technical design](full/technical-design.md) | Full document | A change needs an agreed technical approach before implementation | `specs/<topic>.design.md` |
| [Strategy analysis](full/strategy-analysis.md) | Full document | The owner needs a recommendation between options | `analysis/<date>-<topic>.md` |
| [User journey](full/user-journey.md) | Full document | A flow across screens or steps needs agreement before design or testing | `specs/<journey>.journey.md` |
| [Manual test plan](full/manual-test-plan.md) | Full document | A release or feature needs planned manual testing | `playbooks/<topic>.test-plan.md` |
| [Postmortem](full/postmortem.md) | Full document | An incident affected users or data, or the owner reviews a near miss | `postmortems/<date>-<slug>.md` |
| [FAQ](full/faq.md) | Full document | A proposal is argued working backwards with a press release draft | `specs/<topic>.faq.md` |
| [Implementation plan](records/implementation-plan.md) | Short record | Approved requirements or a design need ordered tasks before code | `specs/<topic>.plan.md` |
| [Review](records/review.md) | Short record | Code, a document, or a system needs a recorded review or audit | `reviews/<date>-<topic>.md` |
| [Bug report](records/bug-report.md) | Short record | Someone finds or reports a defect in this project | `bugreports/<id>-<slug>.md` |
| [Upstream bug](records/upstream-bug.md) | Short record | A defect in a dependency, platform, or vendor is reported to them | `bugreports/upstream/<project>-<slug>.md` |
| [Research note](records/research-note.md) | Short record | A question needs cited sources and findings | `research/<date>-<topic>.md` |
| [Runbook](records/runbook.md) | Short record | An operational task must be repeatable by someone on call | `runbooks/<service>-<task>.md` |
| [Test playbook](records/test-playbook.md) | Short record | A manual test must be run the same way each time | `playbooks/<topic>.playbook.md` |
| [How-to](user/how-to.md) | User-facing | A user needs to complete one task, or to get started | `docs/how-to/<task>.md` |
| [User guide](user/user-guide.md) | User-facing | Users need to understand a feature and its settings | `docs/guides/<feature>.md` |
| [Reference](user/reference.md) | User-facing | Users need exact details of an API, a command-line tool, or configuration | `docs/reference/<area>.md` |
| [KB article](user/kb-article.md) | User-facing | Users search for an error code or a known symptom | `docs/kb/<ERROR_CODE>.md` |
| [Release notes](user/release-notes.md) | User-facing | A version ships to users | `docs/releases/<version>.md` |
| [Incident update](comms/incident-update.md) | Customer comms | An incident affects customers now | `comms/<date>-<slug>.md` |
| [Known issue](comms/known-issue.md) | Customer comms | A confirmed defect affects users and no incident is active | `comms/<date>-<slug>.md` |
| [Deprecation notice](comms/deprecation-notice.md) | Customer comms | A feature, API, or version will change incompatibly or be removed | `comms/<date>-<slug>.md` |
| [Support reply](comms/support-reply.md) | Customer comms | Replying to one customer's report | `comms/<date>-<slug>.md` |
| [Launch kit](gtm/launch-kit.md) | GTM | A launch uses more than one channel | `marketing/<product>/README.md` |
| [Press release](gtm/press-release.md) | GTM | Announcing a launch to the press, or drafting working backwards with the FAQ | `marketing/<product>/press-release.md` |
| [Blog post](gtm/blog-post.md) | GTM | Publishing an article on the project's own blog | `marketing/<product>/blog-<slug>.md` |
| [Web and email copy](gtm/web-email-copy.md) | GTM | A launch needs landing page, app store listing, or launch email copy | `marketing/<product>/web-email-copy.md` |
| [Newsletter](gtm/newsletter.md) | GTM | Sending a periodic update to subscribers | `marketing/<product>/newsletter-<date>.md` |
| [Video script](gtm/video-script.md) | GTM | A launch needs a video | `marketing/<product>/video-script.md` |
| [Show HN](gtm/show-hn.md) | GTM | People can try the product now and the maker will answer questions | `marketing/<product>/show-hn.md` |
| [Reddit](gtm/reddit.md) | GTM | A launch fits the rules of specific subreddits | `marketing/<product>/reddit.md` |
| [X](gtm/x.md) | GTM | Announcing on X | `marketing/<product>/x.md` |
| [LinkedIn](gtm/linkedin.md) | GTM | Announcing on LinkedIn | `marketing/<product>/linkedin.md` |
| [Instagram and Meta](gtm/instagram-meta.md) | GTM | A launch has visual assets for Instagram or Facebook | `marketing/<product>/instagram-meta.md` |
| [YouTube](gtm/youtube.md) | GTM | Uploading a launch video to YouTube | `marketing/<product>/youtube.md` |
| [Product Hunt](gtm/product-hunt.md) | GTM | Launching on Product Hunt | `marketing/<product>/product-hunt.md` |

## Finishing checks

Run these checks before you report a document as finished. Each command must print nothing.

```sh
grep -n '<!-- guide:' <file>
grep -n '<fill:' <file>
```

For GTM material, also run this check before publication:

```sh
grep -n '\[HYPOTHETICAL\]' <file>
```

A match inside a code span that quotes a marker on purpose, such as a document about these templates, is not a failure.
A `[REWRITE BY HAND]` warning is not a failure. It stays until the owner rewrites the draft.
Then check the length with the command in [Classes](#classes) and open each relative link to confirm that it resolves.

## Records defined elsewhere

This library does not cover the records that [WORKFLOW.md](../WORKFLOW.md) defines.
Architectural decisions go in `agentknowledge/decisions.yaml`. Session history goes in `agentknowledge/history.jsonl`.
Requests and responses go in `CONVERSATION.md`. Workstream progress goes in `specs/<workstream>.status.md`.
