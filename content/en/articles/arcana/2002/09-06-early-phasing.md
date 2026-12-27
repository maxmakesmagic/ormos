---
id: c81dv9hs
kind: article
lang: en
path: /en/articles/arcana/2002/09-06-early-phasing
title: Early phasing
published: '2002-09-06'
column_slug: arcana
column: Arcana
authors:
- slug: magic-arcana
  name: Magic Arcana
detected_lang: en
metadata_evidence:
  title:
    page_key: wizards.com/default.asp?x=mtgcom/arcana/178
    lang_detected: en
    capture_id: 1862767
    url: http://www.wizards.com/default.asp?x=mtgcom/arcana/178
    captured_at: '2008-05-03 18:56:36+00'
    rule: html.title
  published:
    page_key: wizards.com/default.asp?x=mtgcom/arcana/178
    lang_detected: en
    capture_id: 1862767
    url: http://www.wizards.com/default.asp?x=mtgcom/arcana/178
    captured_at: '2008-05-03 18:56:36+00'
    rule: classic.byline_date
  authors:
    page_key: wizards.com/default.asp?x=mtgcom/arcana/178
    lang_detected: en
    capture_id: 1862767
    url: http://www.wizards.com/default.asp?x=mtgcom/arcana/178
    captured_at: '2008-05-03 18:56:36+00'
    rule: classic.byline
  column:
    page_key: wizards.com/default.asp?x=mtgcom/arcana/178
    lang_detected: en
    capture_id: 1862767
    url: http://www.wizards.com/default.asp?x=mtgcom/arcana/178
    captured_at: '2008-05-03 18:56:36+00'
    rule: classic.column_marker
    registry_match: registry.explicit
  duplicate_sources:
  - r0j0kjx8
sources:
- document_id: c81dv9hs
  url: http://www.wizards.com/default.asp?x=mtgcom/arcana/178
  page_key: wizards.com/default.asp?x=mtgcom/arcana/178
  lang: en
  template: classic_asp
  captured_at: '2008-05-03 18:56:36+00'
  capture_id: 1862767
  wayback_url: https://web.archive.org/web/20080503185636id_/http://www.wizards.com/default.asp?x=mtgcom/arcana/178
- document_id: r0j0kjx8
  url: https://magic.wizards.com/en/articles/archive/early-phasing-2002-09-06
  page_key: magic.wizards.com/en/articles/archive/early-phasing-2002-09-06
  lang: en
  template: drupal
  captured_at: '2022-07-04 12:07:20+00'
  capture_id: 304926
  wayback_url: https://web.archive.org/web/20220704120720id_/https://magic.wizards.com/en/articles/archive/early-phasing-2002-09-06
  sha256: db3dc96440f2fe91a974ce91ea68710e4b177b5a61797e336b4bd3026d4daa1f
source_selection: Kept the illustrated capture and recorded both sources.
archive_source:
  document_id: c81dv9hs
  capture_id: 1862767
  url: http://www.wizards.com/default.asp?x=mtgcom/arcana/178
  wayback_url: https://web.archive.org/web/20080503185636id_/http://www.wizards.com/default.asp?x=mtgcom/arcana/178
  captured_at: '2008-05-03 18:56:36+00'
  template: classic_asp
  sha256: cd8f4f1596d1421baf3254f55f37738563791471e59bb592de2f60ec9010404f
render_recovery:
- code: legacy_card_link
  element: a
  target: javascript:autoCardWindow('Tawnos[s_Coffin')
  reason: The archived link uses the old Wizards card popup. The preview kept the
    card text.
  labels:
  - Tawnos's Coffin
  occurrences: 2
---
* * *

I never realized phasing was so popular in the early days of **Magic**.

<figure class="card-frame"><a><img alt="Tawnos's Coffin" src="https://i.ormos.uk/9d/25/9d25ebe7410e8ab64b7781fca8ebad9f416868d6f93bfa4b00144def7ab6c49d.jpg"></a></figure>

Just like [Oubliette](/en/articles/arcana/2002/08-09-old-cards-new-words) before it, *Antiquities'* Tawnos's Coffin was created as a way to remove a creature from the game temporarily. The creature could let out of the coffin at which point it would return to play in tact, complete with counters, enchantments, and so on.

Modern rules state that a creature that is removed from the game has no memory of ever being in play… so how does the Coffin handle such interactions under *Sixth Edition* rules? With phasing.

The Oracle wording reads:

> You may choose not to untap Tawnos's Coffin during your untap step.  
> ![3 Mana](https://i.ormos.uk/7f/5d/7f5d2f1e55eaa9d19a9a23027b63bfbb5b39dbf8642160dda1a477a03df23a6a.gif), ![Tap](https://i.ormos.uk/bb/31/bb31ab0400c6bc497a5dfa0b4f8a1ccfb035016915dd04c1d5289fbc423245e5.gif): Target creature phases out. It can't phase in as long as Tawnos's Coffin remains tapped. When Tawnos's Coffin leaves play or becomes untapped, the creature phases in tapped.

Phasing moves a creature to another zone (called the "phase zone") which behaves differently than the "removed-from-play" zone. Phased creatures remember all their characteristics and come back into play as if they never left.