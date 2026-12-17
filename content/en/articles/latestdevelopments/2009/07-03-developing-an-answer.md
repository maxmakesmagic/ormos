---
id: 4m95kvgk
kind: article
lang: en
path: /en/articles/latestdevelopments/2009/07-03-developing-an-answer
title: Developing an Answer
published: '2009-07-03'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: eriklauer
  name: Erik Lauer
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    lang_detected: en
    capture_id: 720586
    url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    captured_at: '2021-12-02 10:41:57+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    lang_detected: en
    capture_id: 720586
    url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    captured_at: '2021-12-02 10:41:57+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    lang_detected: en
    capture_id: 720586
    url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    captured_at: '2021-12-02 10:41:57+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    lang_detected: en
    capture_id: 720586
    url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
    captured_at: '2021-12-02 10:41:57+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - 5bhrjz1v
  - pvrf4y3x
sources:
- document_id: 4m95kvgk
  url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
  page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
  lang: en
  template: drupal
  captured_at: '2021-12-02 10:41:57+00'
  capture_id: 720586
  wayback_url: https://web.archive.org/web/20211202104157id_/https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
- document_id: 5bhrjz1v
  url: https://www.wizards.com/magic/magazine/Article.aspx?x=mtg/daily/ld/45
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/45
  lang: en
  template: aspx
  captured_at: '2013-07-07 19:39:53+00'
  capture_id: 622980
  wayback_url: https://web.archive.org/web/20130707193953id_/https://www.wizards.com/magic/magazine/Article.aspx?x=mtg/daily/ld/45
