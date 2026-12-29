---
id: 8q7kqaq7
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/10-21-the-m-files-kaladesh-part-2
title: 'The M-Files: Kaladesh, Part 2'
published: '2016-10-21'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    lang_detected: en
    capture_id: 727055
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    captured_at: '2017-01-12 13:30:34+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    lang_detected: en
    capture_id: 727055
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    captured_at: '2017-01-12 13:30:34+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    lang_detected: en
    capture_id: 727055
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    captured_at: '2017-01-12 13:30:34+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    lang_detected: en
    capture_id: 727055
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
    captured_at: '2017-01-12 13:30:34+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: 8q7kqaq7
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
  page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
  lang: en
  template: drupal
  captured_at: '2017-01-12 13:30:34+00'
  capture_id: 727055
  wayback_url: https://web.archive.org/web/20170112133034id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 8q7kqaq7
  capture_id: 727055
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
  wayback_url: https://web.archive.org/web/20170112133034id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-kaladesh-part-2-2016-10-21
  captured_at: '2017-01-12 13:30:34+00'
  template: drupal
  sha256: 34d1e664c7ec465d9a42265a3f7266ad466685f052811386f3786e329bc2e1cb
render_recovery: []
---
![](https://i.ormos.uk/f3/01/f3018baa62f83fc23b4e59a6effc51f0b187d6cbb4a479da437621d08afa8e79.jpg)

It's time once again to return to the M-Files! Frequent readers of this column will know that Multiverse is our internal database, used to track *Magic* cards already printed, early in design, and everything in between. One of the duties of being a designer or developer is making occasional passes on the cards in Multiverse and leaving comments. Looking back on the file a year later provides insights on the design and development processes, as well as a few laughs. You'll find both here.

If you'd like to have a face to put with each name, click below to review our cast of commenters:

## Click to Reveal

![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)**ID**—Ian Duke, development co-lead for *Kaladesh*

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**EVL**—Erik Lauer, development co-lead for *Kaladesh*

![](https://i.ormos.uk/36/f7/36f721b7d86cd6baa42e539d43b8e75e0b0213a5a1b8570f547b0e9cfc889867.jpg)**MR**—Mark Rosewater, design co-lead for *Kaladesh*

![](https://i.ormos.uk/35/bc/35bc055f7ac594ea120804b3520e30f14bd19b8cbebe751081d884fb96835d8a.jpg)**SM**—Shawn Main, design co-lead for *Kaladesh*

![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg)

**SPS**—Sam Stoddard, developer. That's-a me!

![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg)**DH**—Dave Humpherys, developer

![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)**TABAK**—Matt Tabak, editor

![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)**MJJ**—Mons Johnson, designer for *Duel Masters*

![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg)**AP**—Adam Prosak, developer

![](https://i.ormos.uk/7f/82/7f82c12d21888d98f4b1bacce004711c832de13227d4c1fa72a03be980e9664f.jpg)**JS**—James Sooy, UX designer

![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg)**AF**—Aaron Forsythe, The Big Boss Man (senior director)

![](https://i.ormos.uk/4d/dc/4ddc1a5610e25bdea670cea138b2b38fc61dbeefc03c0bcaea1898697863b95a.jpg)**YS**—Yoni Skolnik, developer

![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg)**GSV**—Gavin Verhey, designer

![](https://i.ormos.uk/19/49/1949645a01d310c86c6b0ac3edcf907cff356780740f155304fc31430b5cc543.jpg)**MDT**—Melissa DeTora, playtester

![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)**KEN**—Ken Nagle, editor

![](https://i.ormos.uk/a9/0c/a90c93246e1c543ad1616b44e6648d77c13eeeea6364f3d3e7fbe09ed759b875.jpg)**DEL**—Del Laugel, editor

![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg)**TJA**—Tim Aten, editor (former)

![](https://i.ormos.uk/35/43/35438afe971b374c1becc398c36ffbc0f53d897202a99416ae4bdb18ebb4f244.jpg)**JDR**—Jules Robins, designer

![](https://i.ormos.uk/83/86/8386d3a0352f0f9c64abd141f66759ae4107f3d1b9d039051babb58d6b05c5b3.jpg)**MAGO**—Mark Gottlieb, design manager

![](https://i.ormos.uk/39/49/3949c350f34b7a828d48a053045a7bc1cd1619c5e23b3276653cb8b0dea83f04.jpg)**EEF**—Ethan Fleisher, designer

![](https://i.ormos.uk/f7/72/f772976ccb0005e65a125ff674a158ceb9f4cf93e6074d89f708dc277fa48308.jpg)**SVE**—Scott Van Essen, designer

![](https://i.ormos.uk/dd/5b/dd5b36ed5c5c918218371bda13c7064cf292be614b36fc53d9679ecd6b71588e.jpg)**ELI**—Eli Shiffrin, rules manager

When we last left off, we had gotten through all of the monocolor cards in *Kaladesh*, but there are plenty of multicolor ("gold") cards, artifacts, and lands to look at.

**Unlicensed Disintegration**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Unlicensed+Disintegration)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Unlicensed+Disintegration)

ID: New text. [Terminate](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Terminate) variant.  
 DEL: Another card with un-keyworded affinity for artifacts.  
 MAGO: Saw this card in a draft. I found it disconcerting that it has secret affinity for artifacts, like we're trying to pull a fast one on players. Our policies and philosophy on this don't make sense to me—using the keyword that is exactly defined as this ability (plus reminder text) would make the card (or the set) too complex or busy, but using the ability itself would not?  
 JDR: Keyword question aside, affinity that can only reduce the cost by two just feels sad. Everything we've printed reduces by at least four except the two cards that turn into free instants.  
 GSV: I could see, "CARDNAME costs 2 less to cast if you control an artifact."  
 ID: Was 2BR [Terminate](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Terminate) with affinity, now 1BR [Murder](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Murder) plus damage equal to number of artifacts.  
 ID: Now deals fixed damage with one artifact instead of scaling. Starting at 3 damage, might have to come down to 2.

The design file of *Kaladesh* included affinity for artifacts for quite a while, and because of that we ended up with quite a few faux-affinity cards by the time the set was in development. While this card started off that way, we ended up cutting back on the faux-affinity as we moved further along with the set. We found it much more satisfying to have more differing rewards, rather than a lot of affinity.

* * *

**Veteran Motorist**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Veteran+Motorist)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Veteran+Motorist)

ID: Added enters-the-battlefield scry 2. A little weird, but necessary to get it to similar power level to the others.  
 DH: This is pretty weird, but I guess it helps you find your Vehicles or drivers. Doesn't seem correct though given the blue-black uncommon also scrys.  
 ID: 2/2 -> 3/1

The scry 2 was added, as Dave mentioned, to help you actually get to your Vehicles. Especially in Limited, we wanted the red-white deck to be a Vehicle/Pilot deck, but without some amount of card filtering it was very difficult to get that to work. [Veteran Motorist](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Veteran+Motorist), once it scryed, was able to get to the Vehicles that actually let the cool part of this card work.

* * *

**Depala, Pilot Exemplar**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Depala%2C+Pilot+Exemplar)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Depala%2C+Pilot+Exemplar)

ID: Now a Dwarf lord in addition to boosting Vehicles.  
 SM: Cool card, though I'm sad this doesn't have a crew ability anymore. Maybe: "Other Dwarves you control get +1/+1 and have 'Whenever this creature crews a Vehicle, that Vehicle gets +1/+1 until end of turn.'"  
 ID: Okay, let's try that.  
 KEN: I can crew my 3/3 crew 1 Vehicle three times with three Dwarves then attack with a 6/6, right?  
 MJJ: Rather complicated; is this better than just "Dwarves and Vehicles you control get +1/+1"?  
 ID: That's what it was, Mons, but design preferred this way.  
 DH: Too much going on here, especially in raising rules questions on top of what else is here. Agree with Mons's note or something like it.  
 ID: Okay, back to the simpler version.

Depala went through a lot of fidgeting to arrive at the place she ended up. It was important that we get her to a point where she was satisfying for people who wanted to play with Dwarves, while at the same time work for Vehicles. Considering we have some red-white Vehicle decks in Standard that play a number of Dwarves, I think this managed to hit the mark even better than we expected.

* * *

**Bastion Mastodon**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Bastion+Mastodon)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bastion+Mastodon)

ID: Simplifying this cycle. They were trying to do too much as both energy cards and color-directional artifacts. After talking to Mark, we decided to make these color-directional and make a few other energy cards separately.  
 ID: 4/4 -> 4/5  
 TJA: Wow, this wasn't strong enough at 4/4?  
 ID: Five-cost 4/5 -> six-cost 5/6  
 ID: Back to five-cost 4/5

The set, early on, was doing a lot. Part of that is just how the design team works—they try to fit as much stuff into the set as possible, assuming not all of it will stick. In the end, with this cycle, overlapping colored artifacts and energy was cute, but too much. We made them simpler to ensure they worked for Limited without being brain-melty.

* * *

**Workshop Assistant**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Workshop+Assistant)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Workshop+Assistant)

AF: Why does this need to be exiled?  
 ID: Okay, no exile.  
 TJA: People will either appreciate or not notice the parallel to [Dutiful Attendant](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dutiful+Attendant).  
 EEF: I do not enjoy infinite [Gravedigger](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gravedigger)s blocking my biggest creature every turn.  
 ID: I personally feel the same way, but I'm willing to let people assemble a two-card combo drudge skeleton.

We generally try pretty hard to not have looping [Gravedigger](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gravedigger)s, but Ian points out (I think correctly) that a 1/2 card doing this is very different than something that can meaningfully get into combat turn after turn. If you are looping two of these, you probably aren't doing anything very powerful.

* * *

**Torch Gauntlet**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Torch+Gauntlet)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Torch+Gauntlet)

