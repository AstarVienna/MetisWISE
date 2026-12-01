"""Optional Markdown tooling checks; no archive services are needed."""

from pathlib import Path
import runpy
import xml.etree.ElementTree as ET

import pytest


pytest.importorskip("markdown", reason="requires the specification renderer dependency")
TOOLS = Path(__file__).resolve().parents[1] / "docs/Specification/tools"
update_contents = runpy.run_path(str(TOOLS / "update_contents.py"))["update_contents"]
render = runpy.run_path(str(TOOLS / "render.py"))["render"]


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_number_sections_preserves_front_matter_and_code(newline):
    front = "# Specification\n\n## Revision history\n\nKeep this table.\n\n## Contents\n"
    code = "```markdown\n## Example heading\n```\n\n~~~\n### Another example\n~~~\n"
    source = (
        front + "\n- stale\n\n### Stale Contents heading\n\n"
        "## 9 Introduction\n\n### 9.7 Scope ###\n\n#### 9.7.2 Detail\n\n"
        "### Next\n\n" + code + "\n## 10 Delivery: Phase 1\n"
    ).replace("\n", newline)
    result = update_contents(source)

    assert result.startswith(front.replace("\n", newline))
    assert code.replace("\n", newline) in result
    assert f"## 1 Introduction{newline}" in result
    assert f"### 1.1 Scope ###{newline}" in result
    assert f"#### 1.1.1 Detail{newline}" in result
    assert f"### 1.2 Next{newline}" in result
    assert f"## 2 Delivery: Phase 1{newline}" in result
    contents = result.split(f"## Contents{newline}", 1)[1].split(
        f"{newline}## 1 Introduction", 1
    )[0]
    assert contents.strip().splitlines() == [
        "- [Revision history](#revision-history)",
        "- [1 Introduction](#1-introduction)",
        "- [2 Delivery: Phase 1](#2-delivery-phase-1)",
    ]
    assert update_contents(result) == result


def test_inserting_and_removing_sections_renumbers_headings_and_links():
    source = "## Contents\n\n## Start\n\n### Scope\n\n## End\n"
    numbered = update_contents(source)
    inserted = update_contents(numbered.replace("## 1 Start", "## Added\n\n## 1 Start"))
    assert "## 2 Start\n" in inserted
    assert "### 2.1 Scope\n" in inserted
    assert "- [3 End](#3-end)" in inserted
    removed = update_contents(inserted.replace("## 1 Added\n\n", ""))
    assert removed == numbered


def test_contents_links_resolve_to_rendered_numbered_headings():
    source = "## Contents\n\n## **Scope** & data\n\n### Detail\n\n## Scope & data\n"
    result = update_contents(source)
    tree = ET.fromstring("<root>" + render(result) + "</root>")
    ids = {heading.attrib["id"] for heading in tree.findall("./h2")}
    links = tree.findall("./ul/li/a")
    assert [link.text for link in links] == ["1 Scope & data", "2 Scope & data"]
    assert all(link.attrib["href"][1:] in ids for link in links)
    assert tree.find("./h3").text == "1.1 Detail"


@pytest.mark.parametrize("source", [
    "## No Contents\n",
    "## Contents\n\n## Contents\n",
    "## Contents\n\n## Parent\n\n#### Missing parent\n",
])
def test_invalid_structure_is_rejected(source):
    with pytest.raises(ValueError):
        update_contents(source)
