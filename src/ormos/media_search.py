"""Collect podcast and video transcripts for archive search."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from .podcasts import PodcastLibrary
    from .videos import VideoLibrary, VideoTranscript


@dataclass(frozen=True, slots=True)
class MediaSearchRecord:
    """A canonical media page and its verified transcript."""

    url: str
    title: str
    kind: Literal["podcast", "video"]
    language: str
    content: str
    published: str = ""
    event: str = ""

    @classmethod
    def from_transcript(
        cls,
        url: str,
        title: str,
        kind: Literal["podcast", "video"],
        transcript: VideoTranscript,
        *,
        published: str = "",
        event: str = "",
    ) -> MediaSearchRecord:
        """Use the primary language subtag from the transcript locale."""
        language = transcript.locale.partition("-")[0].lower()
        if not re.fullmatch(r"[a-z]{2,3}", language):
            raise ValueError(f"Invalid transcript language: {transcript.locale}")
        return cls(
            url, title, kind, language, transcript.text.strip(), published, event
        )

    @property
    def search_filters(self) -> dict[str, dict[str, str]]:
        """Return the filter values and display labels for this transcript."""
        if self.kind == "podcast":
            year = self.published[:4]
            return {"year": {year or "undated": year or "Undated"}}
        return {"event": {self.event or "unknown": self.event or "Unknown event"}}


def media_search_records(
    videos: VideoLibrary, podcasts: PodcastLibrary
) -> tuple[MediaSearchRecord, ...]:
    """Collect media with searchable transcript text in a deterministic order."""
    records = [
        MediaSearchRecord.from_transcript(
            video.path, video.display_title, "video", transcript, event=video.event
        )
        for video in videos.videos
        if (transcript := videos.transcripts.get(video.url)) and transcript.text.strip()
    ]
    records.extend(
        MediaSearchRecord.from_transcript(
            episode.path,
            episode.title,
            "podcast",
            episode.transcript,
            published=episode.date,
        )
        for episode in podcasts.episodes
        if episode.transcript.text.strip()
    )
    return tuple(sorted(records, key=lambda record: (record.language, record.url)))