SM: Now just one energy.  
 SVE: I remember all the reasons we changed this, but I think having the mana equip cost muddles the message, and if we're going to do an energy equip cost, I'd rather commit to it. With our new energy economy, can we try two energy again? Or could we have it auto-equip when it enters?  
 ID: Trying without enters-the-battlefield energy at EVL's suggestion.  
 ID: Three to cast -> one to cast  
 ID: Removed energy alternative equip cost and adjusted numbers.

Another "casualty" if you could call it that of trying to simplify the set and uncross all the streams. It was cool to have an Equipment that dealt with energy, but we found we really didn't need that many more energy rewards than what we had, and the set as a whole would be more fun and accessible if this was just a regular Equipment.

* * *

**Iron League Steed**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Iron+League+Steed)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Iron+League+Steed)

AF: Reads like a common.  
 ID: U -> C  
 DH: A strong common though. Better than we'd normally give most/all colors for 3C.

This ended up moving back to uncommon for largely the reason given. We can make a 3R 3/3 haste creature in red, but not really the other colors—and this is stronger than that. Part of making an artifact set works means respecting the color pie as much as possible, especially at common. While this still has stats that are much more generous than we would give a blue creature, the fact that we kept it off of common at least helps to preserve the color pie for Limited.

* * *

**Ballista Charger**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ballista+Charger)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ballista+Charger)

