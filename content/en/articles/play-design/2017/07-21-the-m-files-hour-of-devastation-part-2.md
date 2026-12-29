---
id: g9mk2baa
kind: article
lang: en
path: /en/articles/play-design/2017/07-21-the-m-files-hour-of-devastation-part-2
title: 'The M-Files: Hour of Devastation, Part 2'
published: '2017-07-21'
column_slug: play-design
column: Play Design
authors:
- slug: melissa-detora-b431380a
  name: Melissa DeTora
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    lang_detected: en
    capture_id: 1134127
    url: http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    captured_at: '2017-08-10 17:24:37+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    lang_detected: en
    capture_id: 1134127
    url: http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    captured_at: '2017-08-10 17:24:37+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    lang_detected: en
    capture_id: 1134127
    url: http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    captured_at: '2017-08-10 17:24:37+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    lang_detected: en
    capture_id: 1134127
    url: http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
    captured_at: '2017-08-10 17:24:37+00'
    rule: url.article_section
sources:
- document_id: g9mk2baa
  url: http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
  page_key: magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
  lang: en
  template: drupal
  captured_at: '2017-08-10 17:24:37+00'
  capture_id: 1134127
  wayback_url: https://web.archive.org/web/20170810172437id_/http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: g9mk2baa
  capture_id: 1134127
  url: http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
  wayback_url: https://web.archive.org/web/20170810172437id_/http://magic.wizards.com/en/articles/archive/play-design/m-files-hour-devastation-part-2-2017-07-21
  captured_at: '2017-08-10 17:24:37+00'
  template: drupal
  sha256: 430bfdb8c8e8574d0d34d4f450d89152ecd1d660807a9ce747a2a7295dc20078
