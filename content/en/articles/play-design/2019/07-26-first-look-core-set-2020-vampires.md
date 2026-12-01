---
id: xdgf2ttr
kind: article
lang: en
path: /en/articles/play-design/2019/07-26-first-look-core-set-2020-vampires
title: 'First Look: Core Set 2020 Vampires'
published: '2019-07-26'
column_slug: play-design
column: Play Design
authors:
- slug: andrew-brown-f7ed0296
  name: Andrew Brown
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    lang_detected: en
    capture_id: 1133863
    url: https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    captured_at: '2020-11-07 23:02:08+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    lang_detected: en
    capture_id: 1133863
    url: https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    captured_at: '2020-11-07 23:02:08+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    lang_detected: en
    capture_id: 1133863
    url: https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    captured_at: '2020-11-07 23:02:08+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    lang_detected: en
    capture_id: 1133863
    url: https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
    captured_at: '2020-11-07 23:02:08+00'
    rule: url.article_section
sources:
- document_id: xdgf2ttr
  url: https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
  page_key: magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
  lang: en
  template: drupal
  captured_at: '2020-11-07 23:02:08+00'
  capture_id: 1133863
  wayback_url: https://web.archive.org/web/20201107230208id_/https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: xdgf2ttr
  capture_id: 1133863
  url: https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
  wayback_url: https://web.archive.org/web/20201107230208id_/https://magic.wizards.com/en/articles/archive/play-design/first-look-core-set-2020-vampires-2019-07-26
  captured_at: '2020-11-07 23:02:08+00'
  template: drupal
  sha256: 23239635fac02f369aaeafeccc9d2e63885f2374a11c7187c591501d129f1aab
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 5
---
Welcome to First Look! This is a repeating column every quarterly release (similar to the M-Files) where Play Design will share decklists and their thought processes from the [Future Future League](/en/articles/play-design/2017/07-07-designing-hour-of-devastation-cards-to-meet-ffl-goals) focus period of the most recent set. The FFL focus period is the three months during set design where we handle most of the competitive balance tweaks to the card file.

Today, I'll be going in depth in how we got to the printed versions of [Knight of the Ebon Legion](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion) and [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord), and going through our attempts to make Vampires a fun and competitive deck.

# Eighth-Set Standard Perils

*Core Set 2020* being the eighth set introduced into the Standard environment provides some interesting challenges for us. The more cards in the environment, generally the higher the power level and more opportunities for combos and synergies. It's tough to make generically powerful cards in the eighth set, as for them to hit Standard they must beat out a lot of competition. This makes it harder for the set after it to add fun and strong cards as the environment shrinks because of rotation. Competing for deck slots in a five-set environment is very different than in an eight-set environment.

One strategy we use to get around this is make cards that synergize with the cards from previous years. One of the most successful examples of this was the Blue-Red Thopters deck from *Magic Origins*. *Magic Origins* introduced cards such as [Chief of the Foundry](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chief+of+the+Foundry), [Pia and Kiran Nalaar](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pia+and+Kiran+Nalaar), and [Whirler Rogue](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Whirler+Rogue) to combine with [Ornithopter](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ornithopter), [Ensoul Artifact](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ensoul+Artifact), and [Springleaf Drum](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Springleaf+Drum). Blue-Red Thopters was an explosive deck that took the metagame by storm on release but fluctuated up and down in popularity once players figured out how to adapt to it. (My testing team for Pro Tour *Magic Origins* had the Blue-Red Thopters deck, but I still played Blue-Black Control . . . many regrets.)

# Vamping Up the Vampires

With that in mind, we set out with the goal of making Vampires a fun and exciting deck for Standard. Given the set space in M20, we had two card slots to work with to accomplish that goal. The final cards that we ended up on were [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord) and [Knight of the Ebon Legion](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion).

One of the first things we did was look at the existing pool of Vampire cards and identify holes or problems with their baseline strategy. The two problems we felt most necessary to address were that too much power was locked up in high converted mana cost creatures and that there weren't any powerful mana sinks. [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord) allows the top of the curve to get into play ahead of schedule, and [Knight of the Ebon Legion](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion) is a meaningful mana sink for the later game.

# The Beginnings of the Knight of the Ebon Legion

The initial goal for this design was to be an aggressively slanted card that specifically synergized with [Adanto Vanguard](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Adanto+Vanguard). Our first design started out at this:

2B  
 Creature — Vampire Knight  
 At the beginning of your end step, if a player lost 4 or more life this turn, put a +1/+1 counter on each creature you control.  
 3/2

After some playtesting, we found that even though it accomplished the above stated goals, it was too snowball-y on the play and should be changed. As a three-drop, it was also pushing out cards we wanted to play such as [Mavren Fein, Dusk Apostle](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mavren+Fein%2C+Dusk+Apostle) and [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord). With those findings in mind, we tried this next:

B  
 Creature — Vampire Knight  
 2B: [Knight of the Ebon Legion](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion) gets +3/+3 and gains menace until end of turn.  
 At the beginning of your end step, if a player lost 4 or more life this turn, put a +1/+1 counter on [Knight of the Ebon Legion](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion) and you gain 2 life.  
 1/1

