#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Marco Merlin
# Part of the Claws of the Harpy build tooling; see LICENSE-CODE.

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path


REQUIRED_PACKAGES = [
    "markdown",
    "beautifulsoup4",
    "weasyprint",
    "ebooklib",
]

DEFAULT_TITLE = "Claws Of The Harpy"
DEFAULT_AUTHOR = "Marco Merlin"

CHAPTER_SEQUENCE = [
    "00_intro.md",
    "01_ouroboros.md",
    "02_harpy.md",
    "03_preprint.md",
    "04_claws.md",
    "05_side_channel.md",
    "06_justine.md",
    "07_full_throttle.md",
    "08_recipe.md",
    "09_eleven.md",
]

TRIMMED_EXCLUDE = {
    "00_intro.md",
    "10_note.md",
}

FOOTNOTE_HEADING = re.compile(r"^\s*\*\*Footnotes?:?\*\*\s*$", re.IGNORECASE)
FOOTNOTE_DEFINITION_START = re.compile(r"^\s*\[\^[^\]]+\](?::|\s|$)")
FOOTNOTE_REFERENCE = re.compile(r"\[\^[^\]]+\]")


def ensure_dependencies() -> None:
    missing = []
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package if package != "beautifulsoup4" else "bs4")
        except ImportError:
            missing.append(package)

    if missing:
        print(f"Installing missing Python dependencies: {', '.join(missing)}")
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--break-system-packages", *missing],
            check=True,
        )


ensure_dependencies()

import markdown as md
from ebooklib import epub
from weasyprint import HTML


HTML_CSS = """
@page {
  size: 5in 7in;
  margin: 0.45in 0.5in 0.55in;
}

body {
  font-family: Georgia, "Times New Roman", serif;
  line-height: 1.7;
  color: #1f1f1f;
  max-width: 42rem;
  margin: 0 auto;
  padding: 0 0.2rem;
}

.cover {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  page-break-after: always;
  position: relative;
  overflow: hidden;
  border: 1px solid #d4d4d8;
  background: linear-gradient(180deg, #fdf8f3 0%, #f3e8d8 100%);
  padding: 2rem;
  margin: 0 0 2rem 0;
}

.cover::before,
.cover::after {
  content: "";
  position: absolute;
  inset: 1rem 1.2rem;
  border: 1px solid rgba(17, 24, 39, 0.18);
  pointer-events: none;
}

.cover::after {
  inset: 2.1rem 2.2rem;
  border-style: dashed;
  border-color: rgba(17, 24, 39, 0.14);
}

.cover-inner {
  position: relative;
  z-index: 1;
  max-width: 26rem;
}

.cover-art {
  max-width: 14rem;
  max-height: 14rem;
  width: auto;
  height: auto;
  margin: 0 auto 1.4rem auto;
  opacity: 0.9;
  display: block;
}

.cover-kicker {
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 1.05rem;
  letter-spacing: 0.08em;
  color: #6b7280;
  margin-top: 1rem;
  margin-bottom: 0;
}

.cover h1 {
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 2.5rem;
  line-height: 1.08;
  letter-spacing: -0.04em;
  margin: 0;
  color: #111827;
}

.cover-author {
  margin-top: 1.5rem;
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 1rem;
  color: #374151;
  font-weight: 600;
}

.commit-ref {
  margin-top: 1.5rem;
  font-size: 0.85rem;
  color: #6b7280;
  font-family: "Monaco", "Courier New", monospace;
}

.commit-ref a {
  color: #6b7280;
  text-decoration: none;
  border-bottom: 1px dotted #d1d5db;
}

.commit-ref a:hover {
  color: #374151;
  border-bottom-color: #9ca3af;
}

.cover-license {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 1.6rem;
  z-index: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 0.75rem;
  letter-spacing: 0.04em;
  color: #6b7280;
}

.license-logo {
  width: 1.7rem;
  height: 1.7rem;
  fill: currentColor;
  flex: none;
}

h1, h2, h3, h4 {
  font-family: "Segoe UI", Tahoma, sans-serif;
  line-height: 1.2;
  color: #111827;
  margin-top: 2rem;
  margin-bottom: 0.75rem;
}

.toc {
  page-break-after: always;
  margin: 2rem 0 3rem;
  padding: 1.25rem 1.5rem;
  border: 1px solid #e5e7eb;
  background: #f9fafb;
}

.toc h2 {
  margin-top: 0;
  margin-bottom: 1rem;
  font-size: 1.8rem;
}

.toc ul {
  list-style: none;
  padding-left: 0;
}

.toc li {
  margin: 0.5rem 0;
}

.toc a {
  color: #111827;
  text-decoration: none;
}

.license-page {
  page-break-after: always;
  break-after: page;
}

.license-page h1 {
  margin-top: 0;
}

.license-page h2 {
  font-size: 1.2rem;
  margin-top: 0.5rem;
}

.license-page p,
.license-page li {
  font-size: 0.82rem;
  line-height: 1.35;
  margin-bottom: 0.35rem;
}

.license-page ul {
  margin-top: 0.35rem;
  margin-bottom: 0.6rem;
}

.license-page a {
  color: #111827;
}

p, li {
  font-size: 1.02rem;
  margin-bottom: 0.8rem;
  text-align: justify;
  hyphens: auto;
}

.chapter {
  page-break-before: always;
  break-before: page;
}

sup {
  font-size: 0.66em;
  line-height: 0;
  vertical-align: 0.3em;
}

blockquote {
  border-left: 4px solid #d1d5db;
  margin: 1rem 0;
  padding-left: 1rem;
  color: #4b5563;
  font-style: italic;
}

pre {
  background: #f3f4f6;
  padding: 1rem;
  overflow-x: auto;
  border-radius: 0.5rem;
}

img {
  max-width: 100%;
  height: auto;
}

hr {
  border: none;
  border-top: 1px solid #e5e7eb;
  margin: 2rem 0;
}

.footnote-ref {
  line-height: 0;
}

.footnote {
  margin-top: 2.5rem;
  padding-top: 1rem;
  border-top: 1px solid #e5e7eb;
  page-break-inside: avoid;
  break-inside: avoid;
  color: #4b5563;
}

.footnote::before {
  content: "Notes";
  display: block;
  margin-bottom: 0.8rem;
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 0.72rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6b7280;
}

.footnote hr {
  display: none;
}

.footnote ol {
  padding-left: 1.2rem;
  margin: 0.75rem 0 0;
}

.footnote li {
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.footnote li p {
  display: inline;
  margin: 0;
}
"""