render_recovery: []
---
![](https://i.ormos.uk/f3/01/f3018baa62f83fc23b4e59a6effc51f0b187d6cbb4a479da437621d08afa8e79.jpg)

This week, we're diving back into Drake (our internal card database) to share more stories from the design and development of *Hour of Devastation*!

Our cast of commenters is the same as last week, but click below for a refresher on faces and names.

## Click to Reveal

![](https://i.ormos.uk/35/bc/35bc055f7ac594ea120804b3520e30f14bd19b8cbebe751081d884fb96835d8a.jpg)**SM** – Shawn Main, *Hour of Devastation* lead designer

![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)**ID** – Ian Duke, developer

![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg)**SPS** – Sam Stoddard, developer

![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)**TABAK** – Matt Tabak, editor

![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg)**TJA** – Tim Aten, editor (former)

![](https://i.ormos.uk/39/49/3949c350f34b7a828d48a053045a7bc1cd1619c5e23b3276653cb8b0dea83f04.jpg)**EEF** – Ethan Fleischer, designer

![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg)**AP** – Adam Prosak, developer

![](https://i.ormos.uk/19/49/1949645a01d310c86c6b0ac3edcf907cff356780740f155304fc31430b5cc543.jpg)**MDT** – Melissa DeTora, playtester

![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg)**AF** – Aaron Forsythe, senior director of R&D

![](https://i.ormos.uk/dd/5b/dd5b36ed5c5c918218371bda13c7064cf292be614b36fc53d9679ecd6b71588e.jpg)**ELI** – Eli Shiffrin, rules manager

![](https://i.ormos.uk/51/7b/517be19a8552863cf92ccec022dfcd5b721bdbf48d4c1c122218c7280e59d32a.jpg)**JL** – Jackie Lee, designer

![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)**KEN** – Ken Nagle, editor

![](https://i.ormos.uk/f9/17/f9175b9fde0455c82dd97a8f2b968a1fde3248c9f84da6717727682fccd992e0.jpg)**BH** – Ben Hayes, developer

![](https://i.ormos.uk/58/18/58182c8f04c91d292b0c044d72c2c3a5c48f40a95f28905aeed0ac4f507059d4.jpg)**NKM** – Nat Moes, editor

![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)**MJJ** – Mons Johnson, *Duel Masters* designer and *Magic* playtester

![](https://i.ormos.uk/35/43/35438afe971b374c1becc398c36ffbc0f53d897202a99416ae4bdb18ebb4f244.jpg)**JDR** – Jules Robins, designer

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**EVL** – Erik Lauer, head developer

![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg)**BrH** – Bryan Hawley, developer

With that out of the way, let's look at some cards!

* * *

**Khenra Scrapper**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Khenra+Scrapper)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Khenra+Scrapper)

**ID**: 2R 2/2 exert double strike -> 1R 1/3 +2/-2. Team doesn't think double strike is appropriate on a common here.

**ID**: haste -> menace

**AP**: +2/-2 -> +2/+0. May not follow our exert rules of exerting on an empty board. I don't think +2/-2 follows that rule either.

[Khenra Scrapper](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Khenra+Scrapper) was meant to be our common exert creature in red, but it went through a lot of iterations before we finalized it. We wanted exert to be an interesting choice for whether or not you exerted it. The exert ability should not be so strong that you would always exert it on an empty board. For example, if there was a 1-power creature that you could exert for +2/+0, you'd always exert it on an empty board. That's 6 damage over three turns. If you don't exert, it's only 3. So, it's always correct to exert.

We wanted to avoid this, so we tried to get the stats to the point where there was an actual choice to be made. [Khenra Scrapper](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Khenra+Scrapper) proved to be a tough one to get right, and we tried things like haste, menace, "flowstone," (the term I use to refer to +X/-X. Also known as the [Watercourser](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Watercourser) ability), and a variety of other things, but people were still not picking these in Draft. We finally settled on this design that we were happy with.

* * *

**Open Fire**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Open+Fire)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Open+Fire)

**AF**: A bitter pill with [Shock](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shock) in Standard. Expect a bunch of tweets/Reddit posts about this.

**ID**: 1R deal 2 -> 2R deal 3 to improve red in Limited. Now they can complain about [Lightning Strike](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Strike).

**JDR**: Can this get a more generic name? We regret not having access to this card in every acquisition-focused reprint product.

**ID**: Yes Jules, I'm following up on that. In all seriousness, the reason I'm excited for this card is to have the clean, reprintable version of "2R deal 3" that we can have in Planeswalker Decks, etc.

Yes, we know, this isn't [Lightning Strike](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Strike). It was never meant to be [Lightning Strike](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Strike). The goal for this card was to make a generic common burn spell that could be reprinted for Welcome Decks and other acquisition products. [Lightning Strike](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Strike) is too strong a common for Limited, but a very reasonable uncommon. We are not against [Lightning Strike](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Strike) when the metagame calls for it, but with [Abrade](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Abrade) at uncommon and [Harnessed Lightning](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Harnessed+Lightning) already in Standard, it wasn't right to add it to the format this time around.

* * *

**Abrade**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Abrade)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Abrade)

**ID**: New card to kill [Smuggler's Copter](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Smuggler%27s+Copter) and other *Kaladesh* artifacts.

**KEN**: I see why we don't have a cycling [Shatter](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shatter).

**AP**: I would prefer if this is 1R Sorcery deal 4 damage. [Future Future League](/en/articles/play-design/2017/07-07-designing-hour-of-devastation-cards-to-meet-ffl-goals) has more than enough cards that deal 3 to a creature.

[Abrade](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Abrade) was the first card that Ian added to the file when the development team started over fifteen months ago. We wanted a strong anti-artifact card to combat the *Kaladesh* themes. We also knew that something as narrow as [Shatter](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shatter) or [Smelt](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Smelt) was not going to be good enough. We wanted a card that players would be happy to play in their main deck, and with decks like Black-Green Constrictor also being a huge part of the metagame, [Abrade](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Abrade) was the design we were looking for. There was a point where we considered changing it to sorcery and dealing 4 damage instead of 3, but destroying an artifact at instant speed proved to be more valuable than dealing that extra point of damage.

* * *

**Hazoret's Undying Fury**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Hazoret%27s+Undying+Fury)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hazoret%27s+Undying+Fury)

**ID**: New design from AP. [Mind's Desire](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mind%27s+Desire) for two. Color pie approval from SM.

**AF**: Swingy!

**DEL**: Clarify intent? Current text makes it look like you can play a land off this, but you can't because you're in the middle of resolving this spell.

**ID**: Let's do casting spells instead of playing cards then. I took a stab at rules text.

**KEN**: Benefits greatly from "Ulamog and Kozilek don't rotate yet" changes.

**ID**: Rotation change: 4R -> 4RR. Overlap with big Eldrazi and [Bring to Light](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bring+to+Light).

**TABAK**: Now four cards but with a converted mana cost 5 limit.

This was one of the many cards that we had to make a late change to due to the change to the Standard rotation. At first it could "[Mind's Desire](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mind%27s+Desire)" for a set number of cards, but with the Eldrazi sticking around for another three months we couldn't take that risk. After a few design tweaks we decided to limit the converted mana cost of spells it could cast. I think this card ended up in a fun spot, and I'll be talking about one of our [Hazoret's Undying Fury](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hazoret%27s+Undying+Fury) decks in a future Play Design article.

* * *

**Life Goes On**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Life+Goes+On)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Life+Goes+On)

**ID**: Okay, new life gain spell from KK's mini team.

**KEN**: Is this "eat the dead" flavor? Or some kind of "we are running away from Zombies, someone tripped and got left behind so the rest of us got away cleaner" vibe?

We were interested in a life gain spell to be used as a sideboard card to keep aggressive decks in check. [Feed the Clan](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Feed+the+Clan) was a commonly used sideboard card in a similar space, but that card was pretty narrow, as it wasn't strong in decks that weren't playing large creatures. Here, the "morbid" clause is a bit more flexible, and with strong red aggressive creatures such as [Earthshaker Khenra](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Earthshaker+Khenra) and [Ahn-Crop Crasher](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ahn-Crop+Crasher) in the format, creatures will be trading frequently. The amount of life gained was chosen so that it would be punishing against red decks, but not too frustrating to the point where the red player will feel like they can't come back.

* * *

**Tenacious Hunter**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Tenacious+Hunter)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tenacious+Hunter)

**MDT**: This is very close to CB08. Both 5 CMC and care about -1/-1 counters and gain life, and are 4/5.

**ID**: 4/5 and creature dies to gain 2 life -> 5/5 and gets +1/+0 and trample long as a creature has a -1/-1 counter on it. Moving away from black common.

**AF**: Weird card.

**MJJ**: Math is fun! Not.

**ID**: Offsite: +1/+0 and vigilance -> deathtouch and vigilance

We make a lot of changes to cards throughout a set's lifetime. Many of the changes are made to balance Limited, especially on lower-rarity cards. This is an example of a change we made because it was too close in design to another card, but the new version of this caused some weird gameplay interactions. It got a power bonus if a creature had a -1/-1 counter on it, but we didn't consider what would happen if *this* creature had the -1/-1 counter. Turns out that interaction caused some unnecessary math, and we ended up taking the power bonus off this in favor for an additional keyword.

* * *

**Nissa's Defeat**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Nissa%27s+Defeat)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nissa%27s+Defeat)

**MDT**: This is the only Defeat that puts you up a card if you destroy the planeswalker. Might be correct but makes the cycle less elegant.

**ID**: It's true that the power level of the reward is asymmetric, but that's because this one costs three mana.

We iterated on the entire [Defeat cycle](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?action=advanced&output=spoiler&method=visual&name=+%5B%22Defeat%22%5D&set=+%5B%22Hour%20of%20Devastation%22%5D) a ton, and the green one was the hardest to get right. All of the abilities had to be within color pie of course, and green just isn't very good at destroying stuff. The original version of this card was a fight spell, similar to [Hunt the Hunter](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hunt+the+Hunter) from *Theros*, but the card wasn't meeting our goal because you'd only want it in decks that played large creatures. We wanted this card to be an option for any green deck, not just a creature deck. I suggested a [Mwonvuli Acid-Moss](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mwonvuli+Acid-Moss)/[Bramblecrush](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bramblecrush) hybrid, and we eventually settled on this.

* * *

**Overcome**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Overcome)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Overcome)