Playtesting of this version yielded more positive results. We enjoyed the interaction with [Adanto Vanguard](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Adanto+Vanguard) being more toned down and loved the addition of a mana sink in the deck. In the environment, we were finding that [Goblin Chainwhirler](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Chainwhirler) was too brutal against the deck and menace wasn't the right keyword on an instant-speed activation. With that in mind, we added a point of toughness, changed menace to deathtouch, then took off the life gain as a balance compensation. Then after playing with those changes, we were happy to give it our final Play Design stamp of approval.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Knight+of+the+Ebon+Legion)](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion)

# Starting on Sorin, Imperious Bloodlord

Sorin was a tough one, it took us a lot of iterations and number tweaking to end up at his final set of abilities. It was nearly like pulling fangs . . . anyways. Here's the first version we tried:

3B  
 +2: Up to one target creature you control gains deathtouch and lifelink until end of turn. If it's a Vampire, put a +1/+1 counter on it.  
 -2: You may put a Vampire creature card from your hand onto the battlefield.  
 -7: You get an emblem with "Whenever you gain life, each opponent loses that much life."  
 4

We learned a lot from testing this version of Sorin. We enjoyed the play pattern on the plus ability making combat interesting and the -2 getting expensive Vampires into play. The main problem with this design was that once you chose an ability, you were likely locked into using the same ability again. -2ing would make [Champion of Dusk](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Champion+of+Dusk) draw into more Sorins and Vampires, which would encourage a -2 on the next turn and then playing a new Sorin. Once the +2 ability was used, building to the ultimate was too often more powerful than using the -2. Those play-pattern issues also made the card feel and play less like a planeswalker. With those findings in mind, we changed the design to three mana and looked for a different ability other than an ultimate. That got us to this:

2B  
 +1: Up to one target creature you control gains deathtouch and lifelink until end of turn. If it's a Vampire, put a +1/+1 counter on it.  
 ???????????????????  
 -3: You may put a Vampire creature card from your hand onto the battlefield.  
 4

When looking for a new ability, we asked ourselves "What angle can we give Vampires that Mono-White Aggro doesn't have?" Mono-White Aggro's weakness is generally closing when the opponent has stabilized the board. We opted for something that could close out the game if the opponent was at a low enough life total, and ended up with [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord)'s second plus ability, "+1: You may sacrifice a Vampire. When you do, [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord) deals 3 damage to any target and you gain 3 life."

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sorin%2C+Imperious+Bloodlord)](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord)

