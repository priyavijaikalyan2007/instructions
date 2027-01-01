<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: c94c4179-46b9-42ce-9ece-0310c42e46bd
Created: 2027
-->

<!-- AGENT: Short-record template for a bug filed upstream: duplicate search, minimal reproduction, redaction, and owner approval before filing. -->

# Upstream bug template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | A defect is in a dependency, platform, or vendor, and we report it to them |
| Not for | A defect in this project, which uses the bug report template |
| Output | `bugreports/upstream/<project>-<slug>.md` |
| Budget | About 800 words. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: upstream project>: <fill: short symptom>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves the filing> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: link to the internal bug report> |

<!-- guide: Status moves through Draft, Approved (by the owner), Filed, and Resolved upstream. The owner approves the filing before an agent files it. Filing publishes the text: it cannot be taken back. -->

## Summary

<!-- guide: Three sentences at most. The defect, its effect on us, and whether a workaround exists. -->

## Where to file

<!-- guide: The tracker link. The search terms used to look for an existing issue, with links to close matches. When an issue matches, add our reproduction to it instead of filing a new one. -->

## Upstream template

<!-- guide: When the upstream project has an issue template or contribution rules, follow their sections over ours and map our sections into them. Link the template. Write "None, because" when upstream has no template. -->

## Minimal reproduction

<!-- guide: The smallest steps or code that show the defect outside our product. Remove our business logic. Someone upstream must be able to run it. -->

## Versions and environment

<!-- guide: The upstream version, and the operating system, runtime, and other versions that matter. Include the newest version tested. -->

## Expected and actual

<!-- guide: What the documentation or reasonable use says should happen, with a link. Then what happens, with exact error messages. -->

## What was ruled out

<!-- guide: Causes that we checked and excluded, such as our configuration, an older version, or a known issue. This saves the maintainers time. -->

## Workaround

<!-- guide: The workaround that we use, if any, and its cost. Write "None, because" when there is none. -->

## Redaction check

<!-- guide: Complete before the owner approves. Every item must be checked. -->

- [ ] No secrets, tokens, or keys.
- [ ] No customer data or personal data.
- [ ] No internal URLs, host names, or repository names.
- [ ] No text that our license or agreements do not allow us to share.

## Filing

<!-- guide: After filing: the issue link, the date filed, and who filed it. Add the upstream link to the internal bug report. -->

## Open questions

<!-- guide: When there are no open questions, replace the table with "None, because" and the reason. -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
