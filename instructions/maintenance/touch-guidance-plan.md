<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: c24f4171-8467-42d4-860e-6416c05163d6
Created: 2026
-->

<!-- AGENT: Implementation plan to fold ~/Work/TOUCH_EXPERIENCE.md into the shared UI guides. -->

# Touch and pointer guidance fold plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Track progress in your task list. Do not tick boxes in this file: it is part of the template baseline.

**Goal:** Add the reusable rules of `~/Work/TOUCH_EXPERIENCE.md` to this instruction library: a browser pointer registry beside `KEYBOARD.md`, and platform-neutral pointer invariants in `UI_UX.md`.

**Architecture:** `instructions/UI_UX.md` owns the four pointer invariants for all platforms and states that browser target minimums are mandatory.
A new `instructions/frontend/TOUCH.md` owns the browser gesture tables, the numeric thresholds, the Pointer Events rules, feedback, and the review checklist.
Each routing file that links to `KEYBOARD.md` also links to `TOUCH.md`. The source's project-specific facts stay out of the library.

**Tech Stack:** Markdown guides (UTF-8, except CP1252 `instructions/frontend/FRONTEND.md`), Python 3.10+ standard library, the existing `unittest` suite.

## Global Constraints

- Scope: only TOUCH_EXPERIENCE.md. Make no change for UI_EXPERIENCE.md or LANGUAGE.md. Both are already folded.
- Source: `/Users/vijaikalyan/Work/TOUCH_EXPERIENCE.md`, 517 lines, SHA-256 prefix `c2ed655a6833e8fa`. Read it. Never modify it.
- Tool directory: `T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad`. Shell variables do not persist between calls, so each command block sets `T`. In a different session, use that session's scratchpad path instead. Never commit the tools.
- Work from the repository root `/Users/vijaikalyan/Work/pvk2007/instructions`.
- Writing style follows `instructions/LANGUAGE.md`. The source already uses that style. Copy approved text verbatim.
- New guides carry the repository SPDX header, a new lowercase `uuidgen` File GUID, and an `<!-- AGENT: ... -->` line.
- Preserve each edited guide's encoding and header. Edit `instructions/frontend/FRONTEND.md` (CP1252) only with the helper in Task 4.
- Record each changed policy explicitly (ADDITIONAL.md). Three policies change. See [Decisions](#decisions).
- Line numbers refer to files before any edit in this plan. Earlier insertions shift later lines, so match each edit by its quoted text.
- Keep historical audit files unchanged.
- Commit each task on branch `docs/touch-guidance`, with the trailers shown. Do not push or open a pull request until the owner asks.

## Decisions

The owner confirmed D1-D3 on 18 December 2026. D4 keeps the source behavior and changes no policy.

| ID | Decision | Policy change |
| --- | --- | --- |
| D1 | Browser targets are mandatory: 44 by 44 CSS pixels on a coarse pointer, 24 by 24 on a fine pointer. The numbers live only in TOUCH.md section 6. | Yes. Replaces "should target at least 44 by 44 CSS pixels where layout permits" in UI_UX.md. |
| D2 | Keep the `pointerBindings` section, still marked as a proposal and optional. | No. It is not a requirement. |
| D3 | The four pointer invariants live in UI_UX.md and apply to all platforms, including native apps. | Yes. They extend the shared baseline to native UIs. |
| D4 | A row swipe, an edge swipe, and pull to refresh stay unassigned, as source lines 123-130 state. | No. |
| D5 | Hover styles go in `@media (hover: hover)`. Follows source implementation rule 10. | Yes. Qualifies FRONTEND.md's hover requirement. |

The existing `UI_UX.md` lines 269-279 stay: no core task needs drag, hover, or a precise pointer, plus examples of drag alternatives.
Pointer invariant 4 generalizes them to pinch, long press, and modifier keys. Both remain, and the review record notes the overlap.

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

## Files

- Create: `instructions/frontend/TOUCH.md`, `instructions/maintenance/touch-guidance-review.md`
- Modify: `instructions/UI_UX.md`, `instructions/UI_UX_COMPONENTS.md`
- Modify: `instructions/frontend/KEYBOARD.md`, `instructions/frontend/FRONTEND.md` (CP1252), `instructions/WORKFLOW.md`, `instructions/README.md`, `instructions/browser-extensions/BROWSER_EXTENSIONS.md`, `instructions/ACCESS_CONTROL.md`
- Modify: `instructions/maintenance/instructions.status.md`, `CHANGELOG.md`, `CONVERSATION.md`, `agentknowledge/history.jsonl`, `agentknowledge/decisions.yaml`
- Regenerate: `instructions/templates/repository/inherited-files.json` (with `scripts/update_template_baseline.py --apply`)
- No change: `agentknowledge/concepts.yaml`. Its concepts anchor to scripts. KEYBOARD.md has no concept entry either.
- No GoF pattern applies. This change is documentation only. The tools are throwaway scripts.

---

### Task 1: Branch and verification tools

**Files:**
- Create: `$T/check_links.py`, `$T/coverage.py`

- [ ] **Step 1: Create the branch**

```bash
cd /Users/vijaikalyan/Work/pvk2007/instructions
git switch -c docs/touch-guidance
```

The plan file is untracked and moves with the branch.

- [ ] **Step 2: Write `$T/check_links.py`**

```python
# Usage: python3 -I check_links.py <repo-root> <relative-file>...
import re
import sys
import pathlib


def slug(heading):
    text = re.sub(r'[^\w\- ]', '', heading.strip().lower())
    return text.replace(' ', '-')


def read(path):
    data = path.read_bytes()
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return data.decode('cp1252')


def anchors(path):
    text = re.sub(r'```.*?```', '', read(path), flags=re.S)
    return {slug(m.group(1)) for m in re.finditer(r'^#+\s+(.*)$', text, flags=re.M)}


def main():
    root = pathlib.Path(sys.argv[1])
    broken = 0
    for name in sys.argv[2:]:
        source = root / name
        text = re.sub(r'```.*?```', '', read(source), flags=re.S)
        for target in re.findall(r'\]\(([^)\s]+)\)', text):
            if re.match(r'[a-z]+:', target):
                continue
            path, _, fragment = target.partition('#')
            destination = (source.parent / path).resolve() if path else source
            if not destination.exists():
                print(f'{name}: missing file {target}')
                broken += 1
            elif fragment and destination.suffix == '.md' and fragment not in anchors(destination):
                print(f'{name}: missing anchor {target}')
                broken += 1
    print('links ok' if broken == 0 else f'{broken} broken links')
    return 1 if broken else 0


if __name__ == '__main__':
    raise SystemExit(main())
```

- [ ] **Step 3: Write `$T/coverage.py`**

This check fails until every reusable source line is in the library.
It skips `instructions/maintenance/`, because this plan and the review record quote the source.

```python
# Usage: python3 -I coverage.py <source.md> <repo-root>
import re
import sys
import pathlib

PREFIX = re.compile(r'^\s*(?:(?:#+|>|[*-]|\d+(?:\.\d+)*\.?|\|)\s*)+')
OMITTED = set(range(1, 54)) | set(range(480, 518))
EDITED = {79, 81, 111, 154, 188, 219, 277, 286, 361, 412, 428, 456, 458, 462}


def norm(text):
    return re.sub(r'[^a-z0-9]+', ' ', text.lower()).strip()


def main():
    source = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()
    library = pathlib.Path(sys.argv[2]) / 'instructions'
    guides = [p for p in library.rglob('*.md') if 'maintenance' not in p.relative_to(library).parts]
    corpus = ' '.join(norm(p.read_bytes().decode('utf-8', 'replace')) for p in guides)
    unexpected = []
    for number, line in enumerate(source, 1):
        body = norm(PREFIX.sub('', line))
        if len(body.split()) >= 3 and body not in corpus and number not in OMITTED | EDITED:
            unexpected.append(number)
    print('coverage ok' if not unexpected else f'unexpected missing lines: {unexpected}')
    return 1 if unexpected else 0


if __name__ == '__main__':
    raise SystemExit(main())
```

- [ ] **Step 4: Record the baseline state**

```bash
T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad
python3 -I $T/coverage.py ~/Work/TOUCH_EXPERIENCE.md .
python3 -I $T/check_links.py . instructions/UI_UX.md instructions/UI_UX_COMPONENTS.md \
  instructions/frontend/KEYBOARD.md instructions/frontend/FRONTEND.md instructions/WORKFLOW.md \
  instructions/README.md instructions/browser-extensions/BROWSER_EXTENSIONS.md instructions/ACCESS_CONTROL.md
python3 -m unittest discover -s scripts/tests 2>&1 | tail -3
python3 scripts/update_template_baseline.py
```

Expected: coverage fails with many unexpected lines. Write down any pre-existing broken links, so that later runs show only new breakage.
Tests: `Ran 213 tests` and `OK`. The baseline reports "stale" only because this plan file is new. Task 5 registers it.

### Task 2: Build `instructions/frontend/TOUCH.md`

**Files:**
- Create: `$T/build_touch.py` (not committed), `instructions/frontend/TOUCH.md` (UTF-8)

**Interfaces:**
- Produces anchors that later tasks link to: `#1-terms`, `#2-interaction-modes`, `#52-diagramming-and-other-canvases`, `#6-thresholds`, `#8-implementation-rules`.
- Links to `../UI_UX.md#pointer-invariants`, which Task 3 creates, `../ACCESS_CONTROL.md#disabling-canvas-interactions-for-viewers`, and `../apps/APPS.md#apple-ui-conventions`.

- [ ] **Step 1: Write `$T/build_touch.py`**

The script slices the kept ranges, renames headings, and applies each edit as an exact replacement that must match once.

```python
# Usage: python3 -I build_touch.py <source.md> <guid> <output.md>
import hashlib
import pathlib
import sys

HEADER = '''<!--
SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
SPDX-FileCopyrightText: 2026 Outcrop Inc
SPDX-License-Identifier: MIT
Repository: instructions
File GUID: {guid}
Created: 2026
-->

<!-- AGENT: Browser touch, mouse, trackpad, and pen gesture registry; pointer counterpart of KEYBOARD.md. -->

<!--
  ⚓ CONCEPT: PointerGestureRegistry
  📜 PURPOSE: Defines the canonical meaning of each touch, mouse, trackpad, and pen input, so that one gesture performs one action in every component.
  🔗 RELATES: [[KEYBOARD]], [[UI_UX]], [[UI_UX_COMPONENTS]], [[MASTER_COMPONENT_LIST]], [[AccessibilityFocus]]
  ⚡ FLOW: [Pointer Input] -> [Pointer Gesture Recognizer] -> [Pointer Gesture Registry Mapping] -> [Component Action]
-->

# Touch and pointer gesture registry

Read the common pointer behavior and the four pointer invariants in [UI_UX.md](../UI_UX.md#pointer-invariants).
These tables describe the browser profile and named browser component profiles.
Native applications follow platform conventions in [APPS.md](../apps/APPS.md#apple-ui-conventions).
Named catalog components describe intended roles. Their availability comes from the consuming project's catalog.
This guide is the pointer counterpart of [KEYBOARD.md](KEYBOARD.md). A gesture must perform the same action in every component that supports that gesture.
'''

RANGES = [(54, 78), (90, 108), (109, 131), (132, 159), (160, 339), (340, 358),
          (359, 376), (377, 440), (441, 451), (452, 478)]

LINES = {
    '## 2. Terms': '## 1. Terms',
    '### Interaction modes': '## 2. Interaction modes\n\n'
        'The four [pointer invariants](../UI_UX.md#pointer-invariants) apply in each mode. A mode never overrides them.',
    '- Show the current mode in the toolbar or the status bar.':
        '- Show the current mode in the toolbar or the status bar.\n'
        '- A person without edit permission gets `view`. '
        '[ACCESS_CONTROL.md](../ACCESS_CONTROL.md#disabling-canvas-interactions-for-viewers) defines the permission checks.',
    '## 4. Gesture meanings for touch': '## 3. Gesture meanings for touch',
    '## 5. Gesture meanings for mouse, trackpad, and pen': '## 4. Gesture meanings for mouse, trackpad, and pen',
    '## 6. Contexts': '## 5. Contexts',
    '### 6.1 Application shell and navigation': '### 5.1 Application shell and navigation',
    '### 6.2 Diagramming and other canvases': '### 5.2 Diagramming and other canvases',
    '### 6.3 Writing': '### 5.3 Writing',
    '### 6.4 Editing structured data': '### 5.4 Editing structured data',
    '### 6.5 Viewing analytics': '### 5.5 Viewing analytics',
    '### 6.6 Configuration': '### 5.6 Configuration',
    '## 7. Thresholds': '## 6. Thresholds',
    '## 8. Required alternatives': '## 7. Required alternatives',
    '## 9. Implementation rules': '## 8. Implementation rules',
    '## 10. Feedback': '## 9. Feedback',
    '## 11. Review checklist': '## 10. Review checklist',
    '13. Do the Playwright tests cover a tap, a long press, a drag, and a pinch with a touch pointer?':
        '13. Do the Playwright tests cover a tap, a long press, a drag, and a pinch with a touch pointer?\n'
        '14. If the change gives an existing gesture a new meaning, do the release notes announce the change?',
}

TEXT = {
    'Section 6 gives the detail for each context.': 'Section 5 gives the detail for each context.',
    'No equivalent. See rule 4.': 'No equivalent. See pointer invariant 4.',
    'and the maxGraph canvas in the Diagrams application.':
        'and each diagram canvas that a third-party library renders.',
    'Section 3 defines the modes.': 'Section 2 defines the modes.',
    'This command satisfies rule 4.': 'This command satisfies pointer invariant 4.',
    'They also apply to the planned `DashboardGrid` and `Gantt` components.':
        'They also apply to `DashboardGrid` and `Gantt` when the catalog provides them.',
    'Rule 4 requires a tap alternative for each gesture.':
        'Pointer invariant 4 requires a tap alternative for each gesture.',
    'This section is a proposal. The component library does not have this property today.':
        'This section is a proposal. The interface is optional. Provide it only together with the shared gesture recognizer.',
    'The recognizer rejects a binding that breaks a rule in section 3.':
        'The recognizer rejects a binding that breaks a [pointer invariant](../UI_UX.md#pointer-invariants).',
    'match the tables in sections 4, 5, and 6?': 'match the tables in sections 3, 4, and 5?',
    'the alternative that section 8 requires?': 'the alternative that section 7 requires?',
    'the `touch-action` value from section 9?': 'the `touch-action` value from section 8?',
}


def main():
    source, guid, output = sys.argv[1:4]
    data = pathlib.Path(source).read_bytes()
    assert hashlib.sha256(data).hexdigest().startswith('c2ed655a6833e8fa'), 'source changed'
    lines = data.decode('utf-8').splitlines()
    body = [line for start, end in RANGES for line in lines[start - 1:end]]
    for old, new in LINES.items():
        assert body.count(old) == 1, old
        body[body.index(old)] = new
    text = '\n'.join(body)
    for old, new in TEXT.items():
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    page = HEADER.format(guid=guid) + '\n' + text.rstrip('\n') + '\n'
    pathlib.Path(output).write_text(page, encoding='utf-8')


if __name__ == '__main__':
    main()
```

- [ ] **Step 2: Build the guide**

```bash
T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad
python3 -I $T/build_touch.py ~/Work/TOUCH_EXPERIENCE.md "$(uuidgen | tr A-Z a-z)" instructions/frontend/TOUCH.md
```

Expected: no assertion error.

- [ ] **Step 3: Check for leftover project facts and stale references**

```bash
grep -n -E "rule [0-9]|Rule [0-9]|section [0-9]|sections [0-9]|maxGraph|issue 176|15 November|components team|product owner|planned" instructions/frontend/TOUCH.md
```

Expected: only the three checklist lines, `sections 3, 4, and 5`, `section 7 requires`, and `section 8?`. The pattern is case-sensitive, so `Section 5 gives` and `Section 2 defines` do not match. Check them by eye.

- [ ] **Step 4: Check encoding, links, and coverage**

```bash
T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad
file instructions/frontend/TOUCH.md
python3 -I $T/check_links.py . instructions/frontend/TOUCH.md
python3 -I $T/coverage.py ~/Work/TOUCH_EXPERIENCE.md .
```

Expected: `UTF-8 text`. The only broken links are the 3 to `../UI_UX.md#pointer-invariants`, which Task 3 creates.
Coverage reports unexpected lines `[83, 84, 85, 86, 88]`. These invariant lines move to UI_UX.md in Task 3.

- [ ] **Step 5: Commit**

```bash
git add instructions/frontend/TOUCH.md instructions/maintenance/touch-guidance-plan.md
git commit -F - <<'EOF'
docs: add browser touch and pointer gesture registry

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01F9qiovzGnJpdiF5FGgfrKo
EOF
```

### Task 3: Shared pointer policy in `UI_UX.md` and component profiles

**Files:**
- Modify: `instructions/UI_UX.md`, `instructions/UI_UX_COMPONENTS.md`

**Interfaces:**
- Produces: anchor `UI_UX.md#pointer-invariants`.
- Consumes: `frontend/TOUCH.md#6-thresholds`, `frontend/TOUCH.md#52-diagramming-and-other-canvases`.

- [ ] **Step 1: Route readers from the introduction**

After line 16, `[KEYBOARD.md](frontend/KEYBOARD.md) holds detailed browser shortcut tables and their focus scopes.`, insert:

```markdown
[TOUCH.md](frontend/TOUCH.md) holds detailed browser touch, mouse, trackpad, and pen gesture tables.
```

- [ ] **Step 2: Change the target-size policy (D1)**

Replace line 283:

```markdown
For the browser library, touch-oriented interfaces should target at least 44 by 44 CSS pixels where layout permits.
```

with:

```markdown
Browser targets must meet the coarse-pointer and fine-pointer minimums in [TOUCH.md](frontend/TOUCH.md#6-thresholds).
```

- [ ] **Step 3: Add the pointer invariants (D3)**

After line 285, `Hover information must also be available through keyboard focus or another explicit action.`, insert a blank line and:

```markdown
### Pointer invariants

No component can override these four rules on any platform. The [browser gesture tables](frontend/TOUCH.md) follow from them.

1. **Two fingers change the view. Two fingers never change the content.** A two-finger drag pans. A pinch zooms. A two-finger gesture never moves, resizes, draws, selects, or deletes an object.
2. **One finger acts on the thing that it touches.** A finger on an object acts on that object. A finger on the background moves the view.
3. **A long press and a secondary click have the same meaning.** They open the context menu for the thing below the pointer.
4. **Each gesture has an alternative that needs only a tap or a primary click.** A hover, a drag, a pinch, a long press, and a modifier key are accelerators. They are never the only path to an action.

Rule 1 has one reason. A person who navigates a diagram with two fingers must never damage the diagram by accident. Rule 4 implements Web Content Accessibility Guidelines (WCAG) 2.2 success criteria 2.5.1 and 2.5.7.
```

- [ ] **Step 4: Extend the acceptance checklist**

After line 841, `- [ ] Touch targets meet the applicable target-size requirement.`, insert:

```markdown
- [ ] Two-finger gestures change only the view, and each gesture has a tap or click alternative.
```

- [ ] **Step 5: Link the component profiles**

In `UI_UX_COMPONENTS.md`, after line 1113, `The minimap must not be the only navigation method.`, insert a blank line and:

```markdown
Browser canvases use the gesture meanings in [TOUCH.md](frontend/TOUCH.md#52-diagramming-and-other-canvases).
```

In the `text` contract block, after line 1541, `- non-drag alternative`, insert:

```text
- touch, trackpad, and pen gestures (browser: frontend/TOUCH.md)
```

- [ ] **Step 6: Verify**

```bash
T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad
python3 -I $T/check_links.py . instructions/UI_UX.md instructions/UI_UX_COMPONENTS.md instructions/frontend/TOUCH.md
python3 -I $T/coverage.py ~/Work/TOUCH_EXPERIENCE.md .
file instructions/UI_UX.md instructions/UI_UX_COMPONENTS.md
```

Expected: no broken links except any recorded in Task 1. `coverage ok`. Both files are still UTF-8.

- [ ] **Step 7: Commit**

```bash
git add instructions/UI_UX.md instructions/UI_UX_COMPONENTS.md
git commit -F - <<'EOF'
docs: adopt pointer invariants and mandatory browser target sizes

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01F9qiovzGnJpdiF5FGgfrKo
EOF
```

### Task 4: Browser routing links

**Files:**
- Create: `$T/edit_frontend.py` (not committed)
- Modify: `instructions/frontend/KEYBOARD.md`, `instructions/frontend/FRONTEND.md`, `instructions/WORKFLOW.md`, `instructions/README.md`, `instructions/browser-extensions/BROWSER_EXTENSIONS.md`, `instructions/ACCESS_CONTROL.md`

**Interfaces:**
- Consumes: `frontend/TOUCH.md`, `#2-interaction-modes`, `#8-implementation-rules`.

- [ ] **Step 1: KEYBOARD.md**

Line 15, `  🔗 RELATES: [[UI_UX]], [[AccessibilityFocus]], [[MASTER_COMPONENT_LIST]]`, becomes `  🔗 RELATES: [[UI_UX]], [[TOUCH]], [[AccessibilityFocus]], [[MASTER_COMPONENT_LIST]]`.

After line 25, `This keeps editor actions, such as Bold or Insert Link, distinct from shell panel or palette actions.`, insert:

```markdown
[TOUCH.md](TOUCH.md) is the pointer counterpart of this registry.
```

- [ ] **Step 2: FRONTEND.md, keeping CP1252**

Write `$T/edit_frontend.py`:

```python
# Usage, from the repository root: python3 -I edit_frontend.py
import pathlib

path = pathlib.Path('instructions/frontend/FRONTEND.md')
text = path.read_bytes().decode('cp1252')
edits = [
    ('| Browser keyboard registry | [KEYBOARD.md](KEYBOARD.md) |\n',
     '| Browser keyboard registry | [KEYBOARD.md](KEYBOARD.md) |\n'
     '| Browser touch and pointer gestures | [TOUCH.md](TOUCH.md) |\n'),
    ('  - Auto layout features\n',
     '  - Auto layout features\n'
     '- Implement standard touch, mouse, trackpad, and pen gestures. See instructions/frontend/TOUCH.md for guidance.\n'),
    ('*   **Hover:** Interactive elements must have a hover state to indicate clickability.\n',
     '*   **Hover:** Interactive elements must have a hover state to indicate clickability on devices that support hover. '
     'Put hover styles in `@media (hover: hover)` so that a tap does not leave a hover style. '
     'See [TOUCH.md](TOUCH.md#8-implementation-rules).\n'),
]
for old, new in edits:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
path.write_bytes(text.encode('cp1252'))
```

The second edit adds the touch bullet to section 3.2, UI Interaction Patterns, after its panning and zooming list.

```bash
T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad
python3 -I $T/edit_frontend.py
file instructions/frontend/FRONTEND.md
git diff --numstat -- instructions/frontend/FRONTEND.md
```

Expected: `Non-ISO extended-ASCII text`, and `3  1  instructions/frontend/FRONTEND.md` (3 insertions, 1 deletion).

- [ ] **Step 3: WORKFLOW.md**

After line 84, `| Browser keyboard bindings or shortcut tables | [KEYBOARD.md](frontend/KEYBOARD.md) |`, insert:

```markdown
| Browser touch, mouse, trackpad, or pen gestures | [TOUCH.md](frontend/TOUCH.md) |
```

Line 249, `- For UI/UX work, read [UI_UX.md](UI_UX.md) and only the relevant component or keyboard references.`, becomes:

```markdown
- For UI/UX work, read [UI_UX.md](UI_UX.md) and only the relevant component, keyboard, or pointer references.
```

- [ ] **Step 4: README.md**

Line 28 becomes:

```markdown
Load only relevant [component profiles](UI_UX_COMPONENTS.md#select-component-profiles), [keyboard details](frontend/KEYBOARD.md), and [pointer details](frontend/TOUCH.md).
```

Insert one tree line after each KEYBOARD.md tree line:

| After line | Insert |
| --- | --- |
| 285, `│   ├── KEYBOARD.md  [browser keyboard behavior]` | `│   ├── TOUCH.md  [browser touch and pointer behavior]` |
| 330, `│   ├── KEYBOARD.md  [browser keyboard interactions]` | `│   ├── TOUCH.md  [browser touch and pointer interactions]` |
| 418, `├── frontend/KEYBOARD.md      [keyboard interactions]` | `├── frontend/TOUCH.md         [touch and pointer interactions]` |

The third line keeps the bracket column: 17 characters and 9 spaces equal 20 characters and 6 spaces.

- [ ] **Step 5: BROWSER_EXTENSIONS.md**

Line 24 becomes:

```markdown
Use [UI_UX.md](../UI_UX.md) and relevant [keyboard](../frontend/KEYBOARD.md) and [pointer](../frontend/TOUCH.md) guidance for user interaction.
```

- [ ] **Step 6: ACCESS_CONTROL.md**

After line 580, `## Disabling Canvas Interactions for Viewers`, and its blank line, insert:

```markdown
Open the canvas for a viewer in the `view` interaction mode from [TOUCH.md](frontend/TOUCH.md#2-interaction-modes). The checks below enforce that mode.

```

- [ ] **Step 7: Verify**

```bash
T=/private/tmp/claude-501/-Users-vijaikalyan-Work-pvk2007-instructions/9059815a-a054-4e38-aef2-b4bda2a228a9/scratchpad
python3 -I $T/check_links.py . instructions/frontend/KEYBOARD.md instructions/frontend/FRONTEND.md \
  instructions/WORKFLOW.md instructions/README.md instructions/browser-extensions/BROWSER_EXTENSIONS.md \
  instructions/ACCESS_CONTROL.md instructions/frontend/TOUCH.md instructions/UI_UX.md instructions/UI_UX_COMPONENTS.md
file instructions/frontend/*.md instructions/WORKFLOW.md instructions/README.md instructions/ACCESS_CONTROL.md
python3 -m unittest discover -s scripts/tests 2>&1 | tail -3
./configure.sh --check
```

Expected: no new broken links, unchanged encodings, `OK` for 213 tests, and `Profile check passed.`

- [ ] **Step 8: Commit**

```bash
git add instructions/frontend/KEYBOARD.md instructions/frontend/FRONTEND.md instructions/WORKFLOW.md \
  instructions/README.md instructions/browser-extensions/BROWSER_EXTENSIONS.md instructions/ACCESS_CONTROL.md
git commit -F - <<'EOF'
docs: route browser pointer work to the touch registry

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01F9qiovzGnJpdiF5FGgfrKo
EOF
```

### Task 5: Records and template baseline

**Files:**
- Create: `instructions/maintenance/touch-guidance-review.md`
- Modify: `instructions/maintenance/instructions.status.md`, `CHANGELOG.md`, `CONVERSATION.md`, `agentknowledge/history.jsonl`, `agentknowledge/decisions.yaml`
- Regenerate: `instructions/templates/repository/inherited-files.json`

- [ ] **Step 1: Write the review record**

Create `instructions/maintenance/touch-guidance-review.md` with the SPDX header, a new GUID, and `<!-- AGENT: Provenance and verification for the touch and pointer guidance fold. -->`. Sections:

- `# Touch and pointer guidance fold`: date 18 December 2026, source path, SHA-256 prefix `c2ed655a6833e8fa`, branch `docs/touch-guidance`.
- `## Content map`: copy the content map table from this plan.
- `## Omitted project facts`: source lines 12-53 and 480-517, with the reason for each from the content map.
- `## Policy changes`: D1, D3, and D5 from the Decisions table, each with the old and new wording. State that D2 keeps `pointerBindings` as an optional proposal.
- `## Overlap`: UI_UX.md lines 269-279 and pointer invariant 4 both remain. The invariant generalizes the existing drag and hover rule. TOUCH.md section 6 is the only owner of the numeric thresholds.
- `## Verification`: paste the actual output lines from Task 4 Step 7 and from the coverage check.

- [ ] **Step 2: Update the status file and changelog**

Append to `instructions/maintenance/instructions.status.md`:

```markdown
## 18 December 2026: touch and pointer registry

instructions/frontend/TOUCH.md is the browser pointer counterpart of KEYBOARD.md.
UI_UX.md owns the four pointer invariants for all platforms. TOUCH.md owns the browser thresholds.
Source project facts from TOUCH_EXPERIENCE.md remain at their source. See touch-guidance-review.md.
```

Insert below `# Changelog` and its blank line in `CHANGELOG.md`:

```markdown
## 18 December 2026: touch and pointer gesture registry

- Added a browser touch, mouse, trackpad, and pen gesture registry beside the keyboard registry.
- Added four pointer invariants to the shared UI guide for all platforms.
- Required browser targets of 44 pixels on coarse pointers and 24 pixels on fine pointers.
- Limited hover styles to devices that support hover.

```

- [ ] **Step 3: Update CONVERSATION.md**

Append this section. Add the owner's message that started execution, verbatim, before the last `Response:`.

```markdown


## 18 December 2026: touch and pointer guidance

User: There are additional UI experience and touch experience and language instructions that are stored in ~/Work/. There are LANDUAGE.md and UI_EXPERIENCE.md and TOUCH_EXPERIENCE.md. Have we folded the instructions within them into this repository as appropriate?

User: check if the instructions about touch are already coveredin ui or ui experience already just in case before folding it in.

Response: LANGUAGE.md and UI_EXPERIENCE.md are already folded into LANGUAGE.md, UI_UX.md, and UI_UX_COMPONENTS.md. TOUCH_EXPERIENCE.md is not folded. UI_UX.md covers only its principles: no core task needs drag, hover, or a precise pointer, drag alternatives, 44-pixel targets, and hover alternatives. Gesture meanings, thresholds, interaction modes, and Pointer Events rules are absent.

User: Makes sense. So don't do anything about UI_EXPERIENCE.md and LANGUAGE.md. Plan out how ew will fold TOUCH_EXPERIENCE.md in.

Response: Wrote instructions/maintenance/touch-guidance-plan.md. The owner chose mandatory 44 and 24 pixel targets, pointerBindings as a marked proposal, and pointer invariants in UI_UX.md for all platforms.

Response: Added instructions/frontend/TOUCH.md, pointer invariants and the target-size policy in UI_UX.md, and routing links. Source project facts remain at their source. Tests, link checks, and the coverage check pass.
```

- [ ] **Step 4: Update the agent knowledge records**

Append one line to `agentknowledge/history.jsonl`. The file is append-only.

```json
{"date": "2026-12-18", "task": "Fold touch and pointer experience guidance", "files": ["instructions/frontend/TOUCH.md", "instructions/UI_UX.md", "instructions/UI_UX_COMPONENTS.md", "instructions/frontend/KEYBOARD.md", "instructions/frontend/FRONTEND.md", "instructions/WORKFLOW.md", "instructions/README.md", "instructions/browser-extensions/BROWSER_EXTENSIONS.md", "instructions/ACCESS_CONTROL.md", "instructions/maintenance/touch-guidance-plan.md", "instructions/maintenance/touch-guidance-review.md", "instructions/maintenance/instructions.status.md", "CHANGELOG.md", "CONVERSATION.md"], "summary": "Added a browser pointer gesture registry beside KEYBOARD.md, pointer invariants for all platforms and a mandatory browser target-size policy in UI_UX.md, and routing links. Source project facts stay at their source."}
```

Append to `agentknowledge/decisions.yaml`:

```yaml
- id: ADR-012
  title: Keep pointer invariants in UI_UX.md and browser gesture tables in TOUCH.md
  date: 2026-12-18
  status: Accepted
  context: >-
    The owner requested folding a touch and pointer experience specification into the shared guides.
    The four pointer invariants apply on all platforms and belong with the common UI baseline.
    Browser gesture meanings, thresholds, and Pointer Events rules mirror the keyboard registry.
    Browser targets are mandatory: 44 CSS pixels on coarse pointers and 24 on fine pointers.
    Hover styles apply only where hover exists. pointerBindings remains an optional proposal.
    Project audit facts stay at their source.
  files:
    - instructions/frontend/TOUCH.md
    - instructions/UI_UX.md
    - instructions/frontend/FRONTEND.md
```

```bash
tail -1 agentknowledge/history.jsonl | python3 -m json.tool > /dev/null && echo json ok
python3 -c "import sys; t=open('agentknowledge/decisions.yaml').read(); assert t.count('id: ADR-012') == 1; print('adr ok')"
```

- [ ] **Step 5: Register the template baseline (last write)**

The baseline hashes `instructions/maintenance/` and `agentknowledge/`. Write nothing to those folders after this step.

```bash
python3 scripts/update_template_baseline.py
python3 scripts/update_template_baseline.py --apply
python3 scripts/update_template_baseline.py
python3 -m unittest discover -s scripts/tests 2>&1 | tail -3
```

Expected: `stale`, then `updated`, then `Template baseline is current.`, then `OK`.

- [ ] **Step 6: Commit**

```bash
git add instructions/maintenance/touch-guidance-review.md instructions/maintenance/instructions.status.md \
  CHANGELOG.md CONVERSATION.md agentknowledge/history.jsonl agentknowledge/decisions.yaml \
  instructions/templates/repository/inherited-files.json
git commit -F - <<'EOF'
docs: record touch guidance fold and refresh template baseline

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01F9qiovzGnJpdiF5FGgfrKo
EOF
```

### Task 6: Final review

- [ ] **Step 1: Repeat the verification**

Run Task 4 Step 7, the coverage check, and `python3 scripts/update_template_baseline.py`. All pass, and the baseline is current.

- [ ] **Step 2: Review the branch diff**

```bash
git diff main --stat
git diff main --quiet -- instructions/LANGUAGE.md && echo "LANGUAGE.md unchanged"
git status --short
```

Expected: only the files in this plan, LANGUAGE.md unchanged, and a clean working tree.

- [ ] **Step 3: Report**

Report the four commits, the verification output, and the D1-D5 policy record. Do not push or open a pull request until the owner asks.
