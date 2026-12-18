<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: c1572135-2317-4626-8beb-4286906e1f1e
Created: 2026
-->

<!-- AGENT: Provenance and verification for the touch and pointer guidance fold. -->

# Touch and pointer guidance fold

Date: 18 December 2026.
Source: `~/Work/TOUCH_EXPERIENCE.md`, 517 lines, SHA-256 prefix `c2ed655a6833e8fa`. The source was read and not modified.
Branch: `docs/touch-guidance`. Plan: [touch-guidance-plan.md](touch-guidance-plan.md).
UI_EXPERIENCE.md and LANGUAGE.md were already folded. This change does not touch their material.

## Content map

| Source lines | Source section | Destination | Treatment |
| --- | --- | --- | --- |
| 1-6 | Concept marker | TOUCH.md header | Keep CONCEPT, PURPOSE, FLOW. Replace RELATES, which names deleted guides. |
| 8-10 | Title and purpose | TOUCH.md intro | Rewritten intro. |
| 12-53 | Summary and current state | Omitted | Project facts: audit counts, issue 176, maxGraph, team owners. |
| 54-77 | Terms | TOUCH.md 1 | Verbatim. |
| 79-88 | Invariant rules | UI_UX.md `### Pointer invariants` | Lines 83-88 verbatim. |
| 90-107 | Interaction modes | TOUCH.md 2 | Verbatim, plus an invariant link and an ACCESS_CONTROL.md link. |
| 109-130 | Touch gesture meanings | TOUCH.md 3 | Verbatim except line 111. |
| 132-158 | Mouse, trackpad, pen | TOUCH.md 4 | Verbatim except line 154. |
| 160-338 | Contexts 6.1-6.6 | TOUCH.md 5.1-5.6 | Verbatim except lines 188, 219, 277, 286. |
| 340-357 | Thresholds | TOUCH.md 6 | Verbatim. Sole owner of the numbers. |
| 359-375 | Required alternatives | TOUCH.md 7 | Verbatim except line 361. |
| 377-439 | Implementation rules, `touch-action`, pointer bindings | TOUCH.md 8 | Verbatim except lines 412 and 428. |
| 441-450 | Feedback | TOUCH.md 9 | Verbatim. |
| 452-478 | Review checklist, test method | TOUCH.md 10 | Lines 456, 458, 462 renumbered. Item 14 added from line 499. |
| 480-482 | Component names | Omitted | Replaced by the catalog-role sentence in the intro. |
| 484-499 | Work that this document creates | Omitted | Project backlog. Line 499 becomes checklist item 14. |
| 501-517 | Decisions | Omitted | Confirmed decisions already appear in the tables. Open choices became D1, D2, D4. |

## Omitted project facts

| Source lines | Reason |
| --- | --- |
| 12-53 | Decision-maker summary and a 15 November 2026 audit of one component library: component counts, issue 176, maxGraph usage, team ownership. These facts belong to that project. |
| 480-482 | Component name availability on one date. The intro now states that catalog names describe intended roles. |
| 484-499 | The project's prioritized work list. The release-note rule on line 499 became generic checklist item 14. |
| 501-517 | Dated product-owner decisions. The confirmed decisions are already expressed in the gesture tables. The open choices were resolved as D1, D2, and D4. |

## Policy changes

| ID | Before | After |
| --- | --- | --- |
| D1 | UI_UX.md: "For the browser library, touch-oriented interfaces should target at least 44 by 44 CSS pixels where layout permits." | Browser targets must meet the TOUCH.md minimums: 44 by 44 CSS pixels on a coarse pointer and 24 by 24 on a fine pointer. |
| D3 | No pointer invariants. | UI_UX.md defines four pointer invariants for all platforms, including native apps. |
| D5 | FRONTEND.md: "Interactive elements must have a hover state to indicate clickability." | The hover state applies on devices that support hover, and hover styles go in `@media (hover: hover)`. |

D2 keeps `pointerBindings` as an optional proposal. It is not a requirement.
D4 keeps a row swipe, an edge swipe, and pull to refresh unassigned, as the source states.

## Overlap

UI_UX.md lines 269-279 remain: no core task needs drag, hover, or a precise pointer, with examples of drag alternatives.
Pointer invariant 4 generalizes them to pinch, long press, and modifier keys. Both remain, because the older text gives concrete alternatives.
TOUCH.md section 6 is the only owner of the numeric thresholds. UI_UX.md links to it.
KEYBOARD.md already defines `T`, `0`, and `Ctrl + Enter`, which TOUCH.md cites. The source's `DiagramCanvas` reference was omitted with section 12.

## Conflict review

Existing guides were searched for wheel, double-click, right-click, long-press, pinch, swipe, and outside-click rules.

| Subject | Finding |
| --- | --- |
| Wheel and zoom | No guide defines wheel behavior. The source's wheel change affects only its component library. |
| Tap outside a dialog | UI_UX_COMPONENTS.md does not address outside taps. TOUCH.md section 5.1 adds the rule. No conflict. |
| Native platforms | APPS.md defers to platform conventions. The invariants agree with Apple platform behavior: long press and secondary click open context menus, and two fingers pan or zoom. TOUCH.md states that native gesture details follow APPS.md and that the invariants still apply. |
| Double-click on a divider | Resolved. MASTER_COMPONENT_LIST.md collapsed a pane on a divider double-click. TOUCH.md section 5.1 restored the default pane size. The owner chose a toggle: a double tap or double click collapses the pane, and the next one restores the size the pane had before. Both guides now state that rule. |

Interaction-mode wording: a person without edit permission never gets `edit`. Such a person can still get `comment`.

## Verification

| Check | Result |
| --- | --- |
| Source coverage, excluding maintenance records | `coverage ok` |
| Links and anchors in TOUCH.md and the eight edited guides | `links ok` |
| Encodings | TOUCH.md, UI_UX.md, UI_UX_COMPONENTS.md, KEYBOARD.md, WORKFLOW.md, and README.md are UTF-8. ACCESS_CONTROL.md and BROWSER_EXTENSIONS.md are ASCII. FRONTEND.md remains CP1252 (`Non-ISO extended-ASCII text`). |
| FRONTEND.md change | 3 insertions, 1 deletion |
| Selector tests | `Ran 213 tests`, `OK` |
| `./configure.sh --check` | `Profile check passed.` |