**KEN**: "Untap them" is puzzling until you've discovered mana Elves plus [Overrun](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Overrun).

**MDT**: I still think the "Untap them" is bizarre. It's only relevant with your mana creatures or if you are exerting. If this is a new player's first HOU pack I think it will confuse them, or they will think this is an instant.

**ID**: After much discussion, the "no untap" camp wins. Exert creatures and mana elves will be staying home from this party.

Mass creature-pumping effects like [Overrun](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Overrun) are super popular with the casual crowd, but often end Limited games too quickly and in unfun ways. [Overcome](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Overcome) is a gentler version that still has that powerful feel for casual players but is not as "I win" as [Overrun](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Overrun) in Limited. An earlier version of this card had the text "Untap all creatures you control," and many of us did not like that line. While it had some cool gameplay interactions with mana creatures and exert, it's weird to see on a sorcery when you aren't playing creatures with tap abilities or don't know what exert is.

* * *

**Pride Sovereign**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Pride+Sovereign)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pride+Sovereign)

**JL**: Can this make green Cats or be white? The white tokens are weirding me out.

**ID**: One 2/2 -> two 1/1 lifelinks, to match *Amonkhet*'s Cat tokens.

**KEN**: Green cards don't have lifelink. Did you want it to pay 1W to activate?

