"""Check the video index and transcript templates."""

import json
from pathlib import Path

import pytest

from ormos.build import ArchiveBuilder
from ormos.content import Document
from ormos.paths import site_file, write_new
from ormos.site import Site
from ormos.videos import Video, VideoLibrary, VideoTranscript


def test_video_templates_keep_search_and_transcript_links(tmp_path: Path) -> None:
    """Render the video index, caption track, transcript, and sidecar links."""
    site = Site(tmp_path)
    site.add_document(
        Document.read(
            {
                "id": "coverage",
                "kind": "article",
                "title": "Coverage & notes",
                "path": "/en/articles/coverage",
            }
        )
    )
    video = Video(
        url=f"https://media.ormos.uk/00/00/{'0' * 64}.mp4",
        title='Video "test"',
        article_ids=("coverage",),
        filenames=("archive.mp4",),
        duration_seconds=75,
        alternate=True,
        event="Pro Tour Charleston (2006)",
        segment="Day 1 wrap-up",
    )
    captions = (
        b"WEBVTT\n\n00:00:01.500 --> 00:00:04.000\n<v Alice>Cards &amp; notes</v>\n"
    )
    transcript = VideoTranscript(
        locale="en-US",
        audio_duration_seconds=60,
        text="Cards & notes\n",
        text_key="test.txt",
        captions_key="test.vtt",
        captions=captions,
    )
    VideoLibrary((video,), {video.url: transcript}).write(site)

    index = site_file(tmp_path, "/videos").read_text(encoding="utf-8")
    assert '<th scope="col">Event or series</th>' in index
    assert "<td>Pro Tour Charleston (2006)</td>" in index
    assert "Pro Tour Charleston (2006) Video &quot;test&quot; archive.mp4" in index
    assert (
        'aria-label="Pro Tour Charleston (2006) · Day 1 wrap-up">Day 1 wrap-up</a>'
        in index
    )
    assert '<time datetime="PT75S">1:15</time>' in index
    assert "Alternate encoding" in index

    page = site_file(tmp_path, video.path).read_text(encoding="utf-8")
    assert "<h1>Pro Tour Charleston (2006) · Day 1 wrap-up</h1>" in page
    assert '<script type="module" src="/assets/videos.js"></script>' in page
    assert 'src="/video-transcripts/test.vtt" srclang="en-US" label="English"' in page
    assert '<a href="/video-transcripts/test.vtt" download="">' in page
    assert '<a href="#t=1.500" data-video-seek="" aria-label="Seek to 0:01">' in page
    assert "<p>Cards &amp; notes</p>" in page
    assert "The archived audio ends at 1:00 of this 1:15 video." in page
    assert 'href="/en/articles/coverage" data-video-article=""' in page
    assert (tmp_path / "video-transcripts/test.vtt").read_bytes() == captions


def test_video_links_and_playback(tmp_path: Path) -> None:
    """Use the catalog for viewing and the original MP4 for downloads."""
    data, source, output = tmp_path / "data", tmp_path / "source", tmp_path / "site"
    old = "http://www.wizards.com/sideboard/JSS99/Artists.MPG"
    replay = "https://web.archive.org/web/20000620180500/" + old
    path = f"/videos/{'1' * 64}"
    original = f"https://media.ormos.uk/11/11/{'1' * 64}.mp4"
    playback = f"https://media.ormos.uk/22/22/{'2' * 64}.mp4"
    video = {
        "url": original,
        "playback_url": playback,
        "title": "Artists",
        "article_ids": ["overview", "report"],
        "filenames": ["Artists.MPG"],
        "duration_seconds": 22,
        "alternate": False,
    }
    write_new(data / "videos.json", json.dumps({"version": 1, "videos": [video]}))
    write_new(
        data / "media-urls.jsonl",
        json.dumps({"original_url": old, "target_url": original, "kind": "media"}),
    )
    for name, body in {
        "overview": f"[**Artists**]({replay}) [*DOWNLOAD* now!]({old}) [Start]({old}#t=4)",
        "report": f'[View]({original}) <a href="{original}" download>File</a>',
        "other": f"[Copy]({old})",
    }.items():
        write_new(
            source / f"content/{name}.md",
            f"---\nid: {name}\npath: /en/{name}\nkind: article\ntitle: {name}\n---\n{body}\n",
        )
    ArchiveBuilder(source, data, output, 1).build()
    overview = site_file(output, "/en/overview").read_text()
    assert f'href="{path}"><strong>Artists</strong></a>' in overview
    assert f'href="{original}"><em>DOWNLOAD</em> now!</a>' in overview
    assert f'href="{original}#t=4">Start</a>' in overview
    report = site_file(output, "/en/report").read_text()
    assert f'href="{path}">View</a>' in report
    assert f'href="{original}" download="">File</a>' in report
    assert f'href="{original}">Copy</a>' in site_file(output, "/en/other").read_text()
    page = site_file(output, path).read_text()
    assert f'<video class="video-player" src="{playback}"' in page
    assert f'href="{original}">Download MP4</a>' in page
    for name in ("overview", "report"):
        assert f'href="/en/{name}" data-video-article=""' in page


def test_invalid_video_playback_url() -> None:
    """Only accept content-addressed MP4s on the media host."""
    with pytest.raises(ValueError, match="Invalid video playback URL"):
        Video.from_record(
            {
                "url": f"https://media.ormos.uk/11/11/{'1' * 64}.mp4",
                "title": "Artists",
                "playback_url": "https://media.ormos.uk/video.mp4",
            }
        )


@pytest.mark.parametrize("status", ["unavailable", "no_speech"])
def test_video_without_transcript(tmp_path: Path, status: str) -> None:
    """Keep a measured audio duration without guessing a language or captions."""
    row = {
        "locale": None,
        "audio_duration_seconds": 7.5,
        "status": status,
        "text_sha256": None,
        "vtt_sha256": None,
    }
    transcript = VideoTranscript.from_record(
        tmp_path, row, url="clip", media_stem="clip"
    )
    assert not transcript.text and not transcript.locale
    for change in (
        {"status": "transcribed"},
        {"vtt_sha256": "f" * 64},
        {"audio_duration_seconds": 0},
    ):
        with pytest.raises(ValueError):
            VideoTranscript.from_record(
                tmp_path, row | change, url="clip", media_stem="clip"
            )
