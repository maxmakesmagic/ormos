---
id: hrdz07gb
kind: article
lang: en
path: /en/articles/feature/2008/11-04-jace-vs-chandra
title: Jace vs. Chandra
published: '2008-11-04'
column_slug: feature
column: Feature
authors:
- slug: ken-nagle-1c7b6b00
  name: Ken Nagle
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    lang_detected: en
    capture_id: 714761
    url: https://magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    captured_at: '2022-08-11 12:06:36+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    lang_detected: en
    capture_id: 714761
    url: https://magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    captured_at: '2022-08-11 12:06:36+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    lang_detected: en
    capture_id: 714761
    url: https://magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    captured_at: '2022-08-11 12:06:36+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    lang_detected: en
    capture_id: 714761
    url: https://magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
    captured_at: '2022-08-11 12:06:36+00'
    rule: drupal.posted_in_link
    registry_match: registry.explicit
sources:
- document_id: hrdz07gb
  url: https://magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
  page_key: magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
  lang: en
  template: drupal
  captured_at: '2022-08-11 12:06:36+00'
  capture_id: 714761
  wayback_url: https://web.archive.org/web/20220811120636id_/https://magic.wizards.com/en/articles/archive/jace-vs-chandra-2008-11-03
- document_id: 0baddfvw
  url: https://magic.wizards.com/en/articles/archive/feature/jace-vs-chandra-2008-11-03
  page_key: magic.wizards.com/en/articles/archive/feature/jace-vs-chandra-2008-11-03
  lang: en
  template: drupal
  captured_at: '2021-05-01 04:23:03+00'
  capture_id: 636803
  wayback_url: https://web.archive.org/web/20210501042303id_/https://magic.wizards.com/en/articles/archive/feature/jace-vs-chandra-2008-11-03
- document_id: t1c9hs4s
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/feature/11
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/feature/11
  lang: en
  template: aspx
  captured_at: '2013-05-20 10:06:33+00'
  capture_id: 426885
  wayback_url: https://web.archive.org/web/20130520100633id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/feature/11