EPUB_CSS = """
body {
  font-family: Georgia, "Times New Roman", serif;
  line-height: 1.7;
  color: #1f1f1f;
  margin: 1em;
}

.cover {
  text-align: center;
  margin: 2em 0 3em 0;
  padding: 2em 1em;
  background: linear-gradient(180deg, #faf5ef 0%, #f3e8d8 100%);
  border: 1px solid #d4d4d8;
}

.cover h1 {
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 2.5em;
  margin: 0;
  color: #111827;
}

.cover-author {
  margin-top: 1em;
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-weight: 600;
}

.cover-art {
  max-width: 14rem;
  max-height: 14rem;
  width: auto;
  height: auto;
  margin: 0 auto 1.4rem auto;
  opacity: 0.9;
  display: block;
}

.cover-license {
  margin-top: 2em;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5em;
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 0.75em;
  letter-spacing: 0.04em;
  color: #6b7280;
}

.license-logo {
  width: 1.7em;
  height: 1.7em;
  fill: currentColor;
  flex: none;
}

h1, h2, h3, h4 {
  font-family: "Segoe UI", Tahoma, sans-serif;
  color: #111827;
  margin-top: 1.2em;
  margin-bottom: 0.5em;
}

.toc {
  margin: 2em 0 3em;
  padding: 1em 1.2em;
  border: 1px solid #e5e7eb;
  background: #f9fafb;
}

.toc h2 {
  margin-top: 0;
}

.toc ul {
  list-style: none;
  padding-left: 0;
}

.toc a {
  color: #111827;
  text-decoration: none;
}

.license-page h1 {
  margin-top: 0;
}

.license-page h2 {
  font-size: 1.2em;
}

.license-page a {
  color: #111827;
}

blockquote {
  margin-left: 1em;
  padding-left: 0.8em;
  border-left: 3px solid #d1d5db;
  font-style: italic;
}

pre {
  background: #f3f4f6;
  padding: 0.8em;
  white-space: pre-wrap;
}

.footnote-ref {
  font-size: 0.8em;
  vertical-align: super;
}

.footnote {
  margin-top: 2.5em;
  padding-top: 1em;
  border-top: 1px solid #e5e7eb;
  color: #4b5563;
}

.footnote::before {
  content: "Notes";
  display: block;
  margin-bottom: 0.8em;
  font-family: "Segoe UI", Tahoma, sans-serif;
  font-size: 0.72em;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #6b7280;
}

.footnote hr {
  display: none;
}

.footnote ol {
  padding-left: 1.2em;
  margin: 0.75em 0 0;
}

.footnote li {
  margin-bottom: 0.5em;
  font-size: 0.92em;
}

.footnote li p {
  display: inline;
  margin: 0;
}
"""


