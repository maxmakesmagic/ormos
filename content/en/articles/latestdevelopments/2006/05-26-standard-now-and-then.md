---
id: 06wzz5cy
kind: article
lang: en
path: /en/articles/latestdevelopments/2006/05-26-standard-now-and-then
title: 'Standard: Now and Then'
published: '2006-05-26'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: aaronforsythe
  name: Aaron Forsythe
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    lang_detected: en
    capture_id: 734980
    url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    captured_at: '2022-08-13 23:34:49+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    lang_detected: en
    capture_id: 734980
    url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    captured_at: '2022-08-13 23:34:49+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    lang_detected: en
    capture_id: 734980
    url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    captured_at: '2022-08-13 23:34:49+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    lang_detected: en
    capture_id: 734980
    url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
    captured_at: '2022-08-13 23:34:49+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - 2fd50vg7
  - qmwyh0p2
sources:
- document_id: 06wzz5cy
  url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
  page_key: magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
  lang: en
  template: drupal
  captured_at: '2022-08-13 23:34:49+00'
  capture_id: 734980
  wayback_url: https://web.archive.org/web/20220813233449id_/https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
- document_id: 2fd50vg7
  url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26-0
  page_key: magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26-0
  lang: en
  template: drupal
  captured_at: '2021-10-28 17:11:50+00'
  capture_id: 734981
  wayback_url: https://web.archive.org/web/20211028171150id_/https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26-0
- document_id: qmwyh0p2
  url: http://wizards.com/default.asp?x=mtgcom/daily/af120
  page_key: wizards.com/default.asp?x=mtgcom/daily/af120
  lang: en
  template: classic_asp
  captured_at: '2007-10-23 00:23:56+00'
  capture_id: 1926139
  wayback_url: https://web.archive.org/web/20071023002356id_/http://wizards.com/default.asp?x=mtgcom/daily/af120
- document_id: qmwyh0p2
  url: http://www.wizards.com/default.asp?x=mtgcom/daily/af120&=RSS-MTGCOM
  page_key: wizards.com/default.asp?=RSS-MTGCOM&x=mtgcom/daily/af120
  lang: en
  template: classic_asp
  captured_at: '2007-10-09 14:01:42+00'
  capture_id: 1260893
  wayback_url: https://web.archive.org/web/20071009140142id_/http://www.wizards.com/default.asp?x=mtgcom/daily/af120&=RSS-MTGCOM
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: 06wzz5cy
  capture_id: 734980
  url: https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
  wayback_url: https://web.archive.org/web/20220813233449id_/https://magic.wizards.com/en/articles/archive/latest-developments/standard-now-and-then-2006-05-26
  captured_at: '2022-08-13 23:34:49+00'
  template: drupal
  sha256: 46e342b885e3459c7cfba591956e1348a5b1ea40f8ab2b204d6fbfba7f89871e
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 7
---
Whenever a big Standard tournament like Regionals happens, I can't wait to see all the new decklists, as are most fans of the format. Of course, most people are trying to get an accurate read of what the metagame will look like going forward, but I'm interested in how R&D did with their own internal metagame a year ago.

Below I'm going to compare seven decks that finished highly (second or better) in Regionals this year with their vague analogues from the R&D labs—the “Future Future League”—of a year ago, when Guildpact and Dissension were in development.

A reminder about what we try to do as developers: The FFL wants to understand future metagames in a general sense. We want to know what colors are powerful and which are weak, how many cards each set looks to be contributing to the environment, and what we'll need to push in future sets to shake things up or balance them out. To that end, we build and play tons and tons of decks, of which the seven I chose are but a small sampling.

We generally come close to what ends up really happening a year later once the cards hit the streets. For example, we knew that Zoo and Gruul beats would be defining decks, but we never made a great “[Steam Vents](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Steam+Vents)” deck at all—we couldn't tweak the numbers quite right, and didn't try the Urzatron in two-color builds. We had “Ghost Husk” pegged as a major player for the Orzhov, but couldn't get our [Early Harvest](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Early+Harvest) combo decks to be consistent enough. In every case, *the decks that you took to Regionals were better than the decks we had internally*, so I wouldn't look to this column for much in the way of “tech” - instead look at it as a glimpse into the world of development. We walk a fine line—know too little, and the environment could be a train wreck; know too much and it feels hyper-engineered and “pre-built.”

I'll present the “real” deck first, and then follow it up with R&D's decklist pasted exactly as it appeared in our email folder where we collect competitive deck ideas during development. Our decklists are full of playtest names and shorthand, but they'll give you an accurate view of how we communicate with one another. I'll follow up each R&D deck with some notes explaining our card choices and how our decks influenced how cards were printed.

### 1) Ghost Husk