To wrap things up on the Vampires, here is one of the many configurations of Vampires that we tried out to test [Knight of the Ebon Legion](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Knight+of+the+Ebon+Legion) and [Sorin, Imperious Bloodlord](https://web.archive.org/web/20190726000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sorin%2C+Imperious+Bloodlord):

<section class="archive-deck" data-deck id="abros_toolbox_sorin">
<h2>Abro's Toolbox Sorin</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSorin,%5D+%5BImperious%5D+%5BBloodlord%5D">Sorin, Imperious Bloodlord</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Creature (24)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForerunner%5D+%5Bof%5D+%5Bthe%5D+%5BLegion%5D">Forerunner of the Legion</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAdanto%5D+%5BVanguard%5D">Adanto Vanguard</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMavren%5D+%5BFein,%5D+%5BDusk%5D+%5BApostle%5D">Mavren Fein, Dusk Apostle</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKnight%5D+%5Bof%5D+%5Bthe%5D+%5BEbon%5D+%5BLegion%5D">Knight of the Ebon Legion</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChampion%5D+%5Bof%5D+%5BDusk%5D">Champion of Dusk</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLegion%5D+%5BLieutenant%5D">Legion Lieutenant</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCruel%5D+%5BCelebrant%5D">Cruel Celebrant</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPitiless%5D+%5BPontiff%5D">Pitiless Pontiff</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVona,%5D+%5BButcher%5D+%5Bof%5D+%5BMagan%5D">Vona, Butcher of Magan</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (7)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BConclave%5D+%5BTribunal%5D">Conclave Tribunal</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLegion%5D+%5BLanding%5D">Legion's Landing</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGodless%5D+%5BShrine%5D">Godless Shrine</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsolated%5D+%5BChapel%5D">Isolated Chapel</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5Bof%5D+%5BSilence%5D">Temple of Silence</a></li>
<li data-quantity="6"><span class="archive-deck-quantity">6</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

I wanted to write about all the iterations that it took to get the Vampires deck to a fun and competitive level. But that goal conflicts with the original goal of this article which is to post decklists that we built during the making of M20. To compensate, here are my favorite decks that fall more into the "brew" category.

<section class="archive-deck" data-deck id="michael_majorss_sai_forge">
<h2>Michael Majors's Sai Forge</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (8)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRenowned%5D+%5BWeaponsmith%5D">Renowned Weaponsmith</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSai,%5D+%5BMaster%5D+%5BThopterist%5D">Sai, Master Thopterist</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (26)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBolas%5D+%5BCitadel%5D">Bolas's Citadel</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOrazca%5D+%5BRelic%5D">Orazca Relic</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNavigator%5D+%5BCompass%5D">Navigator's Compass</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BManifold%5D+%5BKey%5D">Manifold Key</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFountain%5D+%5Bof%5D+%5BRenewal%5D">Fountain of Renewal</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMystic%5D+%5BForge%5D">Mystic Forge</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGilded%5D+%5BLotus%5D">Gilded Lotus</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMox%5D+%5BAmber%5D">Mox Amber</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGift%5D+%5Bof%5D+%5BParadise%5D">Gift of Paradise</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BZhalfirin%5D+%5BVoid%5D">Zhalfirin Void</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5Bof%5D+%5BMystery%5D">Temple of Mystery</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatery%5D+%5BGrave%5D">Watery Grave</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBreeding%5D+%5BPool%5D">Breeding Pool</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

<section class="archive-deck" data-deck id="michael_majorss_red-white_bag">
<h2>Michael Majors's Red-White Bag</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (7)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCavalier%5D+%5Bof%5D+%5BFlame%5D">Cavalier of Flame</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArclight%5D+%5BPhoenix%5D">Arclight Phoenix</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (11)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCrash%5D+%5BThrough%5D">Crash Through</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCathartic%5D+%5BReunion%5D">Cathartic Reunion</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFinale%5D+%5Bof%5D+%5BPromise%5D">Finale of Promise</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDeafening%5D+%5BClarion%5D">Deafening Clarion</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (13)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJaya%5D+%5BGreeting%5D">Jaya's Greeting</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BStrike%5D">Lightning Strike</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHeartwarming%5D+%5BRedemption%5D">Heartwarming Redemption</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJustice%5D+%5BStrike%5D">Justice Strike</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBag%5D+%5Bof%5D+%5BHolding%5D">Bag of Holding</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCryptic%5D+%5BCaves%5D">Cryptic Caves</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSacred%5D+%5BFoundry%5D">Sacred Foundry</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BClifftop%5D+%5BRetreat%5D">Clifftop Retreat</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5Bof%5D+%5BTriumph%5D">Temple of Triumph</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

<section class="archive-deck" data-deck id="abros_scapeshift_aggro">
<h2>Abro's Scapeshift Aggro</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (24)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKitesail%5D+%5BFreebooter%5D">Kitesail Freebooter</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRavenous%5D+%5BChupacabra%5D">Ravenous Chupacabra</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDread%5D+%5BShade%5D">Dread Shade</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGraveyard%5D+%5BMarshal%5D">Graveyard Marshal</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsareth%5D+%5Bthe%5D+%5BAwakener%5D">Isareth the Awakener</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDread%5D+%5BPresence%5D">Dread Presence</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCavalier%5D+%5Bof%5D+%5BNight%5D">Cavalier of Night</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScapeshift%5D">Scapeshift</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (5)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDisfigure%5D">Disfigure</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVraska%5D+%5BContempt%5D">Vraska's Contempt</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArguel%5D+%5BBlood%5D+%5BFast%5D">Arguel's Blood Fast</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5Bof%5D+%5BMalady%5D">Temple of Malady</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWoodland%5D+%5BCemetery%5D">Woodland Cemetery</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOvergrown%5D+%5BTomb%5D">Overgrown Tomb</a></li>
<li data-quantity="13"><span class="archive-deck-quantity">13</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

<section class="archive-deck" data-deck id="abros_loopy_reanimator">
<h2>Abro's Loopy Reanimator</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (18)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScholar%5D+%5Bof%5D+%5Bthe%5D+%5BAges%5D">Scholar of the Ages</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGorging%5D+%5BVulture%5D">Gorging Vulture</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BYarok%5D+%5BFenlurker%5D">Yarok's Fenlurker</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVilis,%5D+%5BBroker%5D+%5Bof%5D+%5BBlood%5D">Vilis, Broker of Blood</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCavalier%5D+%5Bof%5D+%5BNight%5D">Cavalier of Night</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTomebound%5D+%5BLich%5D">Tomebound Lich</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (12)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChart%5D+%5Ba%5D+%5BCourse%5D">Chart a Course</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBlood%5D+%5Bfor%5D+%5BBones%5D">Blood for Bones</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEnter%5D+%5Bthe%5D+%5BGod-Eternals%5D">Enter the God-Eternals</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BConnive%5D+%5B&amp;%5D+%5BConcoct%5D">Connive // Concoct</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (5)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBlink%5D+%5Bof%5D+%5Ban%5D+%5BEye%5D">Blink of an Eye</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDisfigure%5D">Disfigure</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTyrant%5D+%5BScorn%5D">Tyrant's Scorn</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDismal%5D+%5BBackwater%5D">Dismal Backwater</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatery%5D+%5BGrave%5D">Watery Grave</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDrowned%5D+%5BCatacomb%5D">Drowned Catacomb</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="10"><span class="archive-deck-quantity">10</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

I'll be back once *Throne of Eldraine* rolls around to share some of my favorite Future Future League decks from the ELD FFL focus period. In the meantime, I'll be at most West Coast (best coast) *Magic* events. Come say hi!

—Abro  
[@Murk\_Lurker](http://www.twitter.com/Murk_Lurker)