COVER_SUBTITLE = "a short science fiction novel"
CC_LOGO_SVG = (
    '<svg class="license-logo" width="26" height="26" '
    'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Creative Commons">'
    '<g transform="scale(0.05078125)">'
    '<path d="M245.83 214.87l-33.22 17.28c-9.43-19.58-25.24-19.93-27.46-19.93-22.13 0-33.22 14.61-33.22 43.84 '
    '0 23.57 9.21 43.84 33.22 43.84 14.47 0 24.65-7.09 30.57-21.26l30.55 15.5c-6.17 11.51-25.69 38.98-65.1 '
    '38.98-22.6 0-73.96-10.32-73.96-77.05 0-58.69 43-77.06 72.63-77.06 30.72-.01 52.7 11.95 65.99 35.86zm143.05 '
    '0l-32.78 17.28c-9.5-19.77-25.72-19.93-27.9-19.93-22.14 0-33.22 14.61-33.22 43.84 0 23.55 9.23 43.84 33.22 '
    '43.84 14.45 0 24.65-7.09 30.54-21.26l31 15.5c-2.1 3.75-21.39 38.98-65.09 38.98-22.69 0-73.96-9.87-73.96-77.05 '
    '0-58.67 42.97-77.06 72.63-77.06 30.71-.01 52.58 11.95 65.56 35.86zM247.56 8.05C104.74 8.05 0 123.11 0 256.05c0 '
    '138.49 113.6 248 247.56 248 129.82 0 248.44-100.87 248.44-248 0-137.87-106.62-248-248.44-248zm-1.59 '
    '455.4C119.88 463.45 30.9 363.78 30.9 254.07 30.9 141.15 121.13 41.68 245.97 41.68c120.51 0 216.64 96.22 '
    '216.64 213.35 0 109.73-95.8 209.42-216.64 208.42z"/></g></svg>'
)

LICENSE_YEAR = str(datetime.date.today().year)
CC_LICENSE_URL = "https://creativecommons.org/licenses/by-nc/4.0/"
CC_LICENSE_NAME = "Creative Commons Attribution-NonCommercial 4.0 International License"
CC_LICENSE_FREEDOMS = [
    "Share. Copy and redistribute the material in any medium or format.",
    "Adapt. Remix, transform, and build upon the material.",
]
CC_LICENSE_CONDITIONS = [
    "Attribution. You must give appropriate credit, provide a link to the license, and indicate if changes were made.",
    "Noncommercial. You may not use the material for commercial purposes.",
    "No additional restrictions. You may not apply legal terms or technological measures that legally restrict others from doing anything the license permits.",
]


def render_cc_license_html() -> str:
    return (
        '<div class="cover-license">'
        + CC_LOGO_SVG
        + '<span>Text: CC BY-NC 4.0</span>'
        + '</div>'
    )


