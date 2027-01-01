<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 13f7e308-6643-4d3a-9fe1-acb2da2c0eaa
Created: 2027
-->

<!-- AGENT: GTM template for Reddit posts: subreddit rules, value-first post and first comment marked for rewrite, an AI disclosure line, and limits with sources. -->

# Reddit template

| Field | Value |
| --- | --- |
| Class | GTM |
| Use when | A launch fits the rules of specific subreddits |
| Not for | Subreddits whose rules forbid the post |
| Output | `marketing/<product>/reddit.md` |
| Budget | Set by the platform limits |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

Sources for the rules below, looked up on 2027-01-01:
[Reddit rules](https://redditinc.com/policies/reddit-rules),
[Reddit spam policy](https://support.reddithelp.com/hc/en-us/articles/360043504051),
[Reddit Help: AI content](https://support.reddithelp.com/hc/en-us/articles/41180423371156),
[Reddit Help: community AI rules](https://support.reddithelp.com/hc/en-us/articles/54521110412692), and
[Reddit Help: post body length](https://support.reddithelp.com/hc/en-us/articles/360043034412).
A research pass read these pages, but a second check could not reach them, so this summary is not confirmed against the page text:
Reddit generally allows AI content, subject to each community's rules. It does not allow AI content that presents itself as human-generated,
and communities can prohibit it. Read the pages in a browser to confirm before you rely on this.
Because the rule restricts generated text, the post and the first comment carry a warning to rewrite them by hand,
and the post ends with a line that says an AI tool helped draft it.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: the maker who will post and reply>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Related: <fill: MESSAGING.md and the launch kit index>
-->

# Reddit: <fill: product name>

## Core message

<!-- guide: Take each item from MESSAGING.md. Cite proof IDs. -->

| Item | Content |
| --- | --- |
| Audience | <fill: who on Reddit will care> |
| Pain | <fill: the problem, in the audience's words> |
| Promise | <fill: the outcome> |
| Proof | <fill: proof IDs> |

## Subreddits

<!-- guide: Read each subreddit's rules and wiki on the day you fill this. Drop a subreddit whose rules forbid the post, self-promotion, or AI content that you plan to use. Post only in communities where you take part and have a real interest. -->

| Subreddit | Rules link and date checked | Self-promotion rule | Generated-text rule | Flair | Title variant |
| --- | --- | --- | --- | --- | --- |
| <fill: r/name> | <fill: link, YYYY-MM-DD> | <fill: rule, or Not stated> | <fill: rule, or Not stated> | <fill: flair, or None> | <fill: title for this subreddit> |

## Post

> **[REWRITE BY HAND]** Reddit does not allow AI content that presents itself as human-generated, and subreddits can prohibit it. Rewrite this draft in your own words before you post it.

### Title

<!-- guide: Use the title variant for each subreddit from the table. Within the subreddit's title limit. -->

<fill: draft title>

### Body

<!-- guide: Value first: what the reader learns or gets, then the product. Say that you are the maker. Plain, specific, and without marketing language. -->

<fill: draft body>

### Disclosure line

<!-- guide: One plain sentence at the end of the body, so that the post does not present generated text as human-written. Keep it unless the owner rewrote the whole post by hand. The owner decides. -->

<fill: one sentence saying that an AI tool helped draft this post>

## First comment

> **[REWRITE BY HAND]** Reddit does not allow AI content that presents itself as human-generated, and subreddits can prohibit it. Rewrite this draft in your own words before you post it.

<!-- guide: Technical detail, links, and an invitation for feedback. Replies during the discussion are the maker's own words. -->

<fill: draft first comment>

## Claims check

<!-- guide: Each fact in the titles, body, and comment, with its proof ID from MESSAGING.md or a verified fact with a source. Remove a claim that has no source. -->

| Claim | Source |
| --- | --- |
| <fill: claim> | <fill: proof ID or verified fact with link> |

## Call to action

<!-- guide: Usually an invitation to try it and give feedback. Do not ask for upvotes. -->

## Assets

| File | Size | Alt text | Order |
| --- | --- | --- | --- |
| <fill: path> | <fill: pixels> | <fill: alt text> | <fill: number> |

## Platform limits

<!-- guide: Copy these rows from the current pages. Check them again when the date checked is more than about 90 days old. -->

| Limit | Value | Source | Date checked |
| --- | --- | --- | --- |
| Title length | Set by each subreddit; no sitewide value stated | <fill: link to the subreddit rules> | <fill: YYYY-MM-DD> |
| Body length | 40,000 characters, or 80,000 with Reddit Premium | <fill: link to the post body help> | <fill: YYYY-MM-DD> |
| Own business links | Be thoughtful about how often you post them | <fill: link to the spam policy> | <fill: YYYY-MM-DD> |
| Generated text | Restricted: allowed unless it presents itself as human-generated, and subject to each subreddit's rules; see the Subreddits table. Drafts carry the rewrite warning and end with the disclosure line | <fill: link to the AI content help> | <fill: YYYY-MM-DD> |

## Disclosures

<!-- guide: Say in the post that you are the maker. Reddit's AI label does not appear on text-only posts, so the AI disclosure is the disclosure line in the body. Also list affiliations and sample data in images. -->
<!-- template:end -->
