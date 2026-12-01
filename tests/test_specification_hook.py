"""Exercise the tracked hook with real commits in disposable Git repositories."""

import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

import pytest


pytest.importorskip("markdown", reason="requires the specification renderer dependency")
ROOT = Path(__file__).resolve().parents[1]
SPECIFICATION = Path("docs/Specification")
DOCUMENT = SPECIFICATION / "METIS_AIT_Archive_Specification.md"
HTML = DOCUMENT.with_suffix(".html")


@pytest.fixture
def checkout(tmp_path):
    repo = tmp_path / "checkout"
    repo.mkdir()
    for path in (
        Path(".githooks/pre-commit"), DOCUMENT, HTML,
        SPECIFICATION / "assets/metis.css",
        SPECIFICATION / "tools/update_contents.py",
        SPECIFICATION / "tools/render.py",
    ):
        destination = repo / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / path, destination)

    # Use the test interpreter, even when pytest itself runs from a virtualenv.
    python = repo / ".venv/bin/python"
    python.parent.mkdir(parents=True)
    python.write_text(f'#!/bin/sh\nexec {shlex.quote(sys.executable)} "$@"\n')
    python.chmod(0o755)
    (repo / ".gitignore").write_text(".venv/\n")

    # Keep Git's inherited index/worktree settings away from the real checkout.
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith("GIT_")}

    def git(*args, check=True):
        return subprocess.run(
            ["git", "-c", "user.name=Specification hook test",
             "-c", "user.email=hook-test@example.invalid",
             "-c", "commit.gpgsign=false", *args],
            cwd=repo, env=environment, text=True, capture_output=True, check=check,
        )

    git("init", "--quiet")
    git("config", "--local", "core.hooksPath", ".githooks")
    for tool in ("update_contents.py", "render.py"):
        subprocess.run([sys.executable, str(SPECIFICATION / "tools" / tool)],
                       cwd=repo, check=True, capture_output=True)
    git("add", ".gitignore", ".githooks", str(SPECIFICATION))
    git("commit", "-qm", "Initial specification")
    return repo, git


def test_stale_outputs_are_updated_and_must_be_staged(checkout):
    repo, git = checkout
    original_head = git("rev-parse", "HEAD").stdout
    original_html = (repo / HTML).read_bytes()
    source = (repo / DOCUMENT).read_text() + "\n## Additional section\n"
    (repo / DOCUMENT).write_text(source)
    git("add", str(DOCUMENT))

    result = git("commit", "-qm", "Add section", check=False)
    assert result.returncode != 0
    assert "Review and stage" in result.stderr
    assert git("rev-parse", "HEAD").stdout == original_head
    updated = (repo / DOCUMENT).read_text()
    assert "## Additional section\n" not in updated
    assert " Additional section](#" in updated
    assert (repo / HTML).read_bytes() != original_html
    assert git("show", f":{DOCUMENT}").stdout == source

    git("add", str(DOCUMENT), str(HTML))
    git("commit", "-qm", "Add section")
    assert git("show", f"HEAD:{HTML}").stdout == (repo / HTML).read_text()
    assert git("status", "--porcelain").stdout == ""


@pytest.mark.parametrize("unstaged", [
    DOCUMENT, SPECIFICATION / "assets/metis.css",
    SPECIFICATION / "tools/render.py",
])
def test_unstaged_inputs_are_preserved(checkout, unstaged):
    repo, git = checkout
    original_html = (repo / HTML).read_bytes()
    source = (repo / DOCUMENT).read_text() + "\nStaged change.\n"
    (repo / DOCUMENT).write_text(source)
    git("add", str(DOCUMENT))
    path = repo / unstaged
    content = path.read_text() + "\nUnstaged work.\n"
    path.write_text(content)

    result = git("commit", "-qm", "Partial specification", check=False)
    assert result.returncode != 0
    assert "unstaged edits" in result.stderr
    assert path.read_text() == content
    assert (repo / HTML).read_bytes() == original_html
    assert git("show", f":{DOCUMENT}").stdout == source


def test_unrelated_commits_skip_the_tools(checkout):
    repo, git = checkout
    original_html = (repo / HTML).read_bytes()
    source = (repo / DOCUMENT).read_text() + "\n## Unfinished heading\n"
    (repo / DOCUMENT).write_text(source)
    (repo / "notes.txt").write_text("Unrelated change.\n")
    git("add", "notes.txt")

    git("commit", "-qm", "Unrelated change")
    assert (repo / DOCUMENT).read_text() == source
    assert (repo / HTML).read_bytes() == original_html


def test_tool_failure_blocks_the_commit(checkout):
    repo, git = checkout
    original_head = git("rev-parse", "HEAD").stdout
    renderer = SPECIFICATION / "tools/render.py"
    (repo / renderer).write_text("raise SystemExit('Renderer failed')\n")
    git("add", str(renderer))

    result = git("commit", "-qm", "Broken renderer", check=False)
    assert result.returncode != 0
    assert "Renderer failed" in result.stderr
    assert git("rev-parse", "HEAD").stdout == original_head