<section class="archive-deck" data-deck id="brett_blackman">
<h2>Brett Blackman</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (25)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEight-and-a-Half-Tails%5D">Eight-and-a-Half-Tails</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsamaru,%5D+%5BHound%5D+%5Bof%5D+%5BKonda%5D">Isamaru, Hound of Konda</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKami%5D+%5Bof%5D+%5BAncient%5D+%5BLaw%5D">Kami of Ancient Law</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNantuko%5D+%5BHusk%5D">Nantuko Husk</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhost%5D+%5BCouncil%5D+%5Bof%5D+%5BOrzhova%5D">Ghost Council of Orzhova</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDark%5D+%5BConfidant%5D">Dark Confidant</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlagued%5D+%5BRusalka%5D">Plagued Rusalka</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOrzhov%5D+%5BPontiff%5D">Orzhov Pontiff</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCastigate%5D">Castigate</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMortify%5D">Mortify</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPromise%5D+%5Bof%5D+%5BBunrei%5D">Promise of Bunrei</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (23)</h4>
<ul>
<li data-quantity="6"><span class="archive-deck-quantity">6</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="5"><span class="archive-deck-quantity">5</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOrzhov%5D+%5BBasilica%5D">Orzhov Basilica</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCaves%5D+%5Bof%5D+%5BKoilos%5D">Caves of Koilos</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGodless%5D+%5BShrine%5D">Godless Shrine</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShizo,%5D+%5BDeath%5D+%5BStorehouse%5D">Shizo, Death's Storehouse</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEiganjo%5D+%5BCastle%5D">Eiganjo Castle</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMindslicer%5D">Mindslicer</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPithing%5D+%5BNeedle%5D">Pithing Needle</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCranial%5D+%5BExtraction%5D">Cranial Extraction</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWrath%5D+%5Bof%5D+%5BGod%5D">Wrath of God</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrave%5D+%5BPact%5D">Grave Pact</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShining%5D+%5BShoal%5D">Shining Shoal</a></li>
</ul>
</div>
</div>
</div>
</section>

“Ghost Husk”—Orzhov decks featuring [Nantuko Husk](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nantuko+Husk) and [Promise of Bunrei](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Promise+of+Bunrei)—were the big stars of Regionals. Many pundits call it the best deck because it is resilient, has good threat diversity, and can win out of nowhere.

Internally, our version of the deck was very good, winning a couple small tournaments. The following list features [Soul Warden](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Soul+Warden) as the one-drop of choice (over Isamaru) simply because the card is more “combo-riffic.”

**Wilt-Free Zone – FFL – Aaron Forsythe**

> 4 Jack Spicer  
>  4 Soul Warden  
>  4 Bob  
>  4 Hand of Cruelty  
>  1 Trent  
>  4 Pontiff  
>  4 Husk  
>  3 Ghost Council
> 
>  
> 
> 4 Jitte  
>  4 City of Kids
> 
>  
> 
> 1 Eiganjo  
>  1 Shizo  
>  4 Caves  
>  4 WB2  
>  6 Plains  
>  8 Swamp
> 
>  
> 
> SB  
>  4 Castigate  
>  3 Terashi's Grasp  
>  2 Shortfang  
>  2 Seize the Soul  
>  2 Darkblast  
>  2 Moratorium Stone

What's going on with that decklist:

