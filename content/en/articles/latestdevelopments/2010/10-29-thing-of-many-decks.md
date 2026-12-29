---
id: nwyp5q19
kind: article
lang: en
path: /en/articles/latestdevelopments/2010/10-29-thing-of-many-decks
title: Thing of Many Decks
published: '2010-10-29'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: tom-lapille-059233bf
  name: Tom LaPille
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    lang_detected: en
    capture_id: 735372
    url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    captured_at: '2021-10-25 08:53:37+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    lang_detected: en
    capture_id: 735372
    url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    captured_at: '2021-10-25 08:53:37+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    lang_detected: en
    capture_id: 735372
    url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    captured_at: '2021-10-25 08:53:37+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    lang_detected: en
    capture_id: 735372
    url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
    captured_at: '2021-10-25 08:53:37+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - zmqvfyec
sources:
- document_id: nwyp5q19
  url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
  page_key: magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
  lang: en
  template: drupal
  captured_at: '2021-10-25 08:53:37+00'
  capture_id: 735372
  wayback_url: https://web.archive.org/web/20211025085337id_/https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
- document_id: nwyp5q19
  url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-29
  page_key: magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-29
  lang: en
  template: drupal
  captured_at: '2021-10-23 21:52:01+00'
  capture_id: 735373
  wayback_url: https://web.archive.org/web/20211023215201id_/https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-29
- document_id: zmqvfyec
  url: http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/114
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/114
  lang: en
  template: aspx
  captured_at: '2013-07-06 16:13:41+00'
  capture_id: 612844
  wayback_url: https://web.archive.org/web/20130706161341id_/http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/114
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: nwyp5q19
  capture_id: 735372
  url: https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
  wayback_url: https://web.archive.org/web/20211025085337id_/https://magic.wizards.com/en/articles/archive/latest-developments/thing-many-decks-2010-10-28
  captured_at: '2021-10-25 08:53:37+00'
  template: drupal
  sha256: 07bb4b82303e07bda6492265d01c3e410697d4ff894f05e40e31632609806ab1
render_recovery:
- code: image_without_source
  element: img
  reason: The preview omitted the image because it had no usable source address.
  occurrences: 1
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 7
---
Making **Magic** is one of the most fun jobs I've had, but it can sometimes be lonely. We spend hours and hours working on cards, trying to sculpt environments and make **Magic** as fun as we can. We often have a good idea what will happen with cards before we make them, but in many ways we work inside an echo chamber. For us, there is a long delay between finishing work on a card set and seeing what the printed cards do in the real world. We love the feedback that we get from the audience, and waiting several months to get it can be frustrating.

As you might expect, some of the most fun we have from watching the real world happens soon after a set releases. When you do things that we expected to happen, we get to feel smart, which is fun. When you do things that we didn't expect to happen, we are surprised, and most of the time it's fun to see what happened. Occasionally you discover something that we didn't expect, and most of the time we're excited to see what you found. Sometimes there's something that we all thought was both strong and cool, and you don't collectively latch onto it, which can be sad. No matter what happens, though, it's fun and instructive for us to watch it.

I can't speak for other developers, but looking through tournament deck lists and results often triggers memories of developing the set in question. Today, I'll take a walk through some recent deck lists and tell some related stories.

First, we'll go to some **Magic Online** Daily Event Standard deck lists.

