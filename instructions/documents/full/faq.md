<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 47fd5048-f329-428e-9797-f2a8c63a5e45
Created: 2027
-->

<!-- AGENT: Full-document template for a working-backwards FAQ: external and internal questions that go with a press release draft. -->

# FAQ template

| Field | Value |
| --- | --- |
| Class | Full document |
| Use when | A proposed product or feature is argued working backwards, with a press release draft |
| Not for | A published help FAQ, which is a section of a user-facing document |
| Output | `specs/<topic>.faq.md` |
| Budget | Main body at most about 3,500 words. Appendices have no limit. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: product or feature>: FAQ

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who decides whether to build> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to the press release draft, PRODUCT.md, and research> |

<!-- guide: Status is Draft, In review, Approved, or Superseded. Only the owner sets Approved. -->
<!-- guide: Answer each question directly in its first sentence. Write the external answers for customers and the internal answers for the people who decide. Quotes follow the rules in DOCUMENTS.md: a quote labeled [HYPOTHETICAL] stays in internal drafts only. -->

## Summary

<!-- guide: Five sentences at most. What we propose, for whom, why now, the biggest risk, and who decides by when. -->

## Press release

<!-- guide: Link to the press release draft that this FAQ goes with. Do not repeat it. -->

## External FAQ

### What is it?

<!-- guide: One paragraph that a customer understands without other context. -->

### Who is it for?

<!-- guide: Name the persona from PRODUCT.md and who it is not for. -->

### How much does it cost?

<!-- guide: The price, or how pricing will be decided. Label a price that is not decided as a Recommendation. -->

### How is it different from the alternatives?

<!-- guide: Factual and fair. Never disparage an alternative. -->

### How do I start?

<!-- guide: The first steps and where to find them. -->

### What happens to my data?

<!-- guide: What data is collected, where it is stored, who can see it, and how to delete it. -->

## Internal FAQ

### Why now?

<!-- guide: What changed in customers, technology, or the market that makes this the right time. -->

### What customer evidence do we have?

<!-- guide: Interviews, requests, usage data, or research notes, each cited. Label anything without evidence as an Assumption. -->

### How big is the opportunity?

<!-- guide: Label it Estimate. Give the inputs and the method. Put the model in Appendix B. -->

### What does it cost to build and run?

<!-- guide: Label it Estimate. Give the inputs and the method for build time, running cost, and support cost. -->

### What does it depend on?

<!-- guide: Teams, systems, vendors, approvals, and other work, each with an owner. -->

### What are the top risks, and which early signals would show failure?

<!-- guide: The top three risks, and a measurable signal for each that would show within weeks that it is happening. -->

### What are we not doing?

<!-- guide: Adjacent work that a reader might expect and that this proposal excludes. -->

### What must be true for this to succeed?

<!-- guide: The conditions that the plan depends on. Each one should be testable before a large investment. -->

## Risks and tradeoffs

<!-- guide: The main risks and how we reduce them. What we give up by doing this instead of other work. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |

## Appendix A: Data

<!-- guide: Data behind the answers, with sources. This appendix adds detail only. It never adds a commitment. -->

## Appendix B: Financial model

<!-- guide: The model behind the opportunity and cost estimates, with inputs, method, and outputs. Write "None, because" when there is no financial case, such as for an internal tool. -->

## Appendix C: Research

<!-- guide: Summaries of the research behind the customer evidence, with links and dates. -->
<!-- template:end -->
