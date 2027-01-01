<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 538682a2-6835-4786-9be8-33e46221bdee
Created: 2027
-->

<!-- AGENT: GTM template for landing page, app store listing, and launch email copy, with store field limits and sources. -->

# Web and email copy template

| Field | Value |
| --- | --- |
| Class | GTM |
| Use when | A launch needs landing page, app store listing, or launch email copy |
| Not for | A periodic newsletter, which uses the newsletter template |
| Output | `marketing/<product>/web-email-copy.md` |
| Budget | Set by the limits of each surface |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

The store limits below were read on 2027-01-01 from
[App Store Connect app information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information),
[App Store Connect platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information),
[Google Play store listing best practices](https://support.google.com/googleplay/android-developer/answer/13393723),
[Google Play metadata policy](https://support.google.com/googleplay/android-developer/answer/9898842), and
[Google Play AI-generated asset declaration](https://support.google.com/googleplay/android-developer/answer/17262077).
Check them again when the date is more than about 90 days old.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves the copy>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Related: <fill: MESSAGING.md and the launch kit index>
-->

# <fill: product name> web and email copy

## Core message

<!-- guide: Take each item from MESSAGING.md. Cite proof IDs. -->

| Item | Content |
| --- | --- |
| Audience | <fill: who the copy is for> |
| Pain | <fill: the problem, in the audience's words> |
| Promise | <fill: the outcome> |
| Proof | <fill: proof IDs> |

## Landing page

<!-- guide: Write for a reader who scans. Each benefit cites a proof ID. -->

| Part | Copy |
| --- | --- |
| Hero | <fill: headline of about ten words> |
| Subhead | <fill: one sentence: who it is for and what they get> |
| Primary call to action | <fill: button text> |
| Benefit 1 | <fill: benefit and proof ID> |
| Benefit 2 | <fill: benefit and proof ID> |
| Benefit 3 | <fill: benefit and proof ID> |
| FAQ | <fill: three to five questions with short answers> |
| Closing call to action | <fill: button text and one line> |

## App store listing

<!-- guide: Delete this section when the product is not in an app store. Keep each value within its limit. Count Apple keywords in bytes: non-ASCII characters use more than one byte. Neither store has a screenshot caption field: captions are text inside the screenshot images. -->

| Store | Field | Value | Limit |
| --- | --- | --- | --- |
| Apple | Name | <fill: name> | 2 to 30 characters |
| Apple | Subtitle | <fill: subtitle> | 30 characters |
| Apple | Promotional text | <fill: promotional text> | 170 characters |
| Apple | Description | <fill: description> | 4,000 characters |
| Apple | Keywords | <fill: comma-separated keywords> | 100 bytes |
| Google | Title | <fill: title> | 30 characters |
| Google | Short description | <fill: short description> | 80 characters |
| Google | Full description | <fill: full description> | 4,000 characters |
| Both | Screenshot text | <fill: text shown in each screenshot, in order> | Not stated |

## Launch email

<!-- guide: One message to people who asked to hear about the launch. -->

| Part | Copy |
| --- | --- |
| Subject | <fill: subject> |
| Preheader | <fill: preview text that adds to the subject> |
| Body | <fill: three short paragraphs: the news, the benefit, how to start> |
| Call to action | <fill: button or link text> |
| Plain-text version | <fill: the same message as plain text, with links written out> |
| Legal footer | <fill: postal address and unsubscribe link, from project facts> |

## Claims check

<!-- guide: Each fact in the page, listing, and email, with its proof ID from MESSAGING.md or a verified fact with a source. Remove a claim that has no source. -->

| Claim | Source |
| --- | --- |
| <fill: claim> | <fill: proof ID or verified fact with link> |

## Call to action

<!-- guide: The one thing that every surface asks the reader to do. -->

## Assets

<!-- guide: Landing page images, store screenshots in display order, and email images. -->

| File | Size | Alt text | Order |
| --- | --- | --- | --- |
| <fill: path> | <fill: pixels> | <fill: alt text> | <fill: number> |

## Platform limits

<!-- guide: Copy these rows from the current store pages. Check them again when the date checked is more than about 90 days old. -->

| Limit | Value | Source | Date checked |
| --- | --- | --- | --- |
| Generated text | Own channel for the landing page and email | <fill: the project's site and email> | <fill: YYYY-MM-DD> |
| Generated text, Apple listing | No rule stated | <fill: link to App Store Connect help> | <fill: YYYY-MM-DD> |
| Generated text, Google listing | No rule stated for text. AI-generated images and videos need a self-declaration and are labeled. | <fill: link to the Google Play declaration page> | <fill: YYYY-MM-DD> |
| Store field limits | As in the App store listing table | <fill: links to the store pages> | <fill: YYYY-MM-DD> |

## Disclosures

<!-- guide: AI-generated images or videos in the listing, which Google Play requires you to declare. Sample data in screenshots. Affiliations. Write "None, because" when there are none. -->
<!-- template:end -->
