"""Read author biographies and their sources from the archive."""

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .paths import component, read_json_lines, route


@dataclass(frozen=True, slots=True)
class AuthorProfile:
    """A historical credit with a dated biography from Wizards."""

    bio: str
    source: str
    date: date
    lang: str = "en"
    also_credited_as: tuple[str, ...] = ()


def read_author_profiles(data: Path) -> dict[str, AuthorProfile]:
    """Load one blurb per profile, independent of the article language."""
    path = data / "author-profiles.jsonl"
    profiles: dict[str, AuthorProfile] = {}
    if not path.is_file():
        return profiles

    for row in read_json_lines(path):
        slug = component(row["slug"])
        if slug in profiles:
            raise ValueError(f"Duplicate author profile for {slug}")
        source = row["source"]
        if not source.startswith(
            ("https://magic.wizards.com/", "https://web.archive.org/")
        ):
            source = route(source)
        aliases = row.get("also_credited_as", [])
        if not isinstance(aliases, list) or not all(
            isinstance(name, str) and name.strip() for name in aliases
        ):
            raise ValueError(f"Invalid byline names for {slug}")
        profiles[slug] = AuthorProfile(
            bio=row["bio"],
            source=source,
            date=date.fromisoformat(row["date"]),
            lang=row.get("lang", "en"),
            also_credited_as=tuple(aliases),
        )
    return profiles
