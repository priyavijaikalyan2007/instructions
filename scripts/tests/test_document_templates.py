#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Priya Vijai Kalyan <priyavijai.kalyan2007@proton.me>
# SPDX-FileCopyrightText: 2026 Outcrop Inc
# SPDX-License-Identifier: MIT
# Repository: instructions
# File GUID: 908973dc-811b-4050-a7f8-e531bc9018a5
# Created: 2026

# COMPONENT: Document template library tests
# PURPOSE: Keep template headers, markers, preambles, placeholders, the selection table, and links consistent.
# RELATES: instructions/documents/DOCUMENTS.md, instructions/maintenance/document-templates-design.md
# FLOW: Library files -> structural assertions.

from pathlib import Path
import re
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
LIBRARY = ROOT / "instructions" / "documents"
GUIDE = LIBRARY / "DOCUMENTS.md"
START = "<!-- template:start -->"
END = "<!-- template:end -->"
PREAMBLE_FIELDS = ("Class", "Use when", "Not for", "Output", "Budget")
HEADER = re.compile(
    r"\A<!--\n(?:SPDX-FileCopyrightText: .+\n)+SPDX-License-Identifier: .+\nRepository: instructions\n"
    r"File GUID: [0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\nCreated: \d{4}\n-->\n\n"
    r"<!-- AGENT: .+ -->\n")
LINK = re.compile(r"\]\(<?([^\s)>]+)>?\)")
EXTERNAL = ("https:", "http:", "mailto:", "#")
STRAY_ANGLE = re.compile(r"<(?!fill: |!--|/?(?:br|kbd|details|summary)\b)[A-Za-z]")
CLASS_BY_FOLDER = {
    "setup": "Setup",
    "full": "Full document",
    "records": "Short record",
    "user": "User-facing",
    "comms": "Customer comms",
    "gtm": "GTM",
}
PUBLISHED = {"User-facing", "Customer comms", "GTM"}
ORDERED_HEADINGS = {
    "Setup": ("## Summary", "## Open questions"),
    "Full document": ("## Summary", "## Risks and tradeoffs", "## Open questions", "## Appendix A: "),
    "Short record": ("## Summary", "## Open questions"),
    "User-facing": ("## What this is for", "## How to use it", "## Watch out for", "## FAQ", "## Details"),
    "Customer comms": ("## What is happening", "## Who is affected", "## What to do", "## What happens next"),
    "GTM": ("## Core message", "## Claims check", "## Call to action", "## Assets", "## Platform limits", "## Disclosures"),
}
# The KB article puts symptoms first for readers who arrive by searching.
# The incident update uses one block for each incident stage.
HEADING_EXCEPTIONS = {"user/kb-article.md", "comms/incident-update.md"}


def templates():
    """Return every template file, which is every Markdown file except the guide."""
    return sorted(path for path in LIBRARY.rglob("*.md") if path != GUIDE)


def body(text):
    """Return the text that agents copy into a new document."""
    return text.split(START, 1)[1].split(END, 1)[0]


def outside_body(text):
    """Return the preamble and any text after the end marker."""
    if START not in text:
        return text
    return text.split(START, 1)[0] + text.split(END, 1)[1]


def selection_table():
    """Return the 'Select a template' section of the guide."""
    text = GUIDE.read_text()
    return text.split("## Select a template", 1)[1].split("\n## ", 1)[0]


def preamble_value(text, field):
    """Return one value from the preamble table, or None."""
    match = re.search(rf"(?m)^\| {re.escape(field)} \| (.+?) \|$", outside_body(text))
    return match.group(1) if match else None


class DocumentTemplateTests(unittest.TestCase):
    """Check the structure that agents rely on when they copy and fill a template."""

    def test_library_has_guide_and_templates(self):
        self.assertTrue(GUIDE.is_file())
        self.assertTrue(templates())

    def test_every_file_has_standard_header(self):
        for path in [GUIDE, *templates()]:
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                self.assertRegex(path.read_text(), HEADER)

    def test_every_template_has_one_ordered_marker_pair(self):
        for path in templates():
            text = path.read_text()
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                self.assertEqual((text.count(START), text.count(END)), (1, 1))
                self.assertLess(text.index(START), text.index(END))

    def test_every_preamble_names_required_fields(self):
        for path in templates():
            preamble = path.read_text().split(START, 1)[0]
            for field in PREAMBLE_FIELDS:
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), field=field):
                    self.assertRegex(preamble, rf"(?m)^\| {re.escape(field)} \| .+ \|$")

    def test_selection_table_lists_exactly_the_templates(self):
        listed = {(LIBRARY / unquote(target)).resolve() for target in LINK.findall(selection_table())}
        self.assertEqual(listed, {path.resolve() for path in templates()})

    def test_relative_links_outside_bodies_resolve(self):
        for path in [GUIDE, *templates()]:
            for target in LINK.findall(outside_body(path.read_text())):
                if target.startswith(EXTERNAL):
                    continue
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), target=target):
                    self.assertTrue((path.parent / unquote(target.split("#")[0])).exists())

    def test_bodies_contain_no_relative_links(self):
        for path in templates():
            for target in LINK.findall(body(path.read_text())):
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), target=target):
                    self.assertTrue(target.startswith(EXTERNAL))

    def test_bodies_mark_values_only_with_fill(self):
        for path in templates():
            for line in body(path.read_text()).splitlines():
                with self.subTest(path=path.relative_to(LIBRARY).as_posix(), line=line):
                    self.assertIsNone(STRAY_ANGLE.search(line))

    def test_gtm_templates_state_the_generated_text_rule(self):
        for path in sorted((LIBRARY / "gtm").glob("*.md")):
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                self.assertRegex(body(path.read_text()), r"(?m)^\| Generated text \|")


    def test_template_class_matches_folder(self):
        for path in templates():
            folder = path.relative_to(LIBRARY).parts[0]
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                self.assertEqual(preamble_value(path.read_text(), "Class"), CLASS_BY_FOLDER[folder])

    def test_metadata_form_matches_class(self):
        for path in templates():
            text = path.read_text()
            copied = body(text).lstrip("\n")
            with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                if preamble_value(text, "Class") in PUBLISHED:
                    self.assertTrue(copied.startswith("<!--\nStatus: "))
                else:
                    self.assertRegex(copied, r"(?m)^\| Status \| Owner \| Authors \| Updated \|")

    def test_class_headings_appear_in_order(self):
        for path in templates():
            name = path.relative_to(LIBRARY).as_posix()
            if name in HEADING_EXCEPTIONS:
                continue
            text = path.read_text()
            copied = body(text)
            with self.subTest(path=name):
                positions = []
                for heading in ORDERED_HEADINGS[preamble_value(text, "Class")]:
                    match = re.search(rf"(?m)^{re.escape(heading)}", copied)
                    self.assertIsNotNone(match, heading)
                    positions.append(match.start())
                self.assertEqual(positions, sorted(positions))

    def test_short_records_have_no_appendices(self):
        for path in templates():
            text = path.read_text()
            if preamble_value(text, "Class") == "Short record":
                with self.subTest(path=path.relative_to(LIBRARY).as_posix()):
                    self.assertNotRegex(body(text), r"(?m)^## Appendix")

if __name__ == "__main__":
    unittest.main()