<section class="archive-deck" data-deck id="cruelajanis_pyromancer_ascension">
<h2>CruelAjani's Pyromancer Ascension</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace%5D+%5BBeleren%5D">Jace Beleren</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (14)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCall%5D+%5Bto%5D+%5BMind%5D">Call to Mind</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForesee%5D">Foresee</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPreordain%5D">Preordain</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSee%5D+%5BBeyond%5D">See Beyond</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (17)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBurst%5D+%5BLightning%5D">Burst Lightning</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDeprive%5D">Deprive</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInto%5D+%5Bthe%5D+%5BRoil%5D">Into the Roil</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BBolt%5D">Lightning Bolt</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyromancer%5D+%5BAscension%5D">Pyromancer Ascension</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (23)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHalimar%5D+%5BDepths%5D">Halimar Depths</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScalding%5D+%5BTarn%5D">Scalding Tarn</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace%5D+%5BBeleren%5D">Jace Beleren</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlashfreeze%5D">Flashfreeze</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFrost%5D+%5BTitan%5D">Frost Titan</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNegate%5D">Negate</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyroclasm%5D">Pyroclasm</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpell%5D+%5BPierce%5D">Spell Pierce</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWurmcoil%5D+%5BEngine%5D">Wurmcoil Engine</a></li>
</ul>
</div>
</div>
</div>
</section>

  
![](https://i.ormos.uk/e3/d6/e3d6aeb6d3cfed462f290fbb96d15a74e4fe72aaca89d9764eaa68aca1b96680.jpg)

We did not think of the five *Zendikar* Ascensions as Constructed cards during development. We understood that [Luminarch Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Luminarch+Ascension) would likely show up as a sideboard card at some point, but our attempts to find [Pyromancer Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyromancer+Ascension) and [Beastmaster Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Beastmaster+Ascension)-based decks that were strong enough for Standard or Block Constructed did not succeed. I always thought that was too bad, as having a rare cycle of cards with a tight naming convention that has no Constructed-strong card in it is a great recipe for player disdain. "The Ascensions? Yeah, those all suck." On the other hand, one or two flag-bearer members of the cycle can save everything. For example, many players have positive associations with the cycle of [Oaths](https://web.archive.org/web/20101029000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoileramp;method=visualamp;name=+%5Boath%5Damp;set=%5B%22Exodus%22%5D) in *Exodus* thanks to [Oath of Druids](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Oath+of+Druids) and to a lesser extent [Oath of Ghouls](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Oath+of+Ghouls) even though the other three didn't see much play.

![](https://i.ormos.uk/02/3b/023bcea7b96884c4c8981f980dd4489b9daf88aff79e3175888fc8ea7d7a947c.jpg)

I was quite relieved, then, to see [Beastmaster Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Beastmaster+Ascension) stake a strong claim to status as one of the strongest decks in *Zendikar* Block Constructed at Pro Tour–San Juan. I suspected at the time that we would be seeing more of [Beastmaster Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Beastmaster+Ascension) in Standard after *Shards of Alara* block rotated out, and **Magic Online** results indicate that this is the case. I was even more relieved at U.S. Nationals this year to see [Pyromancer Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyromancer+Ascension) become a real deck. Although [Beastmaster Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Beastmaster+Ascension) is part of a relatively normal creature-based deck, [Pyromancer Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyromancer+Ascension) is a deck so far off the normal Standard map that it feels like you're playing a totally different game. Although I don't want the "different game" to become the norm, I like that it's available in Standard if you're looking for that. It feels very similar in its role to the Seismic Assault / [Swans of Bryn Argoll](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swans+of+Bryn+Argoll) deck from a little over a year ago, and I'm glad that there's a deck out there that does that.

I found a further surprise when I was looking for [Pyromancer Ascension](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyromancer+Ascension) decks:

<section class="archive-deck" data-deck id="paulocabral_brs_pyromancer_ascension">
<h2>PauloCabral_Br's Pyromancer Ascension</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Sorcery (12)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCall%5D+%5Bto%5D+%5BMind%5D">Call to Mind</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPreordain%5D">Preordain</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSee%5D+%5BBeyond%5D">See Beyond</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTreasure%5D+%5BHunt%5D">Treasure Hunt</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (22)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArchive%5D+%5BTrap%5D">Archive Trap</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInto%5D+%5Bthe%5D+%5BRoil%5D">Into the Roil</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BBolt%5D">Lightning Bolt</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRavenous%5D+%5BTrap%5D">Ravenous Trap</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTrapmaker%5D+%5BSnare%5D">Trapmaker's Snare</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyromancer%5D+%5BAscension%5D">Pyromancer Ascension</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHalimar%5D+%5BDepths%5D">Halimar Depths</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScalding%5D+%5BTarn%5D">Scalding Tarn</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForked%5D+%5BBolt%5D">Forked Bolt</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace%5D+%5BBeleren%5D">Jace Beleren</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyroclasm%5D">Pyroclasm</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpell%5D+%5BPierce%5D">Spell Pierce</a></li>
</ul>
</div>
</div>
</div>
</section>

  
![](https://i.ormos.uk/fe/7f/fe7f79801bf18ec30af092c21c13789b6577bb57b1aaf73fc0f9120e3c8f76b8.jpg)

I won't claim that this list is a consistent tournament contender, as this is the only copy of anything like this I've seen yet. More than any other person internally, Ken Nagle loved Traps, and built several [Trapmaker's Snare](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Trapmaker%27s+Snare)-based decks. I didn't expect that card to be a Constructed all-star, but I did want it to be attractive enough to build decks around in more casual arenas. We don't get much data about that, but when I see decks like this every once in a while doing well enough to get posted in the [Decks of the Week](https://web.archive.org/web/20101029000000/http://archive.wizards.com/Magic/Magazine/Archive.aspx?tag=activity), that's good enough for me to know that there are people out there having fun with this.

<section class="archive-deck" data-deck id="christopher_reeds_vampires">
<h2>Christopher Reed's Vampires</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (29)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBloodghast%5D">Bloodghast</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBloodthrone%5D+%5BVampire%5D">Bloodthrone Vampire</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCaptivating%5D+%5BVampire%5D">Captivating Vampire</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGatekeeper%5D+%5Bof%5D+%5BMalakir%5D">Gatekeeper of Malakir</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKalastria%5D+%5BHighborn%5D">Kalastria Highborn</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVampire%5D+%5BHexmage%5D">Vampire Hexmage</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVampire%5D+%5BNighthawk%5D">Vampire Nighthawk</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BViscera%5D+%5BSeer%5D">Viscera Seer</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSign%5D+%5Bin%5D+%5BBlood%5D">Sign in Blood</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (6)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBlade%5D+%5Bof%5D+%5Bthe%5D+%5BBloodchief%5D">Blade of the Bloodchief</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrittle%5D+%5BEffigy%5D">Brittle Effigy</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBojuka%5D+%5BBog%5D">Bojuka Bog</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMarsh%5D+%5BFlats%5D">Marsh Flats</a></li>
<li data-quantity="10"><span class="archive-deck-quantity">10</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTectonic%5D+%5BEdge%5D">Tectonic Edge</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVerdant%5D+%5BCatacombs%5D">Verdant Catacombs</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCaptivating%5D+%5BVampire%5D">Captivating Vampire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVampire%5D+%5BHexmage%5D">Vampire Hexmage</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrittle%5D+%5BEffigy%5D">Brittle Effigy</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDisfigure%5D">Disfigure</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDoom%5D+%5BBlade%5D">Doom Blade</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDuress%5D">Duress</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMalakir%5D+%5BBloodwitch%5D">Malakir Bloodwitch</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMemoricide%5D">Memoricide</a></li>
</ul>
</div>
</div>
</div>
</section>

  

There are a lot of things going on here that make me happy.

I was part of the Vampire team for *Zendikar* development. [Blade of the Bloodchief](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blade+of+the+Bloodchief) evolved out of a card that we made, and I was always a little sad that a card that screamed "VAMPIRE!" so loudly was ignored by actual vampire decks. With [Viscera Seer](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Viscera+Seer) and [Bloodthrone Vampire](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bloodthrone+Vampire) though, it's good enough.

![](https://i.ormos.uk/89/91/89910a528d0b49292093ed7413d2b554bbb518fd08beb38c2a93516baa038d18.jpg)

[Captivating Vampire](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Captivating+Vampire) is a totally sweet card to me. Mind control as a trope has been associated with vampires in many places, and **Magic** has a rough time with that because control effects are often blue. Here we managed to get that onto a Vampire, but it didn't show up in Standard immediately. With the rotation, though, he's good enough, and Vampire decks are playing enough Vampires to activate him. That's awesome.

![](https://i.ormos.uk/78/65/78657df5a3ee2e3713842c286b869edc248e8caf45649f3c9dfe17a541c2012f.jpg)

The details of this deck indicate that the answer cards we're putting in are good enough to be worth using. [Bojuka Bog](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bojuka+Bog), [Tectonic Edge](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tectonic+Edge), [Vampire Hexmage](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vampire+Hexmage), [Duress](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress), [Memoricide](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Memoricide), and [Brittle Effigy](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Brittle+Effigy) were all built to let people solve weird problems in decks that might not otherwise be able to, and this deck contains all of them. That tells me that our cards are working.

I want to deviate from Constructed to talk for a moment about the following Limited deck, which Jason Hager drafted on the way to winning a Pro Tour Qualifier (and a trip to Paris) in Louisville earlier this season.

<section class="archive-deck" data-deck id="jason_hagers_draft_deck">
<h2>Jason Hager's Draft Deck</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (14)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BClone%5D+%5BShell%5D">Clone Shell</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDross%5D+%5BHopper%5D">Dross Hopper</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFerrovore%5D">Ferrovore</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFume%5D+%5BSpitter%5D">Fume Spitter</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIron%5D+%5BMyr%5D">Iron Myr</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMoriok%5D+%5BReplica%5D">Moriok Replica</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNecrogen%5D+%5BScudder%5D">Necrogen Scudder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOxidda%5D+%5BDaredevil%5D">Oxidda Daredevil</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPerilous%5D+%5BMyr%5D">Perilous Myr</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVulshok%5D+%5BReplica%5D">Vulshok Replica</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGalvanic%5D+%5BBlast%5D">Galvanic Blast</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShatter%5D">Shatter</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (5)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHeavy%5D+%5BArbalest%5D">Heavy Arbalest</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPanic%5D+%5BSpellbomb%5D">Panic Spellbomb</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRusted%5D+%5BRelic%5D">Rusted Relic</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStrider%5D+%5BHarness%5D">Strider Harness</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSylvok%5D+%5BLifestaff%5D">Sylvok Lifestaff</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFurnace%5D+%5BCelebration%5D">Furnace Celebration</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (16)</h4>
<ul>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (18)</h3>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGoblin%5D+%5BGaveleer%5D">Goblin Gaveleer</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGolden%5D+%5BUrn%5D">Golden Urn</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLumengrid%5D+%5BDrake%5D">Lumengrid Drake</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMelt%5D+%5BTerrain%5D">Melt Terrain</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPainful%5D+%5BQuandary%5D">Painful Quandary</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRiddlesmith%5D">Riddlesmith</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScoria%5D+%5BElemental%5D">Scoria Elemental</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScrapdiver%5D+%5BSerpent%5D">Scrapdiver Serpent</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScreeching%5D+%5BSilcaw%5D">Screeching Silcaw</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSky-Eel%5D+%5BSchool%5D">Sky-Eel School</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSteel%5D+%5BHellkite%5D">Steel Hellkite</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTurn%5D+%5Bto%5D+%5BSlag%5D">Turn to Slag</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWall%5D+%5Bof%5D+%5BTanglecord%5D">Wall of Tanglecord</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWhitesun%5D+%5BPassage%5D">Whitesun's Passage</a></li>
</ul>
</div>
</div>
</div>
</section>

  

When *Scars of Mirrodin* was handed from Design to Development, there was a red theme of sacrificing your own stuff for benefit. This theme is still present in cards like [Barrage Ogre](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Barrage+Ogre), [Kuldotha Rebirth](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kuldotha+Rebirth), and [Furnace Celebration](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Furnace+Celebration), but there used to be much more. There were also cards that read "When you sacrifice CARDNAME, do something." We found that it wasn't particularly fun to have a huge mass of cards that asked you to throw your own cards away. We also discovered that to many players, there's not much difference between "When you sacrifice CARDNAME, do something," and "Sacrifice CARDNAME: do something," which internally caused the same sort of confusion that caused arguments to break out when I played **Magic** in grade school. 

![](https://i.ormos.uk/fd/1a/fd1acc886a7fa48f50408b4a451349b7c3851d79e3db4f873dca970ecd5c439f.jpg)

Rather than fight that confusion and general lack of appeal, we reduced the theme in number and changed some cards from "Whenever you sacrifice CARDNAME" to "Whenever CARDNAME is put into a graveyard from the battlefield." (That's where [Perilous Myr](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Perilous+Myr) came from, if I remember correctly.) However, we kept a few cards, like [Barrage Ogre](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Barrage+Ogre) and [Furnace Celebration](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Furnace+Celebration), so that the theme could come up in the right quantity. Mark Rosewater was sad that his theme was reduced in number; I was happy, but hoped that it would still show up enough to add texture. Both of us were happy when I was able to email him this Limited deck, as it shows that Mark's vision is still present at a high enough level to matter.

<table><tbody><tr><td><div><div><a href="https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Barrage+Ogre"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Barrage+Ogre"></a></div></div></td><td><div><div><a href="https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Furnace+Celebration"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Furnace+Celebration"></a></div></div></td></tr></tbody></table>

Let's go back to Constructed now.

<section class="archive-deck" data-deck id="nomorecardss_white_weenie">
<h2>Nomorecards's White Weenie</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (31)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlint%5D+%5BHawk%5D">Glint Hawk</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKor%5D+%5BDuelist%5D">Kor Duelist</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKor%5D+%5BOutfitter%5D">Kor Outfitter</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKor%5D+%5BSkyfisher%5D">Kor Skyfisher</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMemnite%5D">Memnite</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOrnithopter%5D">Ornithopter</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSquadron%5D+%5BHawk%5D">Squadron Hawk</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStoneforge%5D+%5BMystic%5D">Stoneforge Mystic</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (4)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArgentum%5D+%5BArmor%5D">Argentum Armor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBasilisk%5D+%5BCollar%5D">Basilisk Collar</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSword%5D+%5Bof%5D+%5BBody%5D+%5Band%5D+%5BMind%5D">Sword of Body and Mind</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BQuest%5D+%5Bfor%5D+%5Bthe%5D+%5BHoly%5D+%5BRelic%5D">Quest for the Holy Relic</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (21)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArid%5D+%5BMesa%5D">Arid Mesa</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMarsh%5D+%5BFlats%5D">Marsh Flats</a></li>
<li data-quantity="13"><span class="archive-deck-quantity">13</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArgentum%5D+%5BArmor%5D">Argentum Armor</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEmerge%5D+%5BUnscathed%5D">Emerge Unscathed</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKemba,%5D+%5BKha%5D+%5BRegent%5D">Kemba, Kha Regent</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKor%5D+%5BFirewalker%5D">Kor Firewalker</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRevoke%5D+%5BExistence%5D">Revoke Existence</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWar%5D+%5BPriest%5D+%5Bof%5D+%5BThune%5D">War Priest of Thune</a></li>
</ul>
</div>
</div>
</div>
</section>

  

There are once again several things going on in this deck that I like.

White attack decks are popular, baseline strategies that many players gravitate toward when deck building. When we aren't careful to sculpt an environment so that such decks are playable, they often aren't. Based on how many decks there are that look like this in the **Magic Online** results, this is a fine thing to be doing.

![](https://i.ormos.uk/45/4e/454e09dd2dca1618bea3dd801895d3cec7e664a99ef62dd75a62e65f76bea866.jpg)

Both as a player and a developer, I like attack decks to have lots of play into the late game. I find it frustrating to be left with nothing to do after a [Day of Judgment](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Day+of+Judgment) or two and have to sit there miserably. I find it sad to watch other people have to do that. For a deck with four [Ornithopter](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ornithopter)s and four [Memnite](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Memnite)s, this deck has shocking amounts of play into the late game with [Squadron Hawk](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Squadron+Hawk)s and equipment found by [Stoneforge Mystic](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stoneforge+Mystic)s.

<table><tbody><tr><td><div><div><a href="https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Squadron+Hawk"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Squadron+Hawk"></a></div></div></td><td><div><div><a href="https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Quest+for+the+Holy+Relic"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Quest+for+the+Holy+Relic"></a></div></div></td></tr></tbody></table>

[Squadron Hawk](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Squadron+Hawk) and [Quest for the Holy Relic](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Quest+for+the+Holy+Relic) are two cards that I personally think are pretty cool, but wasn't sure would find a home in competitive Constructed. I'm happy to see them hanging out here.

Let's go to one last deck for today.

<section class="archive-deck" data-deck id="michael_sveins_red-white-blue_control">
<h2>Michael Svein's Red-White-Blue Control</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (6)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace,%5D+%5Bthe%5D+%5BMind%5D+%5BSculptor%5D">Jace, the Mind Sculptor</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVenser,%5D+%5Bthe%5D+%5BSojourner%5D">Venser, the Sojourner</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Creature (6)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFrost%5D+%5BTitan%5D">Frost Titan</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSea%5D+%5BGate%5D+%5BOracle%5D">Sea Gate Oracle</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (6)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPreordain%5D">Preordain</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyroclasm%5D">Pyroclasm</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (11)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInto%5D+%5Bthe%5D+%5BRoil%5D">Into the Roil</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BBolt%5D">Lightning Bolt</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStoic%5D+%5BRebuttal%5D">Stoic Rebuttal</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRatchet%5D+%5BBomb%5D">Ratchet Bomb</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (5)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpreading%5D+%5BSeas%5D">Spreading Seas</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVolition%5D+%5BReins%5D">Volition Reins</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArid%5D+%5BMesa%5D">Arid Mesa</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCelestial%5D+%5BColonnade%5D">Celestial Colonnade</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlacial%5D+%5BFortress%5D">Glacial Fortress</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScalding%5D+%5BTarn%5D">Scalding Tarn</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTectonic%5D+%5BEdge%5D">Tectonic Edge</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTerramorphic%5D+%5BExpanse%5D">Terramorphic Expanse</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVolition%5D+%5BReins%5D">Volition Reins</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCelestial%5D+%5BPurge%5D">Celestial Purge</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDay%5D+%5Bof%5D+%5BJudgment%5D">Day of Judgment</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlame%5D+%5BSlash%5D">Flame Slash</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlashfreeze%5D">Flashfreeze</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace%5D+%5BBeleren%5D">Jace Beleren</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNegate%5D">Negate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUlamog,%5D+%5Bthe%5D+%5BInfinite%5D+%5BGyre%5D">Ulamog, the Infinite Gyre</a></li>
</ul>
</div>
</div>
</div>
</section>

  
![](https://i.ormos.uk/6e/56/6e56c24e569aae9a35756c2e372cd20dac785601011ca41803a696df8c71469f.jpg)

One of the cards I had the most fun with in the Future Future League while we developed *Scars of Mirrodin* was [Venser, the Sojourner](https://web.archive.org/web/20101029000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Venser%2C+the+Sojourner). For quite a long time, I didn't see any results that included decks with Venser, which had me worried. I'm not usually attached to one particular card or deck being powerful, but I knew from playing Venser that he was really fun. We err on the side of making things that we identify as being extra fun a little stronger, and Venser was something that I thought was totally sweet. As it turns out, finding the right deck for Venser just might have been tricky. On the surface, he seems to want to be in a base white-blue deck. Perhaps it could look something like this deck, which I played in the Future Future League at the time of *Scars of Mirrodin* development:

<section class="archive-deck" data-deck id="tom_lapilles_red-white-blue_control">
<h2>Tom LaPille's Red-White-Blue Control</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (10)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace,%5D+%5Bthe%5D+%5BMind%5D+%5BSculptor%5D">Jace, the Mind Sculptor</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGideon%5D+%5BJura%5D">Gideon Jura</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVenser,%5D+%5Bthe%5D+%5BSojourner%5D">Venser, the Sojourner</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Creature (12)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWall%5D+%5Bof%5D+%5BOmens%5D">Wall of Omens</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSea%5D+%5BGate%5D+%5BOracle%5D">Sea Gate Oracle</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBaneslayer%5D+%5BAngel%5D">Baneslayer Angel</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDay%5D+%5Bof%5D+%5BJudgment%5D">Day of Judgment</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BBolt%5D">Lightning Bolt</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpreading%5D+%5BSeas%5D">Spreading Seas</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (26)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCelestial%5D+%5BColonnade%5D">Celestial Colonnade</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlacial%5D+%5BFortress%5D">Glacial Fortress</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScalding%5D+%5BTarn%5D">Scalding Tarn</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArid%5D+%5BMesa%5D">Arid Mesa</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTectonic%5D+%5BEdge%5D">Tectonic Edge</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Michael Svein might sneer at my deck, as he has a strong claim that a Venser deck is supposed to be base blue-red instead of base white-blue. Although I'm maximizing Venser a little more, which is appropriate when I'm playtesting the card, he won a State Championships tournament. At this point, I'd say that he has the chips.

As I said at the beginning of this article, we love seeing what everyone does with the cards we make. Although we love hearing back from you in articles, tweets, and emails, the best feedback we get from you is seeing what you actually do when you play, be it through reading your tournament results or from traveling to events and playing against you in person. Both of those things are fun for us to do, and we couldn't do it if you weren't all out there playing. Thanks as always, keep up the good work, and we'll keep putting out more cards for you to explore.

Last Week's Poll

<table><tbody><tr><td colspan="3"><b> Which faction do you side with? </b></td></tr><tr><td>Mirrodin!</td><td>2892</td><td>41.3%</td></tr><tr><td>Phyrexia!</td><td>2743</td><td>39.2%</td></tr><tr><td>Neither.</td><td>1362</td><td>19.5%</td></tr><tr><td><b>Total</b></td><td><b>6997</b></td><td><b>100.0%</b></td></tr></tbody></table>

  

This Week's Poll

**Of the formats for this year's World Championships, which are you most excited to read coverage about?**StandardExtended*Scars of Mirrodin* Booster DraftLegacyNone of These

  
[![](https://i.ormos.uk/96/f8/96f8240a453a6bfdf11d04eaa34389bb32f8cb9cac8666ec851e063dc0f011f4.jpg)](https://web.archive.org/web/20101029000000/http://staging.wizards.com/Magic/TCG/Events.aspx?x=mtgcom/events/gameday-facts)