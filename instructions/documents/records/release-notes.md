<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 1529b92a-82b1-4b81-8b8f-6cbc738c8de3
Created: 2027
-->

<!-- AGENT: Short-record template for user release notes: new, improved, fixed, breaking changes, deprecations, known issues, and security fixes. -->

# Release notes template

| Field | Value |
| --- | --- |
| Class | Short record |
| Use when | A version ships to users |
| Not for | The developer record, which stays in `CHANGELOG.md` |
| Output | `docs/releases/<version>.md`, or the DOCUMENTATION.md release notes location |
| Budget | About 800 words. No appendices. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
# <fill: product> <fill: version>

| Status | Owner | Authors | Updated | Related |
| --- | --- | --- | --- | --- |
| Draft | <fill: person who approves publication> | <fill: authors, including the agent session> | <fill: YYYY-MM-DD> | <fill: links to CHANGELOG.md, KB articles, and notices> |

<!-- guide: Status is Draft or Published. Write for users: describe what they can now do or what changed for them, not the code change. Take the facts from CHANGELOG.md and verify each one against the release build. -->

## Summary

<!-- guide: Two or three sentences. The most important change for users, and any action that they must take. -->

## Version and date

<!-- guide: The version, the release date, and the platforms or channels where it is available. -->

## New

<!-- guide: New capabilities, one bullet each, starting with what the user can do. Delete this section when there is nothing new. -->

## Improved

<!-- guide: Changes to existing features. Delete this section when there are none. -->

## Fixed

<!-- guide: Fixed defects, described by their symptom. Delete this section when there are none. -->

## Breaking changes

<!-- guide: Each change that can break existing use, and exactly what the user must do. Delete this section when there are none. -->

## Deprecations

<!-- guide: Each deprecated item with its removal date and a link to the deprecation notice. Delete this section when there are none. -->

## Known issues

<!-- guide: Problems that remain in this version, with links to KB articles or known-issue notices. Delete this section when there are none. -->

## Security fixes

<!-- guide: Fixed vulnerabilities with their advisory IDs, without exploit details. Delete this section when there are none. -->

## Open questions

<!-- guide: Resolve every question before the status becomes Published. Then replace the table with "None." -->

| Question | Owner | Needed by |
| --- | --- | --- |
| <fill: question> | <fill: person> | <fill: YYYY-MM-DD> |
<!-- template:end -->