DH: Would love to find other ways to make these playable than repeatable effects that work without anybody to board them. ETB effects are the best example I've seen so far.  
 ID: Trying crew with power. Also moved activated ping to attack trigger.  
 ID: 6/5 -> 6/4, but trigger can hit players  
 ID: Crew 2 -> crew 3  
 ID: 6/4 -> 6/6

Vehicles were really, really hard to get right. They have a ton of knobs, and the difference between where the designers would play them and where the developers would play them was great. Most of the spots we started in with Vehicles just ended up being much weaker than was really needed. Or maybe we were being too down on the type, and we will find out more as we monitor how they did in the real world. Maybe we were too generous—certainly we were on some. If we ever revisit them, we will want to have a better barometer for how to create them.

* * *

**Multiform Wonder**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Multiform+Wonder)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Multiform+Wonder)

ID: Removed deathtouch and trample  
 DEL: Was 4/4, enters the battlefield with four energy.  
 AP: Future Future League suggests 3/3 and enters the battlefield with 4 energy.  
 ID: 3/3 -> 4/4, but waterbreathes by 1 instead of 2.  
 DEL: Enters with three energy again. [Menace](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Menace) -> flying.  
 DEL: Back to ETB four energy (was briefly three).  
 DEL: Adjustments to all the abilities. Was ETB four energy; flying, first strike, vigilance, or haste; +1/-1 or -1/+1.  
 DEL: Rarity swap. New list of abilities; was flying, lifelink, or haste.  
 DH: FFL team suggests: menace, lifelink, vigilance instead of current suite.