source_selection: Use the archived capture with more complete content and retain the matching sources.
archive_source:
  document_id: 0baddfvw
  capture_id: 636803
  url: https://magic.wizards.com/en/articles/archive/feature/jace-vs-chandra-2008-11-03
  wayback_url: https://web.archive.org/web/20210501042303id_/https://magic.wizards.com/en/articles/archive/feature/jace-vs-chandra-2008-11-03
  captured_at: '2021-05-01 04:23:03+00'
  template: drupal
  sha256: 21bfa14ee6226b0669fda533fd5f57d86ddd4023a247c7a3c3813a77f4b76cba
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 2
---
[![](https://i.ormos.uk/84/ee/84eefbb0b3644c2cadde0468f833d4cd8c1c024f09c60bc0eee5a19d1aa71ca6.jpg)](https://web.archive.org/web/20081103000000/http://archive.wizards.com/magic/tcg/productarticle.aspx?x=mtg/tcg/jacevschandra/productinfo)

Two humans stand opposed. Two eyes squint and glow. The other's eyes are covered.

The air vibrates bluish around one. The other's hair flares and ignites. Suddenly, energies collide and catastrophes scar the landscape.

Wait—they're no mere humans, are they?

Salutations and welcome to *Jace vs. Chandra* Week! Or, at least, my *Jace vs. Chandra* article—it's actually Naya Week, but *Jace vs. Chandra* releases this Friday. I've been asked to share with you a behind-the-scenes account of the **Magic** R&D process that went into creating *Duel Decks: Jace vs. Chandra*.

### In the Beginning

While I was a Wizards of the Coast design intern during the first half of 2007, the development of *Duel Decks: Elves vs. Goblins* by Devin Low and Noah Weil happened right beside me. Lots of real and fake Elf and Goblin cards could be found strewn across the marble-lacquered, depleted-uranium tables that the collective hive mind of **Magic** R&D uses to test **Magic** cards that are far too dangerous for the civilian public.

Fast-forward to nearly a year later, and I'm sitting in my own float pod amidst a galactic senate full of ambassadors from across the **Magic** spectrum (still) far more important and influential than myself.

The givens of codename "Duel Decks 2: The Sequel" were many:

*   *Duel Decks: Elves vs. Goblins* was a success, and we wanted to do another (also successful) one.
*   It would follow the soon-to-be-familiar "EntityA vs. EntityB" paradigm.
*   The packaging would be similar along with all that entails, with two showcased foil cards, etc.
*   The product would use only existing card designs. (This is usually a given, but it never hurts to ask!)

The crack team assigned to "Duel Decks 2" included:

*   Designer Kenneth Nagle
*   Developer Erik Lauer
*   Editor Del Laugel
*   Creative Director Brady Dommermuth
*   Art Director Jeremy Jarvis

### Brainstorming the Theme

For your own good, I'm going to skip this part. The only thing that matters is that we eventually chose *Jace vs. Chandra* for the product name and theme. The two premium foil cards would be [Jace Beleren](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jace+Beleren) and [Chandra Nalaar](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chandra+Nalaar).

### Creative

[![Demonfire](https://i.ormos.uk/f4/bc/f4bcd00093855115b9540602c90f08bf75ae3a2c57f00998c8398a130dc0fa80.jpg)](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?&name=Demonfire)

Working directly with the creative team on projects is a social experiment on its own. Planeswalkers are our central, recurring storyline characters, traveling to different planes (a storytelling vehicle not too unlike *Star Trek*). **Magic** cards appearing in a random distribution, having no guarantee of how few or many a customer with encounter, and having a single frame of illustration with tiny, uniformly typeset flavorfully equates to quite an ineffective storytelling device.

That said, a "Jace deck" and a "Chandra deck" might execute flavor better. We slated an early specification of two additional Jace alternate-art cards and two additional Chandra alternate-art cards.

The download from Creative specified and extremely easy deck theme for Chandra: Fire. Anything and everything Fire-themed would work, and coming from someone who has researched every red card in **Magic** with a fire in it, there are a *lot*—so many, in fact, that Creative Director Brady Dommermuth postulates that his final minutes working at Wizards of the Coast will be spent staring at a Multiverse record labeled "Yet Another Red Burn Spell" just before he snaps, driven insane by having to concept one too many spells that burn something.

Jace was a different story. While I'm sure an "ice" theme has leapt into your mind, [Jace Beleren](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jace+Beleren) is more adept with illusion and mental magic. This was not a happy thing for me as the designer to hear from Creative, but considering the Chandra deck theme was going to be a complete cakewalk, I decided to count my blessings.

### Design

There were considerable deck-building constraints for *Jace vs. Chandra*, including:

*   Maximizing fun
*   Ensuring back-and-forth game play
*   Choosing an appropriate power level
*   Choosing an appropriate complexity level (i.e. "keyword vocabulary")
*   Allowing "the planeswalker cards to be stars"
*   Choosing which cards to be alternate art
*   Catering to the flavor-driven player
*   Catering to the lapsed player
*   Catering to the casual player
*   Catering to the "bling bling" player (I'm one of these.)
*   Catering to the new player
*   Adhering to the Reserve List
*   Adhering to Extended legality rules

That last one really goosed my gander. It's a carry-over criterion from *Elves vs. Goblins* that I frankly don't see any upside in. I've played more than my fair share of casual **Magic** games (it's a valuable viewpoint I contribute to the collective **Magic** R&D hive mind), and *not once* can I recall an Extended-legality check from our games. The unwritten rules from my casual groups were:

*   You can't play more than 4 of one card except basic lands. (The basic deckbuilding rule of Magic that promotes variance.)
*   You can't play with a card that the group has collectively banned (frequently [Armageddon](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Armageddon) and its ilk).

Based on this, I appealed the legality requirement. The verdict came down from the heavens in favor, and that's why *Jace vs. Chandra* isn't Extended-legal.

The alternate arts were tackled early due to art commissioning requirements. As for the exact cards, we tried to leave ourselves leeway. The team settled on [Incinerate](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incinerate) and [Seal of Fire](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seal+of+Fire) for Chandra, locking in [Seal of Fire](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seal+of+Fire) because the art would depict an actual "seal" like its previous artworks. Jace was a left a bit more open-ended, with "a card drawing spell" and "a counterspell" locked in.

### Playtesting

I began playtesting with prototype *Jace vs. Chandra* decks. The panging thought in my brain was always, "If I were [Jace Beleren](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jace+Beleren) and I knew [Chandra Nalaar](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chandra+Nalaar) was trying to kill me, what creatures would I summon? What spells would I cast?"

Jace would summon and cast:

*   [Narwhal](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Narwhal)
*   [Blue Elemental Blast](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blue+Elemental+Blast)
*   [Ether Well](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ether+Well)

Chandra answered the question similarly:

*   [Guma](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Guma)
*   [Red Elemental Blast](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Red+Elemental+Blast)
*   [Parch](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Parch)

**Magic** is filled with these kinds of cards, and "metagaming" is the natural inclination for anyone who knows what their opponent will bring to the table. See *Jace vs. Chandra* developer Erik "Evil" Lauer's article [The Role of Hate](https://web.archive.org/web/20081103000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/10), which discusses color hosers in detail. Note that we would never put [Chill](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chill) or [Boil](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Boil) into these decks, as those two cards are far more powerful in this matchup than Jace or Chandra could ever hope to be, even more powerful than every other card in the game. In fact, the only usable hosers I found were [Ether Well](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ether+Well) and [Parch](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Parch).

<table><tbody><tr><td><div><div><img alt="Narwhal" src="http://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Narwhal"></div></div></td><td><div><div><img alt="Guma" src="http://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Guma"></div></div></td></tr></tbody></table>

However, playtesting revealed that even [Guma](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Guma) and [Narwhal](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Narwhal) were invincible, unstoppable clocks that would require [Bottle Gnomes](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bottle+Gnomes) or [Moonglove Extract](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Moonglove+Extract)s in both decks as answers.

The intermediate decklists for *Jace vs. Chandra* are almost unrecognizable. Here's a few of the more whimsical cards that were cut in playtesting:

**Jace**

*   [Belltower Sphinx](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Belltower+Sphinx)
*   [Millstone](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Millstone)
*   [Elixir of Vitality](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Elixir+of+Vitality)

**Chandra**

*   [Searing Touch](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Searing+Touch)
*   [Firecat Blitz](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firecat+Blitz)

I found these cards fantastically fun, but they were ultimately purged during "The Great Powering Up" of both the Jace deck and the Chandra deck. (What can I do, The Pit is full of spikes!) Jace received a smattering of morph creatures like [Wall of Deceit](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wall+of+Deceit) to convey his illusion magic and a complement in secret red hoser [Spire Golem](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spire+Golem). Chandra's got a raw power-level upgrade with [Flametongue Kavu](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Flametongue+Kavu) as well as her own sideways blue hoser in [Flamekin Brawler](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Flamekin+Brawler). All in all, Erik Lauer did an exceptional job developing the back-and-forth game play of these decks even at their increased power level.

The Chandra deck ultimately crossed the finish line as "the attack deck."

<section class="archive-deck" data-deck id="chandras_deck">
<h2>Chandra's Deck</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChandra%5D+%5BNalaar%5D">Chandra Nalaar</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Creature (20)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlamekin%5D+%5BBrawler%5D">Flamekin Brawler</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFireslinger%5D">Fireslinger</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSoulbright%5D+%5BFlamekin%5D">Soulbright Flamekin</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyre%5D+%5BCharger%5D">Pyre Charger</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSlith%5D+%5BFirewalker%5D">Slith Firewalker</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlamewave%5D+%5BInvoker%5D">Flamewave Invoker</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInner-Flame%5D+%5BAcolyte%5D">Inner-Flame Acolyte</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlametongue%5D+%5BKavu%5D">Flametongue Kavu</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFurnace%5D+%5BWhelp%5D">Furnace Whelp</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRakdos%5D+%5BPit%5D+%5BDragon%5D">Rakdos Pit Dragon</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIngot%5D+%5BChewer%5D">Ingot Chewer</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOxidda%5D+%5BGolem%5D">Oxidda Golem</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChartooth%5D+%5BCougar%5D">Chartooth Cougar</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHostility%5D">Hostility</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (6)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFirebolt%5D">Firebolt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCone%5D+%5Bof%5D+%5BFlame%5D">Cone of Flame</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFireball%5D">Fireball</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDemonfire%5D">Demonfire</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (6)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIncinerate%5D">Incinerate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMagma%5D+%5BJet%5D">Magma Jet</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlame%5D+%5BJavelin%5D">Flame Javelin</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFireblast%5D">Fireblast</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSeal%5D+%5Bof%5D+%5BFire%5D">Seal of Fire</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKeldon%5D+%5BMegaliths%5D">Keldon Megaliths</a></li>
<li data-quantity="24"><span class="archive-deck-quantity">24</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Chandra's creatures are the better attackers mostly because of their "[Firebreathing](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firebreathing)" abilities ("![Red mana](/assets/mana/red.svg): This creature gets +1/+0 until end of turn."), making each of them individually dangerous. Coupled with a high curve, Chandra is more than capable of utilizing six or more [Mountain](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mountain)s of mana each turn for good effect. Chandra also has the largest blowout potential with [Hostility](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hostility) into Fireblast, creating 18 power of haste combat damage out of nowhere. Her [Keldon Megaliths](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Keldon+Megaliths) is an intentional unsolvable threat. [Chandra Nalaar](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chandra+Nalaar) herself is a very dangerous board controller that will quickly take over the game (my personal favorite planeswalker design).

By contrast, the Jace deck ended up being "the defense deck."

<section class="archive-deck" data-deck id="jaces_deck">
<h2>Jace's Deck</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJace%5D+%5BBeleren%5D">Jace Beleren</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Creature (23)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMartyr%5D+%5Bof%5D+%5BFrost%5D">Martyr of Frost</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFathom%5D+%5BSeer%5D">Fathom Seer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVoidmage%5D+%5BApprentice%5D">Voidmage Apprentice</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWall%5D+%5Bof%5D+%5BDeceit%5D">Wall of Deceit</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWillbender%5D">Willbender</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBottle%5D+%5BGnomes%5D">Bottle Gnomes</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMan-o%27-War%5D">Man-o'-War</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOphidian%5D">Ophidian</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFledgling%5D+%5BMawcor%5D">Fledgling Mawcor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWaterspout%5D+%5BDjinn%5D">Waterspout Djinn</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMulldrifter%5D">Mulldrifter</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAir%5D+%5BElemental%5D">Air Elemental</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGuile%5D">Guile</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRiftwing%5D+%5BCloudskate%5D">Riftwing Cloudskate</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpire%5D+%5BGolem%5D">Spire Golem</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrine%5D+%5BElemental%5D">Brine Elemental</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BQuicksilver%5D+%5BDragon%5D">Quicksilver Dragon</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BErrant%5D+%5BEphemeron%5D">Errant Ephemeron</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAncestral%5D+%5BVision%5D">Ancestral Vision</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (9)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDaze%5D">Daze</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCounterspell%5D">Counterspell</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRepulse%5D">Repulse</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFact%5D+%5Bor%5D+%5BFiction%5D">Fact or Fiction</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGush%5D">Gush</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCondescend%5D">Condescend</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMind%5D+%5BStone%5D">Mind Stone</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (24)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTerrain%5D+%5BGenerator%5D">Terrain Generator</a></li>
<li data-quantity="23"><span class="archive-deck-quantity">23</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Other (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=Aethersnipe">Aethersnipe</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Jace's creatures are the better defenders by miles. Jace's game play against Chandra largely consists of fortifying a stable defense then electing a solitary flyer or [Guile](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Guile) to play offense before a stray [Fireball](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fireball) or [Cone of Flame](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cone+of+Flame) fries your best-laid plans. Card drawing is in your favor but you are burdened with the necessity of finding suitable answers for Chandra's questions, or else a seemingly innocuous [Flamekin Brawler](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Flamekin+Brawler) will melt your life total. [Jace Beleren](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jace+Beleren) himself is about as meek as he could be against Chandra's burn suite, but I've used his +2 ability first to good effect to pull him out of burn range.

### Alternate Art

*Jace vs. Chandra* comes with six new illustrations from **Magic** artists Kev Walker, Jason Chan, Matt Cavotta, Steve Prescott, and Christopher Moeller.

Here we see [Jace Beleren](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jace+Beleren) the planeswalker, uncowled and illusion-ready:

![](https://i.ormos.uk/5a/c9/5ac9a2fd51f5d4715e7a74a6166f1a4de1c411fb3164b6f159f43481f245fe15.jpg)*Art by Kev Walker*  

Next is [Chandra Nalaar](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chandra+Nalaar) with her signature fire-imbued gauntlets, goggles, and crimson locks:

![](https://i.ormos.uk/0e/43/0e430cd44e86da2a839e6616acf45f0a9cfbf39fc38fa0fa8ab20d2015fe6869.jpg)*Art by Kev Walker*  

The final resting place for the "Jace drawing cards" alternate art was [Fact or Fiction](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fact+or+Fiction):

![](https://i.ormos.uk/7c/ae/7caea6c14519cbeda376fe7b0f84e2a5942a756db61c1c58530ab9147220e7d0.jpg)*Yes, Matt Cavotta is being groan-inducingly funny.*  

As promised, here was see Chandra laying down a [Seal of Fire](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seal+of+Fire) for Jace to walk into:

![](https://i.ormos.uk/9b/21/9b21e6abe3b37ddb637b6a90da2c6f953f42dcded0b0bd4cd88c79cd5b6a8120.jpg)*Art by Christopher Moeller*  

And finally here they are fighting with [Incinerate](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incinerate) and [Counterspell](https://web.archive.org/web/20081103000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Counterspell), respectively, in a semi-connected panoramic action shot. You actually get two of each of these in *Jace vs. Chandra* (a blessing from Erik Lauer).

![](https://i.ormos.uk/e8/5b/e85bb337c75d94d43621402159f6032683d78f60c1e625d86d38990c1cad1da3.jpg)*Incinerate Art by Steve Prescott, Counterspell Art by Jason Chan*  

### Conclusion

And that's how *Duel Decks: Jace vs. Chandra* came into being. If you weren't a fan of Jace or Chandra before, I can only hope that my reminiscing and primitive salesmanship skills have at least given you second thoughts. As a "bling bling matters" player, I've already put these promotional alternate art cards into my Elder Dragon Highlander decks.

Not to give anything away, but *Jace vs. Chandra* is evidence that we could do more planeswalker-themed *Duel Decks* in the future. Maybe someday Chandra will fight an ice-themed planeswalker, and my ultimate wish will come true: a Fire in Chandra's deck and an Ice in the other.

![](https://i.ormos.uk/85/a8/85a87c1be96da00770e34f41a26cd734bff01dccc3a2c3f29d1ebb3ce1b1fb6b.jpg)