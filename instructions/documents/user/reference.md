<!--
SPDX-FileCopyrightText: 2027 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2027 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: f66835c2-7bcc-4779-b14f-93d0cfdd3314
Created: 2027
-->

<!-- AGENT: User-facing template for reference pages: API, command-line, or configuration entries with parameters, errors, and examples. -->

# Reference template

| Field | Value |
| --- | --- |
| Class | User-facing |
| Use when | Users need exact details of an API, a command-line tool, or configuration |
| Not for | A task, which uses the how-to template |
| Output | `docs/reference/<area>.md`, or the DOCUMENTATION.md location for its category |
| Budget | No limit |

Read [DOCUMENTS.md](../DOCUMENTS.md) before you fill this template.

<!-- template:start -->
<!--
Status: Draft
Owner: <fill: person who approves publication>
Authors: <fill: authors, including the agent session>
Updated: <fill: YYYY-MM-DD>
Version: <fill: product or API version that the entries describe>
Related: <fill: how-to pages, user guides, and KB articles>
-->

# <fill: area> reference

<!-- guide: Run every example against the stated version. The verified-fact rules in instructions/DOCUMENTATION.md apply. When you could not run them, say so in the Version line and keep the status Draft until someone does. -->

## What this is for

<!-- guide: What this reference covers, which version, and who it is for. -->

## How to use it

### Minimal example

<!-- guide: The smallest complete example that works, such as one request with authentication or one command. -->

### How to read an entry

<!-- guide: Explain the entry format once: what the synopsis, parameters, output, and errors mean. -->

## Watch out for

<!-- guide: Authentication, rate limits, the breaking-change policy, and deprecated items with their removal dates. Write "None, because" for an item that does not apply. -->

## FAQ

<!-- guide: Questions that users actually ask, each with a direct answer in its first sentence. Delete this section when there are none yet. -->

## Details

<!-- guide: Copy the entry block once for each endpoint, command, or option, in a stable order. When the reference is generated, such as from OpenAPI, wrap the generated output with this page and do not rewrite it by hand. -->

### <fill: endpoint, command, or option>

<fill: one-sentence description>

**Synopsis:** <fill: method and path, command syntax, or key and type>

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| <fill: name> | <fill: type> | <fill: Yes or No> | <fill: default, or None> | <fill: description> |

**Output:** <fill: response, output, or effect>

| Error | Meaning | Fix |
| --- | --- | --- |
| <fill: code> | <fill: meaning> | <fill: fix, or a KB article link> |

**Example:**

<fill: example request and response, or command and output>
<!-- template:end -->