**ID**: 1G -> W to activate, based on KEN's feedback.

**ELI**: The only card in the set with an off-color activation cost? Man, Cats are awesome.

**AF**: Is this card more or less appealing if it is legendary?

One thing we typically consider when designing unique creatures with unusual creature types is whether it should be legendary for Commander appeal. Cat is a beloved creature type and has very little tribal support, and with this card being a threshold zero-plus tribal reward (meaning that the card becomes stronger the more of this tribe you have in play, but still works if you have none), it seemed like a great candidate for legendary status. However, we enjoyed how this card played in multiples and didn't want to weaken it just so it could be a commander.

* * *

**Hour of Promise**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Hour+of+Promise)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hour+of+Promise)

**KEN**: This will get stuff like untapped [Gaea's Cradle](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gaea%27s+Cradle) plus [Deserted Temple](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deserted+Temple), and not actual Deserts.

**ID**: Also KEN, part of the intent is that you can fetch unique non-Desert lands as well, though I'm hoping that deck would also play Deserts for the option of getting the Zombies.

**ID**: Design tweaked to be more of a Desert reward than Desert enabler.

**ID**: Can go to "basic lands or Deserts" if this is too much with [Sanctum of Ugin](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sanctum+of+Ugin). On the other hand, the overlap is only three months, so it could create some cool decks in the interim.

An earlier version of [Hour of Promise](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hour+of+Promise) required only two Deserts in play to get the Zombies, but we found that it didn't actually reward people for playing Deserts, only for having two Deserts to [tutor](/en/articles/play-design/2017/07-14-the-m-files-hour-of-devastation-part-1#tutor) up with it. We added a third Desert requirement to get you to play enough Deserts so that you'd also have naturally drawn one before you cast it.

* * *

**Ramunap Hydra**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ramunap+Hydra)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ramunap+Hydra)

**ID**: Changed Desert bonus so it doesn't scale indefinitely with the number of Deserts you control. It was asking players to play an unrealistic number of Deserts, to the detriment of their mana base.

**TABAK**: It's very strange that this is the one Desert bonus card that cares about battlefield and graveyard separately, letting you double up. The other nine (!!) cards do one thing and this one does another.

[Ramunap Hydra](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ramunap+Hydra) originally was a \*/\* that had power and toughness equal to the number of Deserts you control. While it sounds exciting to have a creature that scales the more lands you have in play, especially when cards like [Hour of Promise](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hour+of+Promise) exist, we found it was actually a trap to play a deck where the lands were 100% Deserts. There are four cycling Deserts and four [Hashep Oasis](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hashep+Oasis) that can cast this, but then what? You can play more utility Deserts, most of them produce colorless mana, but you will have to play some basic Forests or other green sources if you want to reliably cast this on turn four. I was happy with the change to [Ramunap Hydra](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ramunap+Hydra) because the rate is still great if you're playing a reasonable number of Deserts, and you don't have to destroy your mana base to play it.

* * *

**Consign // Oblivion**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Consign+%2F%2F+Oblivion)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Consign+%2F%2F+Oblivion)

**ID**: Consign 2U -> 1U. Oblivion 1B -> 4B and [Blackmail](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blackmail) -> [Mind Rot](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mind+Rot).

