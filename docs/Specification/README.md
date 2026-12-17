# METIS Markdown document template

Write the document in [METIS_AIT_Archive_Specification.md](METIS_AIT_Archive_Specification.md). Keep these files in the software
repository and review their changes along with the code.

The focus is the METIS presentation: logo, brown title rules, sans-serif
headings, rose table headers, document information, approval table, and revision
history. The existing content is sample material to replace as the document is
written. The original LaTeX is retained in `LaTeX/` for comparison.

## Standalone print-style preview

For a simple preview with an A4 title page, document details, approval table,
and running print headers and footers, an optional small renderer is included.
It reads the same Markdown files and uses [assets/metis.css](assets/metis.css).

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python tools/render.py
```

Open the generated `METIS_AIT_Archive_Specification.html` in a browser. Use Print / Save as PDF with A4
paper and disable the browser's own headers and footers. Browser pagination
varies; this preview is an approximation of the LaTeX style. Keep `assets/`
beside the HTML when sharing it. Regenerate the HTML after editing Markdown;
do not edit it directly.

This lightweight preview supports ordinary Markdown, tables, and fenced code;
use MyST once adding MyST-specific directives or citations. A headless browser
could not run in this environment, so the print layout is not visually verified.

## Editing later

After changing headings, update section numbers and Contents from the repository root:

```sh
python3 docs/Specification/tools/update_contents.py
```

The tool finds the specification relative to its own location. An optional file
argument selects another Markdown document. It numbers headings after Contents
as `1`, `1.1`, `1.1.1`, and so on; the title and front matter stay unnumbered.
Use consecutive heading levels (`##`, then `###`, then `####`). Existing section
numbers are replaced on each run, so inserting or moving sections renumbers them.
It replaces the existing `## Contents` section with links to level 2 (`##`)
headings, excluding Contents itself and headings inside fenced code blocks.
It uses the same Markdown dependency and anchor rules as the HTML renderer.
Regenerate the HTML preview afterward with `tools/render.py`.

- Update the title and metadata in `METIS_AIT_Archive_Specification.md`, and the project title in `myst.yml`.
- Add sections with Markdown headings. Link to source code or existing repository
  documentation when the information is maintained there.
- Use Markdown tables, fenced code blocks, and images.
- Complete bibliography entries and replace legacy requirement section labels
  with links when the content exists. The original bibliography and referenced
  requirement sections were not supplied.
- GitHub renders the plain Markdown with its own styling. The METIS styling
  appears in MyST or the standalone HTML preview.

The PNG logos were rasterized from the supplied PDF logos. Neither renderer
requires the `LaTeX/` directory once the conversion is adopted.

## Automatic updates before commits

Enable the tracked Git hook once per checkout, from the repository root:

```sh
git config --local core.hooksPath .githooks
```

When specification files are staged, the hook runs `update_contents.py` and then
`render.py`. If the generated Markdown or HTML differs from the staged files, it
stops the commit: review the updates, stage both files, and retry the commit.
Unstaged changes to the Markdown, stylesheet, or either tool must be staged or
stashed first, so the generated HTML matches the inputs being committed.
The delivery report is handled independently by the same hook. Changes to the
hook itself check both documents; unrelated commits skip both tools.

The hook uses `docs/Specification/.venv/bin/python`, the repository's
`.venv/bin/python`, or `python3`, in that order. Install the Markdown dependency
from `tools/requirements.txt` in the selected environment, as described above.
Git hook settings are local and are not enabled automatically in new clones.
