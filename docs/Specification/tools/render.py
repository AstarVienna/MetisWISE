#!/usr/bin/env python3
"""Render the Markdown document with the METIS print and screen stylesheet."""

from html import escape
from pathlib import Path
import re
import sys

try:
    import markdown
except ImportError:
    sys.exit("Install the renderer dependency: python3 -m pip install -r tools/requirements.txt")

ROOT = Path(__file__).resolve().parent.parent


def render(text):
    # Match the document's two-space list indentation.
    html = markdown.markdown(text, extensions=["tables", "fenced_code", "toc"],
                             tab_length=2)
    # Give requirement records a shared layout without styling other tables.
    html = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*<th>R_ARC_\d+</th>)',
                  '<table class="requirement">', html)
    html = re.sub(r'<table>(?=\s*<thead>\s*<tr>\s*<th>Requirement\(s\)</th>)',
                  '<table class="verification-matrix">', html)
    # Both Markdown source files are combined into this standalone document.
    html = re.sub(r'href="METIS_AIT_Archive_Specification\.md(?:#([^" ]+))?"',
                  lambda m: f'href="#{m[1] or "document-title"}"', html)
    return html


def main():
    source = (ROOT / "METIS_AIT_Archive_Specification.md").read_text()
    title = re.search(r"^# (.+)$", source, re.M).group(1)
    # The cover uses the existing Markdown metadata and approval tables.
    # There is no second metadata file to keep in sync.
    front, approvals_and_body = source.split("## Signature and approval\n", 1)
    approvals, body = approvals_and_body.split("## Revision history\n", 1)
    metadata = re.search(r"^\| Document field.*?(?=\n\n|\Z)", front, re.M | re.S).group()
    fields = dict(re.findall(r"^\| ([^|]+?) \| ([^|]*?) \|$", metadata, re.M))
    document_number = fields.get("Document number", "")
    issue = fields.get("Issue", "")
    date = fields.get("Issue date", "")
    css = (ROOT / "assets/metis.css").read_text()
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <style>{css}</style>
</head>
<body>
  <header class="running-header" aria-hidden="true">
    <span>{escape(title)}</span><span>{escape(document_number)}</span>
    <span>{escape(issue)}</span><span>{escape(date)}</span>
  </header>
  <main>
    <section class="cover" aria-labelledby="document-title">
      <img class="cover-logo" src="assets/metis-logo.png" alt="METIS">
      <div class="cover-title">
        <h1 id="document-title">{escape(title)}</h1>
        <div class="cover-metadata">{render(metadata)}</div>
      </div>
      <div class="approvals"><h2 id="signature-and-approval">Signature and approval</h2>
        {render(approvals)}
      </div>
    </section>
    <article class="document-body">
      {render('## Revision history' + chr(10) + body)}
    </article>
  </main>
  <footer class="running-footer" aria-hidden="true">
    <span>{escape(document_number)}</span>
    <img src="assets/metis-mark.png" alt="">
  </footer>
</body>
</html>
'''
    output = ROOT / "METIS_AIT_Archive_Specification.html"
    output.write_text(html)
    print(f"Created {output}")


if __name__ == "__main__":
    main()