![](https://i.ormos.uk/cd/9e/cd9ee9bc3219a04343b9dd5e69b5ef0711d92ebbb540788f7912c2a405dabc4e.jpg)  
*Some call her....Trent.*

1.   “Wilt-Free Zone” refers to the fact that this is an Orzhov deck without [Mortify](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mortify). The playtest names of [Putrefy](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Putrefy) and [Mortify](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mortify) were “Wither” and “Wilt” respectively, and this deck oddly didn't pack the latter. I believe my earlier attempts at this deck had Wilts instead of Jittes, as I figured I could handle opposing Jittes with all my sacrifice outlets. I ended up relenting and playing Jittes anyway. It's interesting to note that the real-world version of Ghost Husk played Mortifies but no Jittes.
2.   All the *Guildpact* Rusalkas had playtest names taken from the kids cartoon Xiaolin Showdown; Jack Spicer is [Plagued Rusalka](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Plagued+Rusalka).
3.   Everyone should know that “Bob” is [Dark Confidant](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Confidant), named after Bob Maher, Jr. Bob's mana cost was changed from BB to 1B so that decks like this one would be enabled.
4.   “Trent” is [Teysa, Orzhov Scion](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Teysa%2C+Orzhov+Scion). Her design name was “Trent, Goth Executioner.” I had no idea at the time that I was designing the card that was meant to be the *Guildpact* novel protagonist, which is why her abilities aren't a great match for her character.
5.   [Orzhov Pontiff](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orzhov+Pontiff) was an interesting card in development. It took us a long time to come up with an ability we liked for it (his art was commissioned based on a previous ability that wouldn't fit on a card). We eventually came up with a 1WB 2/1 that had haunt and did *both* of the Pontiff's current abilities instead of being modal. He got taken down a couple notches and still ended up being a powerful card.
6.   The Ghost Council used to cost zero mana to activate. He was really dumb. The funny thing is that we left him that way for a long time.
7.   I had several versions of this deck that featured multiple copies of [Belfry Spirit](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Belfry+Spirit). Hence, the Spirit's mana cost was increased from 2WW to 3WW. As you can imagine, he was ridiculous at four mana.
8.   “City of Kids” is shorthand for [Promise of Bunrei](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Promise+of+Bunrei)'s playtest name—“City of Lost Children.” The City was one of development's pet cards; we expected it to show up a lot in Standard. Until recently, it never really delivered. And yes, I had to find out the hard way that creative and/or templating made the tokens colorless. That's why there's only one Teysa left in the deck.
9.   “WB2” is shorthand for “white-black dual land that costs me two life,” otherwise known as [Godless Shrine](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Godless+Shrine). It is not [Orzhov Basilica](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orzhov+Basilica).
10.  [Grave-Shell Scarab](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grave-Shell+Scarab), [Firemane Angel](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firemane+Angel), [Soulless Revival](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Soulless+Revival), and [Life from the Loam](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Life+from+the+Loam) were all very heavily played internally, hence the [Moratorium Stone](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Moratorium+Stone)s in the 'board.

### 2) Zoo

<section class="archive-deck" data-deck id="caleb_parry">
<h2>Caleb Parry</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (58)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (20)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBurning-Tree%5D+%5BShaman%5D">Burning-Tree Shaman</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsamaru,%5D+%5BHound%5D+%5Bof%5D+%5BKonda%5D">Isamaru, Hound of Konda</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKird%5D+%5BApe%5D">Kird Ape</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSavannah%5D+%5BLions%5D">Savannah Lions</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatchwolf%5D">Watchwolf</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKami%5D+%5Bof%5D+%5BAncient%5D+%5BLaw%5D">Kami of Ancient Law</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (10)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChar%5D">Char</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BHelix%5D">Lightning Helix</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBathe%5D+%5Bin%5D+%5BLight%5D">Bathe in Light</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUmezawa%5D+%5BJitte%5D">Umezawa's Jitte</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSeal%5D+%5Bof%5D+%5BFire%5D">Seal of Fire</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStomping%5D+%5BGround%5D">Stomping Ground</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5BGarden%5D">Temple Garden</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKarplusan%5D+%5BForest%5D">Karplusan Forest</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBattlefield%5D+%5BForge%5D">Battlefield Forge</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSacred%5D+%5BFoundry%5D">Sacred Foundry</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEiganjo%5D+%5BCastle%5D">Eiganjo Castle</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrushland%5D">Brushland</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (13)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKami%5D+%5Bof%5D+%5BAncient%5D+%5BLaw%5D">Kami of Ancient Law</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBathe%5D+%5Bin%5D+%5BLight%5D">Bathe in Light</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGiant%5D+%5BSolifuge%5D">Giant Solifuge</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLoxodon%5D+%5BHierarch%5D">Loxodon Hierarch</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGiant%5D+%5BGrowth%5D">Giant Growth</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlames%5D+%5Bof%5D+%5Bthe%5D+%5BBlood%5D+%5BHand%5D">Flames of the Blood Hand</a></li>
</ul>
</div>
</div>
</div>
</section>

Zoo, popularized by Craig Jones at PT--Honolulu, seems to have outlasted “Heezy Street” (Gruul) as the beatdown deck of choice. With a fabulous suite of burn spells and a horde of super-efficient creatures, the deck can win blazingly fast.

Internally, lead developer Brian Schneider first put forth the idea that RGW beatdown had to be insane with *Guildpact*, even if the deck's mana did 14 damage to its controller. Paul Sottosanti built the “touchstone” version that we all used to bounce our other decks off of. If a deck couldn't hang with RGW, it probably wasn't a “real” deck.

**Three-Deuce – FFL – Paul Sottosanti**

> 4 Kird Ape  
>  4 Isamaru  
>  4 RG 3/3  
>  4 WG 3/3  
>  4 Jitte  
>  2 Baloth  
>  2 Kids  
>  4 Stone Rain  
>  4 Char  
>  4 Shambling City  
>  4 RG Land  
>  4 WG Land  
>  4 RW Land  
>  1 R Legend Land  
>  1 G Legend Land  
>  1 W Legend Land  
>  3 WG Pain  
>  2 RW Pain  
>  4 RG Pain  
>  ---  
>  3 Position  
>  4 Creeping Mold  
>  2 Naturalize  
>  3 Pink Bolt  
>  3 Terrarion

What's going on with that decklist:

1.  “RG 3/3” and “WG 3/3” are [Scab-Clan Mauler](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scab-Clan+Mauler) and [Watchwolf](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Watchwolf), obv.
2.  “Baloth” is [Loxodon Hierarch](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Loxodon+Hierarch), also obv. Note that most of these cards had real names by this point, but we generally take the path of least effort when writing decklists.
3.  “Kids” is, again, [Promise of Bunrei](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Promise+of+Bunrei) (I told you we liked it), and “[Stone Rain](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stone+Rain)” is, well, [Stone Rain](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stone+Rain). Paul's version wasn't as burn-heavy as the successful real-world Zoo builds; instead, it was more of a fast, disruptive, three-color beatdown deck. (“Three-Deuce” was the name of a popular RGW Extended deck that packed efficient creatures and disruptive elements.)
4.  “Shambling City” was going to be the name of [Rumbling Slum](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rumbling+Slum) until someone reminded Matt Cavotta that there was already a card named [Shambling Shell](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shambling+Shell) in the block. The Slums only lasted a week or so in the deck before they were replaced with the faster “Christmas Ants,” now known as [Giant Solifuge](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Solifuge).
5.  Why no [Burning-Tree Shaman](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Burning-Tree+Shaman)? Simple… it didn't exist yet. We created the Shaman relatively late in *Guildpact* development as a foil to some of *Kamigawa's* annoying hallmarks—[Sensei's Divining Top](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sensei%27s+Divining+Top), [Umezawa's Jitte](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Umezawa%27s+Jitte), and Meloku. Later versions of this deck contained the Shaman.
6.  In the sideboard you'll see “Position” and “Pink Bolt.” The former is [Glare of Subdual](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Glare+of+Subdual)—it has the name “Position” because it wasn't quite “[Opposition](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Opposition).” The latter is [Lightning Helix](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Helix), given this cute moniker because, well, red and white make pink.
7.  The [Terrarion](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Terrarion)s in the board are part of the “I'm scared of [Blood Moon](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blood+Moon)” package that Paul devised. The [Creeping Mold](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Creeping+Mold)s can up the number of LD spells to eight; we loved playing Karoos in the FFL and Paul frequently made us pay for it.

### 3) Graft

<section class="archive-deck" data-deck id="michael_s_catopano">
<h2>Michael S Catopano</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (25)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLlanowar%5D+%5BElves%5D">Llanowar Elves</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVinelasher%5D+%5BKudzu%5D">Vinelasher Kudzu</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWood%5D+%5BElves%5D">Wood Elves</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCytoplast%5D+%5BRoot-Kin%5D">Cytoplast Root-Kin</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlaxcaster%5D+%5BFrogling%5D">Plaxcaster Frogling</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKodama%5D+%5Bof%5D+%5Bthe%5D+%5BNorth%5D+%5BTree%5D">Kodama of the North Tree</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKeiga,%5D+%5Bthe%5D+%5BTide%5D+%5BStar%5D">Keiga, the Tide Star</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (10)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRemand%5D">Remand</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVoidslime%5D">Voidslime</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUmezawa%5D+%5BJitte%5D">Umezawa's Jitte</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBreeding%5D+%5BPool%5D">Breeding Pool</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BYavimaya%5D+%5BCoast%5D">Yavimaya Coast</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSimic%5D+%5BGrowth%5D+%5BChamber%5D">Simic Growth Chamber</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNovijen,%5D+%5BHeart%5D+%5Bof%5D+%5BProgress%5D">Novijen, Heart of Progress</a></li>
<li data-quantity="6"><span class="archive-deck-quantity">6</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
<li data-quantity="5"><span class="archive-deck-quantity">5</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVoidslime%5D">Voidslime</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpell%5D+%5BSnare%5D">Spell Snare</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlaxmanta%5D">Plaxmanta</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPithing%5D+%5BNeedle%5D">Pithing Needle</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNaturalize%5D">Naturalize</a></li>
</ul>
</div>
</div>
</div>
</section>

Some people call this deck “Critical Mass,” but because the (Gnarled) Mass has been removed for the new hotness—[Plaxcaster Frogling](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Plaxcaster+Frogling)—I'll stick to the simpler moniker “Graft.”

Internally, we had doubts as to whether or not Simic creature decks would be competitive in *Dissension* Standard, as we figured [Wrath of God](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wrath+of+God) was a great answer to every damage source the deck could muster. Of course, with ten counterspells to keep Wrath at bay, the deck turned out to be pretty darned good. Out versions were a little lighter on the counters… unless you're talking +1/+1 counters…

**Doubling Graft – FFL – Nate Heiss**

> 4 BOP  
>  4 Wood snake  
>  4 Troll  
>  4 Plaxcaster  
>  4 Shambler  
>  4 Scatter the Seeds  
>  4 Acorn Couatl  
>  4 Double Trouble  
>  4 Cytoshaping  
>  3 Instant 2/2 Kicker-untargetable-man  
>  4 U/G Karoo  
>  4 Tropical  
>  8 Forest  
>  5 Island

[![](http://gatherer.wizards.com/Handlers/Image.ashx?size=small&type=card&name=Patagia%20Viper)](https://web.archive.org/web/20060526000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Patagia%20Viper)  
*A.K.A Acorn Couatl*

What's going on with that decklist:

1.  “Wood Snake” was the design name for [Coiling Oracle](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Coiling+Oracle). It was a wanna-be [Sakura-Tribe Elder](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sakura-Tribe+Elder) (which was “Rampant Snake” here in development) with the size and stats of [Wood Sage](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wood+Sage), a little-known card from *Tempest*.
2.  There are twelve graft creatures here—four [Plaxcaster Frogling](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Plaxcaster+Frogling), four [Cytoplast Root-Kin](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cytoplast+Root-Kin) (which was “[Cytospawn Shambler](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cytospawn+Shambler)”), and four [Sporeback Troll](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sporeback+Troll). Say what? Ah, the Troll. The Troll originally cost just 1G, and at that cost, Nate was willing to put him in the “best two-mana creatures of all time” category. Combined with the Frogling, you could set up a board position where your creatures couldn't die in combat, and they couldn't be targeted outside of combat. (Frogling had an activation of 1 instead of 2 initially, which was incredibly frustrating to face.) We came to our senses eventually and swapped the costs on the Troll and [Aquastrand Spider](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Aquastrand+Spider).
3.  Other playtest names: “Acorn Couatl” was [Patagia Viper](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Patagia+Viper), “Double Trouble” was [Doubling Season](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Doubling+Season), and “Instant 2/2 Kicker-untargetable-man” was [Plaxmanta](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Plaxmanta). “Tropical” is short for [Tropical Island](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tropical+Island), which is what we called [Breeding Pool](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Breeding+Pool).
4.  [Cytoshape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cytoshape), at various points in its life, was (a) two mana, and (b) uncommon. Its power made us change the former, and Mark Gottlieb made us change the latter, as the card presented too many rules problems to be considered simple, regardless of how easy to read the text was. In Nate's deck it plays a lot like [Terminate](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Terminate)—when you 'Shape an opponent's guy into a graft creature, it becomes a 0/0 and dies.
5.  Wait a second… Where are the Jittes? The Melokus? Heck, the [Yavimaya Coast](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yavimaya+Coast)s? This is a block deck, built to test graft in the most un-diluted environment possible. This gives us a good sense of how powerful the deck and mechanic are going into the next block.

### 4) [Dovescape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape)

<section class="archive-deck" data-deck id="nick_eisel">
<h2>Nick Eisel</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (26)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWood%5D+%5BElves%5D">Wood Elves</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSakura-Tribe%5D+%5BElder%5D">Sakura-Tribe Elder</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBirds%5D+%5Bof%5D+%5BParadise%5D">Birds of Paradise</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLoxodon%5D+%5BHierarch%5D">Loxodon Hierarch</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrand%5D+%5BArbiter%5D+%5BAugustin%5D+%5BIV%5D">Grand Arbiter Augustin IV</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSimic%5D+%5BSky%5D+%5BSwallower%5D">Simic Sky Swallower</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIndrik%5D+%5BStomphowler%5D">Indrik Stomphowler</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPatron%5D+%5Bof%5D+%5Bthe%5D+%5BKitsune%5D">Patron of the Kitsune</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSelesnya%5D+%5BGuildmage%5D">Selesnya Guildmage</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShining%5D+%5BShoal%5D">Shining Shoal</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCongregation%5D+%5Bat%5D+%5BDawn%5D">Congregation at Dawn</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlare%5D+%5Bof%5D+%5BSubdual%5D">Glare of Subdual</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDovescape%5D">Dovescape</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (23)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5BGarden%5D">Temple Garden</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBreeding%5D+%5BPool%5D">Breeding Pool</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVitu-Ghazi,%5D+%5Bthe%5D+%5BCity-Tree%5D">Vitu-Ghazi, the City-Tree</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSelesnya%5D+%5BSanctuary%5D">Selesnya Sanctuary</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSimic%5D+%5BGrowth%5D+%5BChamber%5D">Simic Growth Chamber</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOkina,%5D+%5BTemple%5D+%5Bto%5D+%5Bthe%5D+%5BGrandfathers%5D">Okina, Temple to the Grandfathers</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEiganjo%5D+%5BCastle%5D">Eiganjo Castle</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrushland%5D">Brushland</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Other (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=Supply%2FDemand">Supply/Demand</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShining%5D+%5BShoal%5D">Shining Shoal</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlare%5D+%5Bof%5D+%5BSubdual%5D">Glare of Subdual</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCongregation%5D+%5Bat%5D+%5BDawn%5D">Congregation at Dawn</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDovescape%5D">Dovescape</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaith%5D+%5BFetters%5D">Faith's Fetters</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BViridian%5D+%5BShaman%5D">Viridian Shaman</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKodama%5D+%5Bof%5D+%5Bthe%5D+%5BNorth%5D+%5BTree%5D">Kodama of the North Tree</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BYosei,%5D+%5Bthe%5D+%5BMorning%5D+%5BStar%5D">Yosei, the Morning Star</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArashi,%5D+%5Bthe%5D+%5BSky%5D+%5BAsunder%5D">Arashi, the Sky Asunder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSilklash%5D+%5BSpider%5D">Silklash Spider</a></li>
</ul>
</div>
</div>
</div>
</section>

[![](https://i.ormos.uk/41/55/415541bfa2f5bc4e66ac441565d27c39c1e170e8a490a6be2177c53d2f1ff76b.jpg)](https://web.archive.org/web/20060526000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape)

I love Nick's deck. Nick had a keen eye for Constructed back when we'd play against each other in tournaments around Pittsburgh (*Tempest* / *Urza's Saga* days), but in recent years he's shifted his attention almost totally to Limited play. So I don't know if he's the inventor of this wacky masterpiece, but it wouldn't surprise me if he was.

[Grand Arbiter Augustin IV](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grand+Arbiter+Augustin+IV) and [Dovescape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape) are two cards that most people had a hard time nailing down. Was there a deck for them to go into? Do they spawn their own decks? Even here in R&D we could never quite find good homes for these cards, although we knew they were both very powerful. I'm glad that Nick found some place to feature both of them that looks like it works very well.

The following deck doesn't have all that much to do with Nick's deck, but it is an interesting concoction that was built to put [Dovescape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape) through the wringer. It actually did fairly well for me.

**Spells Alive! – FFL – Aaron Forsythe**

> 4 Spells Alive!  
>  4 GW Guildmage  
>  4 Baloth  
>  4 Pontiff  
>  4 BoP  
>  4 Chord of Calling  
>  1 Tolsimir  
>  4 Mortify  
>  2 Trophy Hunter  
>  1 Nullmage Shepherd  
>  4 Scatter  
>  Land

What's going on with this decklist:

1.  This is another block deck.
2.  “Spells Alive!”, a.k.a. [Dovescape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape), was five mana for a period of time. Many decks just scooped to the card, and those types of effects should be expensive.
3.  The goal here was to break the symmetry of [Dovescape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape) in as many ways as possible. Blue didn't offer many ways to do that, so I went with green and black instead. Tolsimir and [Selesnya Guildmage](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Selesnya+Guildmage) can make my doves bigger, and Pontiff and [Trophy Hunter](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Trophy+Hunter) can kill my opponents'.
4.  [Chord of Calling](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chord+of+Calling) is ridiculous with [Dovescape](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dovescape) in play… you can pay X mana+creatures to get X+3 more doves.
5.  The “Land” included multiple copies of Vitu-Ghazi.

### 5) Owl

<section class="archive-deck" data-deck id="alex_etzel">
<h2>Alex Etzel</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (5)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKami%5D+%5Bof%5D+%5Bthe%5D+%5BCrescent%5D+%5BMoon%5D">Kami of the Crescent Moon</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWalking%5D+%5BArchive%5D">Walking Archive</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (12)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSleight%5D+%5Bof%5D+%5BHand%5D">Sleight of Hand</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEye%5D+%5Bof%5D+%5BNowhere%5D">Eye of Nowhere</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BExhaustion%5D">Exhaustion</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (13)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRemand%5D">Remand</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEvacuation%5D">Evacuation</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBoomerang%5D">Boomerang</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSudden%5D+%5BImpact%5D">Sudden Impact</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (8)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEbony%5D+%5BOwl%5D+%5BNetsuke%5D">Ebony Owl Netsuke</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHowling%5D+%5BMine%5D">Howling Mine</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="10"><span class="archive-deck-quantity">10</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMikokoro,%5D+%5BCenter%5D+%5Bof%5D+%5Bthe%5D+%5BSea%5D">Mikokoro, Center of the Sea</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSteam%5D+%5BVents%5D">Steam Vents</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShivan%5D+%5BReef%5D">Shivan Reef</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAdarkar%5D+%5BWastes%5D">Adarkar Wastes</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEvacuation%5D">Evacuation</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThreads%5D+%5Bof%5D+%5BDisloyalty%5D">Threads of Disloyalty</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMagnivore%5D">Magnivore</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMeloku%5D+%5Bthe%5D+%5BClouded%5D+%5BMirror%5D">Meloku the Clouded Mirror</a></li>
</ul>
</div>
</div>
</div>
</section>

When I first saw “Owl” posted on a message board somewhere prior to Honolulu, I showed it to my coworkers and our reactions were generally the same: “This is really a deck?”

Internally, the closest we came was a goofy [Howling Mine](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Howling+Mine) Burn deck tossed together by Nate Heiss. It had the capability to catch other decks off guard, but I don't think we ever expected something like it to actually burst onto an unsuspecting metagame. I'm tempted to say we missed this deck internally, but to Nate's credit, I'll only call it a half-miss.

**Howling Butt – FFL – Nate Heiss**

> 1 10 at 10  
>  4 Lava Spike  
>  4 Gaze of Adamaro  
>  4 Frostling  
>  3 Adamaro  
>  4 Flames of the Blood Hand  
>  3 Kami of the Crescent Moon  
>  4 Cerebral Vortex  
>  4 Glacial Ray  
>  4 Volcanic Hammer  
>  4 Howling Mine  
>  4 Volcanic Island  
>  4 U/R Painland  
>  1 Mikokoro  
>  3 Island  
>  9 Mountain  
>  60
> 
> SB  
>  4 Pyroclasm  
>  4 Pithing Needle  
>  3 Blood Moon  
>  4 Geddon

What's going on with this deck:

1.  “Howling Butt” refers to [Kami of the Crescent Moon](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kami+of+the+Crescent+Moon), affectionately known as “The Butt.”
2.  This deck is clearly more focused on burn as opposed to full-hand tricks. After all, it doesn't even have [Ebony Owl Netsuke](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ebony+Owl+Netsuke), a card we didn't put much stock in for constructed play.
3.  “10 at 10” is [Hidetsugu's Second Rite](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hidetsugu%27s+Second+Rite). That Nate is full of wacky surprises.
4.  “Volcanic Island” is a nickname for [Steam Vents](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Steam+Vents), and “Geddon” in the sideboard is [Thoughts of Ruin](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Thoughts+of+Ruin).
5.  This deck was built to test [Cerebral Vortex](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cerebral+Vortex) during *Guildpact* development. The Vortex was a late add to the set when we had to kill a [Wheel of Fortune](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wheel+of+Fortune) variant.

### 6) Skies

<section class="archive-deck" data-deck id="robert_cuvelier">
<h2>Robert Cuvelier</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (29)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPride%5D+%5Bof%5D+%5Bthe%5D+%5BClouds%5D">Pride of the Clouds</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNinja%5D+%5Bof%5D+%5Bthe%5D+%5BDeep%5D+%5BHours%5D">Ninja of the Deep Hours</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAzorius%5D+%5BFirst-Wing%5D">Azorius First-Wing</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSuntail%5D+%5BHawk%5D">Suntail Hawk</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLantern%5D+%5BKami%5D">Lantern Kami</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsamaru,%5D+%5BHound%5D+%5Bof%5D+%5BKonda%5D">Isamaru, Hound of Konda</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLeonin%5D+%5BSkyhunter%5D">Leonin Skyhunter</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAzorius%5D+%5BGuildmage%5D">Azorius Guildmage</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAzorius%5D+%5BHerald%5D">Azorius Herald</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRemand%5D">Remand</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUmezawa%5D+%5BJitte%5D">Umezawa's Jitte</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlorious%5D+%5BAnthem%5D">Glorious Anthem</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (22)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAdarkar%5D+%5BWastes%5D">Adarkar Wastes</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMinamo,%5D+%5BSchool%5D+%5Bat%5D+%5BWater%5D+%5BEdge%5D">Minamo, School at Water's Edge</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHallowed%5D+%5BFountain%5D">Hallowed Fountain</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEiganjo%5D+%5BCastle%5D">Eiganjo Castle</a></li>
<li data-quantity="8"><span class="archive-deck-quantity">8</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAzorius%5D+%5BGuildmage%5D">Azorius Guildmage</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAzorius%5D+%5BHerald%5D">Azorius Herald</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCondemn%5D">Condemn</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhostway%5D">Ghostway</a></li>
</ul>
</div>
</div>
</div>
</section>

I'm really happy that this deck showed up. We figured Blue-White control would exist simply by virtue of us printing [Hallowed Fountain](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hallowed+Fountain), but we wanted to push another class of Azorius cards as well. Because the colors are 1-2 in flying, we figured a flying creature theme might work well. Looks like it did.

**Skies – FFL – Brian Schneider**

> 4 Pup  
>  4 Suntail Hawk  
>  4 Lantern Kami  
>  4 2/1 Flier  
>  4 Leonin Skyhunter  
>  4 Kami of Ancient Law  
>  2 U/W Guildmage (Ugh -- should be pro-black Bushido guy)  
>  2 Eight-and-a-Half-Tails  
>  4 Umezawa's Jitte  
>  4 Brainwave \*/\* Flier  
>  4 2/1 Unblockable gain 4 guy  
>  4 U/W  
>  4 U/W2  
>  4 Tendo Ice Bridge  
>  1 Eiganjo Castle  
>  7 Plains

What's going on with this deck:

1.  This was one of the first attempts at making Blue/White aggro. Our later versions were much better.
2.  Playtest names: “Pup” = Isamaru, “2/1 Flier” = [Mistral Charger](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mistral+Charger), “Brainwave \*/\* Flier” = [Pride of the Clouds](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pride+of+the+Clouds), “2/1 Unblockable gain 4 guy” = [Azorius Herald](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Azorius+Herald). Brainwave was the original name of forecast.
3.  [Pride of the Clouds](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pride+of+the+Clouds) was three mana (1WU) for a long time, and its forecast ability was five mana (3WU). In an attempt to make a “hallmark” forecast card, both numbers were reduced.

### 7) [Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire)

<section class="archive-deck" data-deck id="tommy_ashton">
<h2>Tommy Ashton</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (5)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKeiga,%5D+%5Bthe%5D+%5BTide%5D+%5BStar%5D">Keiga, the Tide Star</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMeloku%5D+%5Bthe%5D+%5BClouded%5D+%5BMirror%5D">Meloku the Clouded Mirror</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (14)</h4>
<ul>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyroclasm%5D">Pyroclasm</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWildfire%5D">Wildfire</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCompulsive%5D+%5BResearch%5D">Compulsive Research</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTidings%5D">Tidings</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDemonfire%5D">Demonfire</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (12)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BLeak%5D">Mana Leak</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRemand%5D">Remand</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRepeal%5D">Repeal</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (6)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIzzet%5D+%5BSignet%5D">Izzet Signet</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDimir%5D+%5BSignet%5D">Dimir Signet</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (23)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrza%5D+%5BTower%5D">Urza's Tower</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrza%5D+%5BPower%5D+%5BPlant%5D">Urza's Power Plant</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrza%5D+%5BMine%5D">Urza's Mine</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSteam%5D+%5BVents%5D">Steam Vents</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShivan%5D+%5BReef%5D">Shivan Reef</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMinamo,%5D+%5BSchool%5D+%5Bat%5D+%5BWater%5D+%5BEdge%5D">Minamo, School at Water's Edge</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAnnex%5D">Annex</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThreads%5D+%5Bof%5D+%5BDisloyalty%5D">Threads of Disloyalty</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHinder%5D">Hinder</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpell%5D+%5BSnare%5D">Spell Snare</a></li>
</ul>
</div>
</div>
</div>
</section>

[Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire) decks were a tough nut for us to crack. Historically, its power level has fluctuated between World Championship winning when it appeared in *Urza's Saga* to complete dud when it returned in *Seventh Edition*. When it came back in *Ninth Edition*, several decks that used it evolved, from Adrian Sullivan's Eminent Domain to Anton Jonsson's early [Magnivore](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Magnivore) versions, to recent Urzaton versions like Tommy's here.

In R&D, we messed around with Red/Green [Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire) for a long, long, time before Devin Low figured out how key [Annex](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Annex) was to the deck.

**UWR [Annex](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Annex)-[Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire) – FFL – Devin Low**

> 2 Mark of Eviction  
>  3 UR Signet  
>  3 RW Signet  
>  4 Ghostly Prison  
>  1 Copy Enchantment  
>  4 Annex  
>  4 Faith's Fetters  
>  2 Gifts Ungiven  
>  4 Dream Leash  
>  1 Meloku  
>  4 Confiscate  
>  1 Keiga  
>  1 Yosei  
>  1 Ryusei  
>  3 Wildfire  
>  38 spells
> 
> 22 lands  
>  3 RW Karoo  
>  3 UR Karoo  
>  3 RW Tapland  
>  3 UR Tapland  
>  4 UW Painland  
>  2 UR Painland  
>  2 RW Painland  
>  1 Plains  
>  1 Island

What's going on with this deck:

1.  [Ghostly Prison](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ghostly+Prison) was a card we played a ton, yet never caught on all that much in the real world. It works amazingly well in combination with [Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire) and [Annex](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Annex), but perhaps that's overkill.
2.  [Copy Enchantment](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Copy+Enchantment) works really powerfully with [Dream Leash](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dream+Leash); it lets you steal untapped permanents.
3.  Most of our [Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire) decks were Red/Green with [Rumbling Slum](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rumbling+Slum)s and Arashi in addition to Green acceleration. We certainly never had the Urzatron in a [Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire) deck. We did build a version of [Magnivore](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Magnivore)-[Wildfire](https://web.archive.org/web/20060526000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildfire), which [you can see here](https://web.archive.org/web/20060526000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/arcana/788).

And there you have it. Not bad guesses on our part…granted, I'm only highlighting the decks that we came close on. There are plenty of decks I could show you that never caught on, and there are plenty of Regionals decks that we didn't predict. But that's all part of the fun!

### Last Week's Polls

Do you watch the following Discovery Channel shows?

<table><tbody><tr><td><b>Show</b></td>&#10;			<td><b>Yes</b></td>&#10;			<td><b>%</b></td>&#10;			<td><b>No</b></td>&#10;			<td><b>%</b></td>&#10;			<td><b>Total</b></td>&#10;		</tr><tr><td>Mythbusters</td>&#10;			<td>6249</td>&#10;			<td>76.9%</td>&#10;			<td>1873</td>&#10;			<td>23.1%</td>&#10;			<td>8122</td>&#10;		</tr><tr><td>Monster Garage</td>&#10;			<td>1262</td>&#10;			<td>22.2%</td>&#10;			<td>4421</td>&#10;			<td>77.8%</td>&#10;			<td>5683</td>&#10;		</tr><tr><td>American Chopper</td>&#10;			<td>1509</td>&#10;			<td>27.1%</td>&#10;			<td>4060</td>&#10;			<td>72.9%</td>&#10;			<td>5569</td>&#10;		</tr><tr><td>I Shouldn't Be Alive</td>&#10;			<td>774</td>&#10;			<td>14.3%</td>&#10;			<td>4654</td>&#10;			<td>85.7%</td>&#10;			<td>5428</td>&#10;		</tr><tr><td>Extreme Engineering</td>&#10;			<td>1929</td>&#10;			<td>29.9%</td>&#10;			<td>4522</td>&#10;			<td>70.1%</td>&#10;			<td>6451</td>&#10;		</tr></tbody></table>

Through a bit of market research, we found out that Discovery Channel was popular within the *Magic*-playing demographic—something we didn't anticipate. We were curious as to what programs on that channel were popular.