def render_license_page_html(author: str = DEFAULT_AUTHOR, year: str = LICENSE_YEAR) -> str:
    freedoms = "".join(f"<li>{item}</li>" for item in CC_LICENSE_FREEDOMS)
    conditions = "".join(f"<li>{item}</li>" for item in CC_LICENSE_CONDITIONS)
    return f"""
    <section class="license-page">
      <h1>License</h1>
      <h2>Creative Commons License</h2>
      <p>Copyright &copy; {author}, {year}.</p>
      <p>The original text of this work is licensed under a
        <a rel="license" href="{CC_LICENSE_URL}">{CC_LICENSE_NAME}</a>.
      </p>
      <p>The cover artwork is excluded from this license and is not
        licensed under CC BY-NC 4.0.</p>
      <p>You are free to:</p>
      <ul>{freedoms}</ul>
      <p>Under the following terms:</p>
      <ul>{conditions}</ul>
    </section>
    """


def render_epub_license_page(author: str = DEFAULT_AUTHOR, year: str = LICENSE_YEAR) -> str:
    freedoms = "".join(f"<li>{item}</li>" for item in CC_LICENSE_FREEDOMS)
    conditions = "".join(f"<li>{item}</li>" for item in CC_LICENSE_CONDITIONS)
    return (
        "<html xmlns='http://www.w3.org/1999/xhtml' xml:lang='en'>"
        "<head><title>License</title><link rel='stylesheet' href='style.css' type='text/css'/></head>"
        "<body><section class='license-page'>"
        "<h1>License</h1>"
        "<h2>Creative Commons License</h2>"
        f"<p>Copyright &copy; {author}, {year}.</p>"
        f"<p>The original text of this work is licensed under a <a rel='license' href='{CC_LICENSE_URL}'>{CC_LICENSE_NAME}</a>.</p>"
        "<p>The cover artwork is excluded from this license and is not licensed under CC BY-NC 4.0.</p>"
        "<p>You are free to:</p>"
        f"<ul>{freedoms}</ul>"
        "<p>Under the following terms:</p>"
        f"<ul>{conditions}</ul>"
        "</section></body></html>"
    )


def render_cover_markdown(title: str, author: str, subtitle: str = "") -> str:
    """Generate a markdown representation of a cover page."""
    spacing = "\n" * 12
    parts = [spacing, f"# {title}", spacing]
    if subtitle:
        parts.append(f"*{subtitle}*")
        parts.append(spacing)
    parts.append(f"**by {author}**")
    parts.append(spacing)
    return "\n".join(parts)


