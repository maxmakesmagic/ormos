"""Exercise author biographies in a small archive."""

import json
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.paths import site_file, write_new
from ormos.profiles import read_author_profiles


def test_author_profiles(tmp_path: Path) -> None:
    """Share the dated bio across languages and keep the article's credit."""
    source = tmp_path / "source"
    data = tmp_path / "data"
    output = tmp_path / "site"
    write_new(
        source / "content" / "story.md",
        """---
id: story
kind: article
lang: en
path: /en/articles/story
title: Story
authors:
- slug: writer
  name: Current Name
  byline: Original Name
- slug: other
  name: Another Writer
---
""",
    )
    write_new(
        data / "author-profiles.jsonl",
        json.dumps(
            {
                "slug": "writer",
                "bio": "R&D <designer>",
                "lang": "de",
                "date": "2013-04-29",
                "source": "/en/articles/story",
                "also_credited_as": ["Original Name", "A & B"],
            }
        ),
    )
    ArchiveBuilder(source, data, output, 1).build()
    article = site_file(output, "/en/articles/story").read_text(encoding="utf-8")
    assert '<a href="/en/authors/writer">Original Name</a>' in article
    for scope in ("", "/en"):
        page = site_file(output, f"{scope}/authors/writer").read_text(encoding="utf-8")
        assert "<h1>Current Name</h1>" in page
        assert '<blockquote lang="de" cite="/en/articles/story">' in page
        assert page.index("R&amp;D &lt;designer&gt;") < page.index("<table")
        assert '<a href="/en/articles/story">Wizards of the Coast, 2013</a>' in page
        assert "Also credited as Original Name and A &amp; B." in page
        other = site_file(output, f"{scope}/authors/other").read_text(encoding="utf-8")
        assert "author-profile" not in other
        assert "Also credited as" not in other


def test_reject_duplicate_author_profiles(tmp_path: Path) -> None:
    """An author has only one blurb across the archive."""
    record = json.dumps(
        {
            "slug": "writer",
            "bio": "Designer",
            "date": "2013-04-29",
            "source": "https://magic.wizards.com/en/news/archive?author=example",
        }
    )
    write_new(tmp_path / "author-profiles.jsonl", f"{record}\n{record}\n")
    with pytest.raises(ValueError, match="Duplicate author profile for writer"):
        read_author_profiles(tmp_path)