We wanted a card that could give control decks ways to deal with any nonland permanent, so we had this card that could bounce something to an opponent's hand and then have them discard it. The problem we were facing was that the play pattern was usually bounce a permanent on your opponent's end step, then make them discard that permanent in your main phase. It was essentially a five-mana [Vindicate](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vindicate), which is out of color pie for blue. One of the ways blue deals with permanents is by counterspelling or bouncing, and this card was allowing blue to deal with things permanently and efficiently. The change was intended to make the card feel more blue, while still keeping the functionality of the card.

* * *

**River Hoopoe**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=River+Hoopoe)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=River+Hoopoe)

**ID**: Offsite—2, sac: [Regrowth](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Regrowth) a card -> 3GU: Gain 2 life and draw a card

Here is an example of a card that got a late change for Limited. One of the goals for gold uncommons is to give players direction while drafting. The design we had for [River Hoopoe](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=River+Hoopoe) at the time wasn't a strong Limited card and was not meeting this goal. Yoni Skolnik, one of the developers on the team, suggested this change during one of our final drafts. This change made drafting green-blue much more desirable while also creating a Constructed shot.

* * *

**Hollow One and Crook of Condemnation**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Hollow+One)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hollow+One)

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Crook+of+Condemnation)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Crook+of+Condemnation)

**Hollow One**

**ID**: Could this be rare?

**TJA**: I'd buy it, probably with some number adjustments.

**Crook of Condemnation**

**ID**: New design as Constructed safeguard. KK confirms it works with the old concept.

**ID**: Looks like it will get new art after all, but Cynthia and Kimberly are working on it.

Sometimes we do rarity swaps to meet FFL needs. In this case we knew we wanted to add an artifact that could exile all cards from an opponent's graveyard all at once, and the only slot that was available in the set was at rare. We needed to shift something up, and we felt that [Hollow One](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hollow+One) could make a compelling rare with some rate adjustments.

* * *

**Scavenger Grounds**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Scavenger+Grounds)](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scavenger+Grounds)

**KEN**: This goes into most of my Commander decks.

**DGH**: Sorcery "speed"

**AF**: Feels very much like an uncommon. Not sure what to add to it, but it could use something. The [Nezumi Graverobber](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nezumi+Graverobber) quest was fun.

**ID**: EVL agrees this needs some rarer text. Working on it!

**Tabak**: New text in. Was: 3, T: Exile target card from a graveyard. You gain 1 life. Activate this ability only any time you could cast a sorcery.

We definitely needed strong graveyard hate for FFL, and [Scavenger Grounds](https://web.archive.org/web/20170721000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scavenger+Grounds) was one of our shots at that. An earlier version of it had an activated ability that exiled one target card from a graveyard, and while it was strong, it wasn't doing what we wanted it to do. Not requiring a sacrifice and gaining incremental life over the course of the game meant that this card was practically "free" to include in your deck. If you weren't playing more than two colors, the cost was low to include a colorless land that has some huge potential upside. We tried some iterations on this card including activating at sorcery speed, but that proved to be weak and not a desirable inclusion in your deck. The final change to sacrifice a Desert to exile everything was what we decided on. There is still a low cost to include a copy or two in your deck if the metagame calls for it.

# Play Design Story of the Week

**Pro Tour Shirts**

The Play Design team consists of former Pro Tour players, and we are all very competitive in most aspects of our lives. Since we aren't playing *Magic* for prizes anymore, we are always looking for ways to one-up each other in other ways. Our most recent discussion involving this was "What was the first Pro Tour shirt you received?" It inspired some interesting discussion about when we started playing *Magic* and what generation we were a part of. It made some of us feel old (mine was [Pro Tour Venice 2003](/en/articles/event-coverage/2003/03-23-live-coverage-of-2003-pro-tour-venice)), and some of us feel *really* old (Andrew Brown's was [Pro Tour *Dragons of Tarkir*](/en/articles/event-coverage/undated/pro-tour-dragons-of-tarkir)). We were all put in our place when Mark Rosewater chimed in and told us about his first shirt from Worlds 1994.

One thing was clear from our discussion. We are all passionate about *Magic*, and the game shaped each of our lives in some way. We come from different backgrounds, and while we have *Magic* in common, our different experiences with the game help us learn from each other every day. I'm proud to work with such passionate people who want to help make *Magic* the best game it can be.

Thanks for reading!

Until next time,

Melissa DeTora  
[@MelissaDeTora](http://www.twitter.com/melissadetora)