def get_git_info() -> dict[str, str]:
    """Retrieve GitHub repository URL and commit hash."""
    try:
        repo_url = subprocess.run(
            ["git", "config", "--get", "remote.origin.url"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        
        commit_hash = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        
        return {"repo_url": repo_url, "commit": commit_hash}
    except (subprocess.CalledProcessError, FileNotFoundError):
        return {"repo_url": "", "commit": ""}


def collect_markdown_files(book_dir: Path) -> list[Path]:
    ordered = [book_dir / name for name in CHAPTER_SEQUENCE if (book_dir / name).exists()]
    remaining = sorted(
        path for path in book_dir.glob("*.md") if path.name not in CHAPTER_SEQUENCE
    )
    files = ordered + remaining
    if not files:
        raise FileNotFoundError(f"No markdown files were found in {book_dir}")
    return files


def title_from_markdown(text: str, fallback: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return fallback


def has_atx_heading(text: str) -> bool:
    return any(line.strip().startswith("# ") for line in text.splitlines())


def slugify_title(title: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return value or "chapter"


def normalize_footnote_definitions(text: str) -> str:
    pattern = re.compile(r"(?m)^(?P<indent>\s*)\[\^(?P<id>[^\]]+)\]\s+(?P<body>.+)$")

    def repl(match: re.Match[str]) -> str:
        indent = match.group("indent")
        footnote_id = match.group("id")
        body = match.group("body")
        return f"{indent}[^{footnote_id}]: {body}"

    return pattern.sub(repl, text)


def get_chapter_metadata(files: list[Path]) -> list[dict[str, str | int]]:
    metadata: list[dict[str, str | int]] = []
    for index, path in enumerate(files, start=1):
        text = path.read_text(encoding="utf-8").strip()
        title = title_from_markdown(text, path.stem)
        metadata.append({"index": index, "title": title, "slug": slugify_title(title), "path": str(path)})
    return metadata


def build_combined_markdown(files: list[Path]) -> str:
    chapters: list[str] = []
    for index, path in enumerate(files, start=1):
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            continue
        text = normalize_footnote_definitions(text)
        title = title_from_markdown(text, path.stem)
        if not has_atx_heading(text):
            text = f"# {title}\n\n{text}"
        lines = text.splitlines()
        first_heading = lines[0].strip()
        if first_heading.startswith("#"):
            lines[0] = f"{first_heading} {{#chapter-{index}}}"
            text = "\n".join(lines)
        chapters.append(text)
    return "\n\n---\n\n".join(chapters)


def strip_footnotes(text: str) -> str:
    """Drop footnote definitions and inline references from a chapter."""
    lines = text.splitlines()
    cut = len(lines)
    for index, line in enumerate(lines):
        if FOOTNOTE_HEADING.match(line) or FOOTNOTE_DEFINITION_START.match(line):
            cut = index
            break

    body = "\n".join(lines[:cut])
    body = FOOTNOTE_REFERENCE.sub("", body)
    body = "\n".join(line.rstrip() for line in body.splitlines())
    body = re.sub(r"\n{3,}", "\n\n", body)
    body = re.sub(r"\n\s*-{3,}\s*$", "", body)
    return body.strip()


def build_trimmed_markdown(files: list[Path]) -> str:
    """Build a story-only markdown: no intro, no author's note, no footnotes."""
    chapters: list[str] = []
    for path in files:
        if path.name in TRIMMED_EXCLUDE:
            continue
        text = strip_footnotes(path.read_text(encoding="utf-8").strip())
        if text:
            chapters.append(text)
    return "\n\n---\n\n".join(chapters)


def render_toc_html(chapters: list[dict[str, str | int]]) -> str:
    items = "".join(
        f'<li><a href="#chapter-{chapter["index"]}">{chapter["title"]}</a></li>'
        for chapter in chapters
    )
    return f"""
    <section class="toc">
      <h2>Table of Contents</h2>
      <ul>{items}</ul>
    </section>
    """


def render_cover_html(title: str, author: str, repo_url: str = "", commit: str = "", image_src: str = "") -> str:
    commit_display = ""
    if commit:
        if repo_url and "github.com" in repo_url:
            github_url = repo_url.replace(".git", "")
            commit_short = commit[:7]
            commit_display = f'<div class="commit-ref"><a href="{github_url}/tree/{commit}" title="{commit}">Built from commit {commit_short}</a></div>'
        else:
            commit_display = f'<div class="commit-ref">Built from commit {commit[:7]}</div>'

    if image_src:
        cover_art = f'<img class="cover-art" src="{image_src}" alt="Book Cover" />'
    else:
        cover_art = """<svg class="cover-art" viewBox="0 0 220 220" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <circle cx="110" cy="110" r="84" fill="none" stroke="#47362a" stroke-width="1.2" opacity="0.7"/>
          <path d="M58 120c0-33 22-56 52-56 25 0 42 16 42 40 0 26-22 41-56 41-28 0-49-14-49-35 0-17 11-31 30-31 12 0 22 7 22 17 0 10-8 17-18 17-8 0-13-4-13-11"
                fill="none" stroke="#47362a" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M137 94c23 0 41 16 41 39 0 22-18 38-41 38-19 0-33-10-33-24 0-16 14-26 29-26 11 0 22 5 22 17 0 8-7 15-15 15-7 0-12-4-12-10"
                fill="none" stroke="#47362a" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="78" cy="104" r="6" fill="#47362a" opacity="0.7"/>
          <circle cx="145" cy="117" r="6" fill="#47362a" opacity="0.7"/>
          <path d="M82 150c15 12 31 18 52 18 20 0 38-6 52-18" fill="none" stroke="#47362a" stroke-width="1.4" stroke-linecap="round" opacity="0.7"/>
        </svg>"""

    return f"""
    <section class="cover">
      <div class="cover-inner">
        {cover_art}
        <h1>{title}</h1>
        <div class="cover-kicker">{COVER_SUBTITLE}</div>
        <div class="cover-author">by {author}</div>
        {commit_display}
      </div>
      {render_cc_license_html()}
    </section>
    """


def render_chapter_html(chapter_markdown: str, chapter_index: int) -> str:
    text = normalize_footnote_definitions(chapter_markdown).strip()
    title = title_from_markdown(text, f"chapter-{chapter_index}")
    if not has_atx_heading(text):
        text = f"# {title}\n\n{text}"
    lines = text.splitlines()
    if lines and lines[0].strip().startswith("#"):
        lines[0] = f"{lines[0].strip()} {{#chapter-{chapter_index}}}"
        text = "\n".join(lines)

    body_html = md.markdown(
        text,
        extensions=[
            "extra",
            "sane_lists",
            "tables",
            "fenced_code",
            "footnotes",
            "toc",
            "attr_list",
            "md_in_html",
        ],
    )
    return f'<article class="chapter" id="chapter-{chapter_index}">{body_html}</article>'


def render_html(markdown_text: str, title: str, author: str, chapters: list[dict[str, str | int]], files: list[Path] | None = None, repo_url: str = "", commit: str = "", image_src: str = "") -> str:
    if files is not None:
        content_html = "".join(
            render_chapter_html(path.read_text(encoding="utf-8"), index)
            for index, path in enumerate(files, start=1)
        )
    else:
        content_html = md.markdown(
            markdown_text,
            extensions=[
                "extra",
                "sane_lists",
                "tables",
                "fenced_code",
                "footnotes",
                "toc",
                "attr_list",
                "md_in_html",
            ],
        )
    
    metadata_comments = ""
    if repo_url or commit:
        metadata_comments = "<!-- Generated from GitHub repository -->\n  "
        if repo_url:
            metadata_comments += f'<!-- Repository: {repo_url} -->\n  '
        if commit:
            metadata_comments += f'<!-- Commit: {commit} -->\n  '
    
    return f"""<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  {metadata_comments}<title>{title}</title>
  <style>{HTML_CSS}</style>
</head>
<body>
  {render_cover_html(title, author, repo_url, commit, image_src)}
  {render_license_page_html(author)}
  {render_toc_html(chapters)}
  <main>{content_html}</main>
</body>
</html>
"""


def write_html_output(markdown_text: str, output_path: Path, title: str, author: str, chapters: list[dict[str, str | int]], files: list[Path] | None = None, repo_url: str = "", commit: str = "", image_src: str = "") -> None:
    output_path.write_text(render_html(markdown_text, title, author, chapters, files=files, repo_url=repo_url, commit=commit, image_src=image_src), encoding="utf-8")


def write_pdf_output(html_path: Path, output_path: Path) -> None:
    HTML(filename=str(html_path)).write_pdf(str(output_path))


def convert_epub_to_kindle(epub_path: Path, output_dir: Path) -> list[Path]:
    kindle_formats = []
    for suffix in (".azw3", ".mobi"):
        output_path = output_dir / f"{epub_path.stem}{suffix}"
        try:
            subprocess.run([
                "ebook-convert",
                str(epub_path),
                str(output_path),
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            kindle_formats.append(output_path)
            print(f"Generated: {output_path}")
        except FileNotFoundError:
            print("Skipping Kindle export: ebook-convert is not installed (Calibre is required).")
            break
        except subprocess.CalledProcessError:
            print(f"Skipping Kindle export: conversion to {suffix} failed.")
            break
    return kindle_formats


def render_epub_toc_page(chapters: list[dict[str, str | int]]) -> epub.EpubHtml:
    items = "".join(
        f"<li><a href='chapter_{chapter['index']}.xhtml'>{chapter['title']}</a></li>"
        for chapter in chapters
    )
    page = epub.EpubHtml(title="Table of Contents", file_name="toc.xhtml", lang="en")
    page.content = f"""<html xmlns='http://www.w3.org/1999/xhtml' xml:lang='en'>
    <head><title>Table of Contents</title><link rel='stylesheet' href='style.css' type='text/css'/></head>
    <body><section class='toc'><h2>Table of Contents</h2><ul>{items}</ul></section></body></html>"""
    return page


def render_epub_chapter(chapter_title: str, chapter_markdown: str) -> str:
    body_html = md.markdown(
        chapter_markdown,
        extensions=[
            "extra",
            "sane_lists",
            "tables",
            "fenced_code",
            "footnotes",
            "attr_list",
            "md_in_html",
        ],
    )
    return (
        "<html xmlns='http://www.w3.org/1999/xhtml' xml:lang='en'>"
        "<head><title>{title}</title><link rel='stylesheet' href='style.css' type='text/css'/></head>"
        "<body>{body}</body></html>"
    ).format(title=chapter_title, body=body_html)


def write_epub_output(files: list[Path], output_path: Path, title: str, author: str, repo_url: str = "", commit: str = "", cover_image_path: Path | None = None) -> None:
    book = epub.EpubBook()
    book.set_identifier("harpy-book")
    book.set_title(title)
    book.set_language("en")
    book.add_author(author)
    style = epub.EpubItem(
        uid="style",
        file_name="style.css",
        media_type="text/css",
        content=EPUB_CSS,
    )
    book.add_item(style)

    commit_display = ""
    if commit:
        if repo_url and "github.com" in repo_url:
            github_url = repo_url.replace(".git", "")
            commit_short = commit[:7]
            commit_display = f"<p style='margin-top: 1.5em; font-size: 0.85em; color: #6b7280; font-family: monospace;'><a href='{github_url}/tree/{commit}' style='color: #6b7280; text-decoration: none;'>Built from commit {commit_short}</a></p>"
        else:
            commit_display = f"<p style='margin-top: 1.5em; font-size: 0.85em; color: #6b7280; font-family: monospace;'>Built from commit {commit[:7]}</p>"

    cover_art_html = ""
    if cover_image_path and cover_image_path.exists():
        cover_image_item = epub.EpubImage()
        cover_image_item.file_name = "images/cover.jpeg"
        with open(cover_image_path, "rb") as img:
            cover_image_item.content = img.read()
        book.add_item(cover_image_item)
        cover_art_html = "<img class='cover-art' src='images/cover.jpeg' alt='Book Cover' />"
    else:
        cover_art_html = """<svg class='cover-art' viewBox='0 0 220 220' xmlns='http://www.w3.org/2000/svg' aria-hidden='true'>
          <circle cx='110' cy='110' r='84' fill='none' stroke='#47362a' stroke-width='1.2' opacity='0.7'/>
          <path d='M58 120c0-33 22-56 52-56 25 0 42 16 42 40 0 26-22 41-56 41-28 0-49-14-49-35 0-17 11-31 30-31 12 0 22 7 22 17 0 10-8 17-18 17-8 0-13-4-13-11' fill='none' stroke='#47362a' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'/>
          <path d='M137 94c23 0 41 16 41 39 0 22-18 38-41 38-19 0-33-10-33-24 0-16 14-26 29-26 11 0 22 5 22 17 0 8-7 15-15 15-7 0-12-4-12-10' fill='none' stroke='#47362a' stroke-width='2.1' stroke-linecap='round' stroke-linejoin='round'/>
          <circle cx='78' cy='104' r='6' fill='#47362a' opacity='0.7'/>
          <circle cx='145' cy='117' r='6' fill='#47362a' opacity='0.7'/>
          <path d='M82 150c15 12 31 18 52 18 20 0 38-6 52-18' fill='none' stroke='#47362a' stroke-width='1.4' stroke-linecap='round' opacity='0.7'/>
        </svg>"""

    cover = epub.EpubHtml(title=title, file_name="cover.xhtml", lang="en")
    cover.content = f"""<html xmlns='http://www.w3.org/1999/xhtml' xml:lang='en'>
    <head><title>{title}</title><link rel='stylesheet' href='style.css' type='text/css'/></head>
    <body>
      <section class='cover'>
        <div class='cover-inner'>
          {cover_art_html}
          <h1>{title}</h1>
          <div class='cover-kicker'>{COVER_SUBTITLE}</div>
          <div class='cover-author'>by {author}</div>
          {commit_display}
        </div>
        {render_cc_license_html()}
      </section>
    </body></html>"""
    book.add_item(cover)

    license_page = epub.EpubHtml(title="License", file_name="license.xhtml", lang="en")
    license_page.content = render_epub_license_page(author)
    book.add_item(license_page)

    chapters_meta = get_chapter_metadata(files)
    toc_page = render_epub_toc_page(chapters_meta)
    book.add_item(toc_page)

    chapters: list[epub.EpubHtml] = []
    for index, path in enumerate(files, start=1):
        chapter_markdown = normalize_footnote_definitions(path.read_text(encoding="utf-8").strip())
        chapter_title = title_from_markdown(chapter_markdown, path.stem)
        chapter_html = render_epub_chapter(chapter_title, chapter_markdown)
        chapter = epub.EpubHtml(title=chapter_title, file_name=f"chapter_{index}.xhtml", lang="en")
        chapter.content = chapter_html
        book.add_item(chapter)
        chapters.append(chapter)

    book.toc = tuple([cover, license_page, toc_page, *chapters])
    book.spine = [cover, license_page, toc_page, *chapters]
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    epub.write_epub(str(output_path), book, {})


def main() -> None:
    parser = argparse.ArgumentParser(description="Build an ebook from the markdown chapters in the book folder.")
    parser.add_argument("--book-dir", type=Path, default=Path("book"), help="Directory containing chapter markdown files.")
    parser.add_argument("--output-dir", type=Path, default=Path("dist"), help="Directory to write generated ebook files.")
    parser.add_argument("--title", type=str, default=DEFAULT_TITLE, help="Title for the generated ebook and HTML page.")
    parser.add_argument("--author", type=str, default=DEFAULT_AUTHOR, help="Author displayed on the cover page.")
    parser.add_argument("--kindle", action="store_true", help="Attempt to generate a Kindle-friendly AZW3/MOBI file using Calibre's ebook-convert if available.")
    args = parser.parse_args()

    book_dir = args.book_dir.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    project_root = Path(__file__).resolve().parent
    cover_source = project_root / "cover.jpeg"
    cover_output = output_dir / "cover.jpeg"
    if cover_source.exists():
        cover_output.write_bytes(cover_source.read_bytes())

    git_info = get_git_info()
    
    files = collect_markdown_files(book_dir)
    chapters = get_chapter_metadata(files)
    combined_text = build_combined_markdown(files)

    html_path = output_dir / "harpy.html"
    md_path = output_dir / "harpy.md"
    trimmed_path = output_dir / "harpy_trimmed.md"
    pdf_path = output_dir / "harpy.pdf"
    epub_path = output_dir / "harpy.epub"

    md_path.write_text(
        render_cover_markdown(args.title, args.author, COVER_SUBTITLE) + "\n\n" + combined_text,
        encoding="utf-8",
    )
    trimmed_path.write_text(build_trimmed_markdown(files) + "\n", encoding="utf-8")

    write_html_output(
        combined_text,
        html_path,
        args.title,
        args.author,
        chapters,
        files=files,
        repo_url=git_info.get("repo_url", ""),
        commit=git_info.get("commit", ""),
        image_src="cover.jpeg" if cover_source.exists() else "",
    )
    write_pdf_output(html_path, pdf_path)
    write_epub_output(
        files,
        epub_path,
        args.title,
        args.author,
        repo_url=git_info.get("repo_url", ""),
        commit=git_info.get("commit", ""),
        cover_image_path=cover_source,
    )

    print(f"Generated: {md_path}")
    print(f"Generated: {trimmed_path}")
    print(f"Generated: {html_path}")
    print(f"Generated: {pdf_path}")
    print(f"Generated: {epub_path}")

    if args.kindle:
        convert_epub_to_kindle(epub_path, output_dir)


if __name__ == "__main__":
    main()