Another pretty hard card. Although the final version is probably too weak for Standard, we went through many versions where this was one of the strongest cards in the set. The combination of flying, power pumping, and lifelink lead to some huge swings for the midrange energy decks, and a lot of frustration from aggro decks that quickly saw 10-point life swings.

* * *

**Bomat Courier**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Bomat+Courier)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bomat+Courier)

ID: New card from hole filling.  
 DH: I can't look at the exiled cards, right?  
 JDR: I'm not sure what the current wording does, but having talked to Scott, the design intent is that you can't look at them.  
 DEL: Correct. Question also came up during a playtest. Tacking on some reminder text. Don't know if it will stick.  
 ID: Dies trigger becomes an activation for R.  
 SPS: Still would be interested in this as a one-mana 1/1.  
 AF: A lot less appealing as a one-mana 1/1 than a two-mana 2/1. Is it still good?  
 DEL: 2/1 for two -> 1/1 for one

This is a cool card, and I am pretty happy with where it ended up. I really enjoyed giving red artifact decks a powerful one-mana 1/1, which was what they were lacking on their curve. It also makes the card compete with a number of things in the red-white artifact decks, meaning it is generally better in black-red or mono-red artifact decks—a good spot to be in for this card, in my opinion.

* * *

**Electrostatic Pummeler**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Electrostatic+Pummeler)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Electrostatic+Pummeler)

GSV: Would this be more fun at two energy on both sides? Easier to activate, bigger dreams to live.  
 ID: I think this is already scary enough!  
 ID: Two -> three to cast. Could be an over-correction. Let me know if we should pull back some (could be a 2/2, for example).  
 DEL: 1/1 -> 2/2  
 DEL: 2/2 -> 1/1

This is a great example of a card that is pretty fun when it is the right power level, but was not very fun when we pushed it any harder. We had many versions of this that required either a little less energy or started off a bit bigger, but it made the dream of getting this huge creature a little too easy. We went back to 1/1 at three mana to make it a fun dream, but not something your deck can kind of do incidentally. You really need to be going for it.

* * *

**Scrapheap Scrounger**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Scrapheap+Scrounger)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scrapheap+Scrounger)

ID: 2 -> 3 to bring back.  
 ID: 3 -> 1B to activate, and removes creatures instead of artifacts.  
 SPS: I've loved this change.

One of my favorite inputs to the set was pushing for more color activation on Constructed artifacts. Before, when this was three mana and exile two artifacts, it went into a lot more decks, but didn't come back as much. Moving it to black mana all of a sudden gave it more identity, and let it be a powerful option in decks like Black-Green Delirium that don't have much of an actual artifact theme.

* * *

**Fleetwheel Cruiser**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Fleetwheel+Cruiser)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fleetwheel+Cruiser)

ID: Trying crew with power. Was one creature.  
 DH: FFL change from vigilance to trample.  
 ID: Three -> four mana, but auto-crews for one turn.

Another card that went through a lot of changes to get it correct. Whenever we make a new card type, we end up pushing it a bit harder than when we know exactly how strong the cards will be. On the whole, it's better to err on the cards being slightly too strong (especially if this is the card type's one time to shine) rather than to miss low and have nobody like the cards at all.

* * *

**Smuggler's Copter**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Smuggler%27s+Copter)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Smuggler%27s+Copter)

ID: Trying crew with power. Was one creature.  
 ID: No longer loots on ETB.  
 ID: Attack loot -> combat damage draw  
 DGH: FFL Meeting—3/4, loot when attacks or blocks  
 DEL: FFL changes are in. Was 3/2 with saboteur "draw a card."  
 AP: FFL team recommends 3/3 and vigilance.

Okay. The elephant in the room. Of note, we obviously ended up cutting vigilance (and thank goodness!) pretty late in the process. As I've said, it takes a long time to get new card types right, and it's easy to focus on the long time when the cards were not very strong versus how they ended up. We struggled for a while to get Vehicles into Constructed decks, and part of that was moving to a power-based model rather than tapping a number of creatures. We had to really power them up a lot from where they were when the design team handed them off. People were skeptical that we could get Vehicles to a point where they were strong enough in Constructed and also fun—and on that path, we sort of over did it with the Copter. We pulled back quite a bit from its high point, but the card that we suspected was the strongest Constructed Vehicle ended up even stronger than we'd pegged it. That being said, we knew it was strong, so we were not taken by surprise by its strength, and we definitely developed around it when making future sets.

