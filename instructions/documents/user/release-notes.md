<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: 1529b92a-82b1-4b81-8b8f-6cbc738c8de3
Created: 2027
-->

<!-- AGENT: User-facing template for release notes: the main change, what users can now do, what to watch out for, and the fixes. -->

# Release notes template

| Field | Value |
| --- | --- |
| Class | User-facing |
| Use when | A version ships to users |
| Not for | The developer record, which stays in `CHANGELOG.md` |
| Output | `docs/releases/<version>.md`, or the DOCUMENTATION.md release notes location |
| Budget | No limit. One sentence for each change. |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves publication>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Version: <fill: version that these notes describe, and the build they were checked against>
Related: <fill: CHANGELOG.md, KB articles, known-issue and deprecation notices>
-->

# <fill: product> <fill: version>

<!-- guide: Write for users: describe what they can now do or what changed for them, not the code change. Take the facts from CHANGELOG.md and check each one against the release build. When you could not check them, say so in the Version line and keep the status Draft until someone does. -->
<!-- guide: This page adapts the user-facing order: new and improved features are how to use it, breaking changes and known issues are what to watch out for, and fixes are details. Resolve every open question with the owner before the status becomes Published. -->

## What this is for

<!-- guide: Two or three sentences: the most important change for users, and any action that they must take. Then the release date and the platforms or channels where this version is available. -->

## How to use it

<!-- guide: Write "None, because" and the reason when this version has nothing new or improved, such as a release with only fixes. Point the reader to Details. -->

### New

<!-- guide: New capabilities, one bullet each, starting with what the user can do and where to find it. Link to the how-to or user guide page. Delete this subsection when there is nothing new. -->

### Improved

<!-- guide: Changes to existing features, described by what the user notices. Delete this subsection when there are none. -->

## Watch out for

<!-- guide: Write "None, because" and the reason when this version has no breaking changes, deprecations, or known issues. -->

### Breaking changes

<!-- guide: Each change that can break existing use, and exactly what the user must do, before or after they update. Delete this subsection when there are none. -->

### Deprecations

<!-- guide: Each deprecated item with its removal date and a link to the deprecation notice. Delete this subsection when there are none. -->

### Known issues

<!-- guide: Problems that remain in this version, with links to KB articles or known-issue notices. Delete this subsection when there are none. -->

## FAQ

<!-- guide: Optional. Questions that users are likely to ask about this version, each with a direct answer in its first sentence. Delete this section when there are none. -->

## Details

### Fixed

<!-- guide: Fixed defects, described by the symptom that users saw. Delete this subsection when there are none. -->

### Security fixes

<!-- guide: Fixed vulnerabilities with their advisory IDs, without exploit details. Delete this subsection when there are none. -->

### Related

<!-- guide: Links to earlier release notes and to the user guide, how-to, and KB pages that this version changed. -->
<!-- template:end -->