- document_id: pvrf4y3x
  url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-03
  page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-03
  lang: en
  template: drupal
  captured_at: '2022-08-15 06:26:26+00'
  capture_id: 720589
  wayback_url: https://web.archive.org/web/20220815062626id_/https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-03
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: 4m95kvgk
  capture_id: 720586
  url: https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
  wayback_url: https://web.archive.org/web/20211202104157id_/https://magic.wizards.com/en/articles/archive/latest-developments/developing-answer-2009-07-01
  captured_at: '2021-12-02 10:41:57+00'
  template: drupal
  sha256: cc7dfbed75e4f6d340af84fcf5125f78a64108ac314d6f57d0bfa679ca643cb5
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 3
---
*Wait a minute (you might find yourself wondering), what’s a new article doing on the site today? Isn't Wizards out of the office for the Independence Day holiday? Indeed we are, but we couldn't take the day completely off—not when there are cards to preview! Below, developer Erik Lauer fills in for Tom LaPille (who was busy writing [this week's feature article](https://web.archive.org/web/20090703000000/https://magic.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/feature/45)). Erik has a preview card for you, plus a brief look at how that card came to be. Enjoy!*

Kelly Digges  
 Daily MTG Editor, **magicthegathering.com**

The ***Magic** 2010* design team created an excellent set that captured the feel of **Magic**'s first card set, Alpha, and enriched it with years of experience in card design. The set has many cards that each give a translation of a single piece of fantasy into a viable **Magic** card. The development team balanced these cards, and the set as a whole, for a variety of play environments from Limited and casual play up to cutthroat competitive play.

![](https://i.ormos.uk/02/e9/02e98223773abd8ce1c161727b465ac0256b54dc9e4e0a366ea17611dc0bf4a9.jpg)  

Sometimes the development team changed the sets in other ways. One day we were looking at reducing the wordiness of commons to make a greater contrast with some of the wordy rares. We had ten common vanilla creatures total, roughly two per color, and I asked Randy Buehler what he thought about that. Randy walked over to a framed set of the "Beta" card set we have on the wall, and we counted out: [Pearled Unicorn](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pearled+Unicorn), [Merfolk of the Pearl Trident](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Merfolk+of+the+Pearl+Trident), [Mons's Goblin Raiders](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mons%27s+Goblin+Raiders), [Grey Ogre](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grey+Ogre), [Hurloon Minotaur](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hurloon+Minotaur), [Hill Giant](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hill+Giant), [Scathe Zombies](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scathe+Zombies), [Grizzly Bears](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grizzly+Bears), [Ironroot Treefolk](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ironroot+Treefolk), and [Craw Wurm](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Craw+Wurm). With a chuckle, Randy approved.

Today's preview card isn't one of those vanilla commons, but for a rare, it isn't very wordy either. Here it is:

![Great Sable Stag](https://i.ormos.uk/f7/9d/f79da811e4c701624c9e3afc2c4934f164255f4f4930249c39a97f4888c5327b.jpg)  

You might wonder why we chose to print such a powerful hoser.

Blue-black decks have been powerful in Standard for years. At Worlds 2006 Guillaume Wafo-Tapa played Dralnu du Louvre with great success. After [Damnation](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Damnation) was printed, lists such as this one from Frank Karsten became very popular.

[![](https://i.ormos.uk/08/8d/088d5b345d9733384d8a905759a5ccb37ad5c482ac122eec38e7a1c010bac470.jpg)](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Damnation)

  

<section class="archive-deck" data-deck id="frank_karstens_dralnu_control">
<h2>Frank Karsten's Dralnu Control</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (6)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDralnu,%5D+%5BLich%5D+%5BLord%5D">Dralnu, Lich Lord</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSkeletal%5D+%5BVampire%5D">Skeletal Vampire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAeon%5D+%5BChronicler%5D">Aeon Chronicler</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTeferi,%5D+%5BMage%5D+%5Bof%5D+%5BZhalfir%5D">Teferi, Mage of Zhalfir</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDamnation%5D">Damnation</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (25)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRemand%5D">Remand</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRepeal%5D">Repeal</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRewind%5D">Rewind</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSeize%5D+%5Bthe%5D+%5BSoul%5D">Seize the Soul</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCancel%5D">Cancel</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCareful%5D+%5BConsideration%5D">Careful Consideration</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMystical%5D+%5BTeachings%5D">Mystical Teachings</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpell%5D+%5BSnare%5D">Spell Snare</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSudden%5D+%5BDeath%5D">Sudden Death</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThink%5D+%5BTwice%5D">Think Twice</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (26)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTolaria%5D+%5BWest%5D">Tolaria West</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrborg,%5D+%5BTomb%5D+%5Bof%5D+%5BYawgmoth%5D">Urborg, Tomb of Yawgmoth</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrza%5D+%5BFactory%5D">Urza's Factory</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDimir%5D+%5BAqueduct%5D">Dimir Aqueduct</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatery%5D+%5BGrave%5D">Watery Grave</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDreadship%5D+%5BReef%5D">Dreadship Reef</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrborg,%5D+%5BTomb%5D+%5Bof%5D+%5BYawgmoth%5D">Urborg, Tomb of Yawgmoth</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDamnation%5D">Damnation</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBottle%5D+%5BGnomes%5D">Bottle Gnomes</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPersecute%5D">Persecute</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTormod%5D+%5BCrypt%5D">Tormod's Crypt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BExtirpate%5D">Extirpate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrim%5D+%5BHarvest%5D">Grim Harvest</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTendrils%5D+%5Bof%5D+%5BCorruption%5D">Tendrils of Corruption</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTrickbind%5D">Trickbind</a></li>
</ul>
</div>
</div>
</div>
</section>

  

At Worlds 2007, Kotaro Otsuka also has success with a blue-black deck, this time using evoke creatures alongside [Makeshift Mannequin](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Makeshift+Mannequin) and [Cryptic Command](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cryptic+Command).

<section class="archive-deck" data-deck id="kotaro_otsukas_blue-black_control">
<h2>Kotaro Otsuka's Blue-Black Control</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (23)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEpochrasite%5D">Epochrasite</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMulldrifter%5D">Mulldrifter</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPhyrexian%5D+%5BIronfoot%5D">Phyrexian Ironfoot</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRiftwing%5D+%5BCloudskate%5D">Riftwing Cloudskate</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShadowmage%5D+%5BInfiltrator%5D">Shadowmage Infiltrator</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShriekmaw%5D">Shriekmaw</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDamnation%5D">Damnation</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (7)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCryptic%5D+%5BCommand%5D">Cryptic Command</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMakeshift%5D+%5BMannequin%5D">Makeshift Mannequin</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLoxodon%5D+%5BWarhammer%5D">Loxodon Warhammer</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMind%5D+%5BStone%5D">Mind Stone</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (24)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaerie%5D+%5BConclave%5D">Faerie Conclave</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMouth%5D+%5Bof%5D+%5BRonom%5D">Mouth of Ronom</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRiver%5D+%5Bof%5D+%5BTears%5D">River of Tears</a></li>
<li data-quantity="5"><span class="archive-deck-quantity">5</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSnow-Covered%5D+%5BIsland%5D">Snow-Covered Island</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSnow-Covered%5D+%5BSwamp%5D">Snow-Covered Swamp</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUnderground%5D+%5BRiver%5D">Underground River</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrborg,%5D+%5BTomb%5D+%5Bof%5D+%5BYawgmoth%5D">Urborg, Tomb of Yawgmoth</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDamnation%5D">Damnation</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLiliana%5D+%5BVess%5D">Liliana Vess</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNameless%5D+%5BInversion%5D">Nameless Inversion</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPersuasion%5D">Persuasion</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPithing%5D+%5BNeedle%5D">Pithing Needle</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThoughtseize%5D">Thoughtseize</a></li>
</ul>
</div>
</div>
</div>
</section>

  

At Worlds 2008, yet again blue-black decks were having a great deal of success. Five of the Top 8 players were playing Faeries including Antti Malin, the eventual world champion. 

<section class="archive-deck" data-deck id="antti_malins_blue-black_faeries">
<h2>Antti Malin's Blue-Black Faeries</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (12)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMistbind%5D+%5BClique%5D">Mistbind Clique</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSower%5D+%5Bof%5D+%5BTemptation%5D">Sower of Temptation</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpellstutter%5D+%5BSprite%5D">Spellstutter Sprite</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVendilion%5D+%5BClique%5D">Vendilion Clique</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThoughtseize%5D">Thoughtseize</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (15)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAgony%5D+%5BWarp%5D">Agony Warp</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBroken%5D+%5BAmbitions%5D">Broken Ambitions</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCryptic%5D+%5BCommand%5D">Cryptic Command</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRemove%5D+%5BSoul%5D">Remove Soul</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTerror%5D">Terror</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBitterblossom%5D">Bitterblossom</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaerie%5D+%5BConclave%5D">Faerie Conclave</a></li>
<li data-quantity="6"><span class="archive-deck-quantity">6</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMutavault%5D">Mutavault</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSecluded%5D+%5BGlen%5D">Secluded Glen</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSunken%5D+%5BRuins%5D">Sunken Ruins</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUnderground%5D+%5BRiver%5D">Underground River</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSower%5D+%5Bof%5D+%5BTemptation%5D">Sower of Temptation</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlashfreeze%5D">Flashfreeze</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlen%5D+%5BElendra%5D+%5BArchmage%5D">Glen Elendra Archmage</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInfest%5D">Infest</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace%5D+%5BBeleren%5D">Jace Beleren</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMind%5D+%5BShatter%5D">Mind Shatter</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPonder%5D">Ponder</a></li>
</ul>
</div>
</div>
</div>
</section>

  

Standard currently has cards such as [Deathmark](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathmark) and [Celestial Purge](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Celestial+Purge) to keep each allied-color pair from getting out of control. If blue-black decks are too strong, shouldn't green have a card that helps keep things in check? Not only did green have [Karplusan Strider](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Karplusan+Strider), but it also got [Marshdrinker Giant](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Marshdrinker+Giant). While these cards punish blue and black, they just haven't proven strong enough to keep things in check.

<table><tbody><tr><td><div><div><a href="https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Celestial+Purge"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Celestial+Purge"></a></div></div></td><td><div><div><a href="https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Karplusan+Strider"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Karplusan+Strider"></a></div></div></td></tr></tbody></table>

Paladin *en*-Vec is a card that has helped white. The card doesn't completely shut down black-red decks, but it is a thorn in their side. The development team set out to make a green card that would do similar things. While many of the cards in ***Magic** 2010* are based on high fantasy, this is more of a nuts-and-bolts type card. The creative team breathed life into once we were done and created a fantasy concept based on a mythical stag, but that's not how we made the card.

![](https://i.ormos.uk/16/f5/16f5e57ac6940b8e989a0fbb4457d640d90f2c2cc63f8dce9ddfb942cb594c39.jpg)  

We started off with a ![1 generic mana](/assets/mana/colorless1.svg)![Green mana](/assets/mana/green.svg)![Green mana](/assets/mana/green.svg) creature with protection from blue and protection from black. We soon realized that if the card could be countered, it would not be particularly hard for the blue-black deck to deal with, so the card should have "can't be countered" as its third ability.

![](https://i.ormos.uk/ed/f3/edf36b8b4c1c927f2df496f154807d13a4ec424f600976de0e0e3019e9a0653e.jpg)  

The next issue was the creature's toughness. We knew Faeries would still be a strong Standard deck, and that this card would need to be useful against them. [Volcanic Fallout](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Volcanic+Fallout) is also useful against Faeries, so this card should work well in the same deck with Fallout. That means that the toughness must be at least 3. Since the card is supposed to have answers in other colors, we left the toughness at 3, making it vulnerable to [Lightning Bolt](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt).

Finally we had to decide on the creature's power. We determined that 2 power was not enough to seriously threaten the Faerie deck, while 3 power was sufficient. The result is powerful, but fair, and as a 3/3 for three mana, it's aesthetically pleasing too.

![](https://i.ormos.uk/58/1e/581eff1811cf4a27df0a62c6096d55ec4921036ffffaa922cd1b02d9150cae91.jpg)  

We have Future Future League tournaments were we build decks in formats that will come out in the future. I decided to test the Stag by playing Faeries. It occurred to me that I could add another color, such as red for [Lightning Bolt](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt). However I wanted to see how a blue-black deck would work. I figured [Vendilion Clique](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vendilion+Clique) would frequently come out too slowly to take Great Sable Stag from my opponent's hand, so I played [Thoughtseize](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Thoughtseize). However, when my opponent was able to cast a Stag, I felt stepped on. I couldn't counter it, and there wasn't much I could do to it was it entered the battlefield. How unfair! Maybe I could race, possibly with a couple [Cryptic Command](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cryptic+Command)s to tap the Stag. The real hero was [Chameleon Colossus](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chameleon+Colossus), who held the fort against the Stag while my [Sower of Temptation](https://web.archive.org/web/20090703000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sower+of+Temptation) pecked away!

![](https://i.ormos.uk/12/d8/12d81360f8e2c0cdc55bf98af9cfb0fe24e231693d0fd7c7327ea71039bf7d79.jpg)  

After playing against the Stag, I could tell it was powerful, but not too powerful. It was a bit more than a thorn in my side, but it wasn't enough to make any matchup hopeless. The Stag was filling its role, and we look forward to seeing it do the same out in the real world.

[![](https://i.ormos.uk/68/ec/68ec07851d2d15bbd56f585b153259cae53ded2aa093340e0d5ed77c51a5ebda.jpg)](https://web.archive.org/web/20090703000000/https://magic.wizards.com/magic/tcg/events.aspx?x=mtgcom/events/prereleases)