* * *

**Panharmonicon**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Panharmonicon)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Panharmonicon)

EVL: I love all the Johnny artifacts.  
 AF: Love this.  
 DEL: Now with functional words. Functional change for clarity; no longer stacks.  
 ID: Three -> four mana

Johnny artifacts were something we were trying hard for, as both this and the next card will show off. Four mana felt like a cost that was probably not a standard card, but when we pushed it for three mana, we found that the card was more powerful than it was fun. With the current numbers, it might show up or it might not—but hopefully it will be fun if it does.

* * *

**Aetherflux Reservoir**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Aetherflux+Reservoir)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Aetherflux+Reservoir)

MJG: This card made me smile! Fun!  
 AF: We discussed possible big-dream text in the meeting.  
 ID: Added some placeholder big-dream text.  
 GSV: The new text made me smile.  
 YS: [Test of Endurance](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Test+of+Endurance) power creep! Sounds fun to me. Makes me want more alternate win-con cards like this.  
 SM: This is an *adorable* addition. *However*, the number is actually too low for Commander; could it be 60?  
 ID: Three -> four cost  
 ELI: That creature knows exactly what it did to deserve this.  
 TABAK: What's your life total? Doesn't matter. *That creature needs to die.*

Another fun one for similar reasons. Just make sure not to misclick, unless you are hitting a [Jackal Pup](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jackal+Pup).

* * *

**Skysovereign, Consul Flagship**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Skysovereign%2C+Consul+Flagship)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skysovereign%2C+Consul+Flagship)

DH: Greatly prefer ETB solution like this to add more than the "tap and use every turn" function for a Vehicle.  
 JDR: Strongly agree.  
 AF: Flying [Inferno Titan](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Inferno+Titan). Why not.  
 ID: Trying crew with power. Was two creatures.  
 ID: Crew 3 -> crew 4  
 TABAK: I like how the guns fire one time while unattended.  
 DH: FFL meeting—crew 3. "Deal 3 to target creature or planeswalker" instead.  
 Del: FFL changes are in. Was crew 4, "creature or player."

Yeah, when this was able to hit players, it tended to end games a lot more quickly than was reasonable. Now it is a nice top end, but at least it takes more than two attacks to kill most people.

* * *

**Aether Hub**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Aether+Hub)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Aether+Hub)

HANDOFF NOTES: Wanted an energy land to represent the Consulate HQ.  
 AF: Just making energy seems cool enough.  
 ID: Now just makes energy, doesn't animate.  
 ID: Now a [Tendo Ice Bridge](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendo+Ice+Bridge) variant. Was "3, T: Get an energy."  
 AF: [Tendo Ice Bridge](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendo+Ice+Bridge) was a terrible rare. This is almost as terrible!  
 MDT: This is great in Constructed energy decks! But I agree it's an awful rare.  
 ID: Okay, uncommon.

Much like some of the powerful uncommons I mentioned last week, there has been a desire to make some more cards like this into uncommons rather than rares. I can't say that any multi-land will end up being there, but [Tendo Ice Bridge](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendo+Ice+Bridge) just isn't a rare by our current standards. Standard is much more accessible when simple cards like this that can go into a lot of decks—but are also weak in Limited—are uncommons rather than rares.

* * *

**Concealed Courtyard**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Concealed+Courtyard)](https://web.archive.org/web/20161021000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Concealed+Courtyard)

SM: Placeholder fast lands

This was the only comment only any of these lands, which is actually kind of nice. We knew early on that these would go in here, and there was never much of a question on whether or not they would be in here—other than some questions for a while about splitting them between *Aether Revolt* and *Kaladesh*. In the end, we decided that all five in one set was just better, and had a balancing effect on the metagame rather than warping it around the dual lands.

* * *

Thanks for reading this trip down memory lane. But, we're not done yet; next week I'll be talking about Future Future League decks that we developed during the *Kaladesh* FFL period.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod))