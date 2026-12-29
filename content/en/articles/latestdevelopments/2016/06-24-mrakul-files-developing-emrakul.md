---
id: 2xkaqqx9
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/06-24-mrakul-files-developing-emrakul
title: 'M’rakul Files: Developing Emrakul'
published: '2016-06-24'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    lang_detected: en
    capture_id: 729001
    url: http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    captured_at: '2016-08-13 10:43:49+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    lang_detected: en
    capture_id: 729001
    url: http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    captured_at: '2016-08-13 10:43:49+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    lang_detected: en
    capture_id: 729001
    url: http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    captured_at: '2016-08-13 10:43:49+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    lang_detected: en
    capture_id: 729001
    url: http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
    captured_at: '2016-08-13 10:43:49+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: 2xkaqqx9
  url: http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
  page_key: magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
  lang: en
  template: drupal
  captured_at: '2016-08-13 10:43:49+00'
  capture_id: 729001
  wayback_url: https://web.archive.org/web/20160813104349id_/http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
- document_id: 2xkaqqx9
  url: http://magic.wizards.com/en/node/1031286
  page_key: magic.wizards.com/en/node/1031286
  lang: en
  template: drupal
  captured_at: '2016-07-02 00:45:46+00'
  capture_id: 2478333
  wayback_url: https://web.archive.org/web/20160702004546id_/http://magic.wizards.com/en/node/1031286
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 2xkaqqx9
  capture_id: 729001
  url: http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
  wayback_url: https://web.archive.org/web/20160813104349id_/http://magic.wizards.com/en/articles/archive/latest-developments/mrakul-files-developing-emrakul-2016-06-24
  captured_at: '2016-08-13 10:43:49+00'
  template: drupal
  sha256: 5a0813318722650143f0892c7f5cac7a2a0323345934ee2f043de842f5c48a90
render_recovery: []
---
![](https://i.ormos.uk/ae/11/ae11317bdd0b7843ad76af39fe3991b3adca162a3895d1d6d65122bfeb79e9fe.jpg)

What's this? Something strange has happened to the M-Files!

Frequent readers of this column will know that Multiverse is our internal database, used to track *Magic* cards already printed, early in design, and everything in between. One of the duties of being a designer or developer is making occasional passes on the cards in Multiverse and leaving comments. Looking back on the file a year later provides insights on the design and development processes, as well as a few laughs. You'll find both here.

If you'd like to have a face to put with each name, click below to review our cast of commenters:

## Click to reveal

![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)**KEN**—Ken Nagle, *Eldritch Moon* lead designer

![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg)

**SPS**—Sam Stoddard, that's-a me!

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**EVL**—Erik Lauer, head developer

![](https://i.ormos.uk/a9/0c/a90c93246e1c543ad1616b44e6648d77c13eeeea6364f3d3e7fbe09ed759b875.jpg)**DEL**—Del Laugel, editor

![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)**MJJ**—Mons Johnson, *Duel Masters* developer

![](https://i.ormos.uk/35/bc/35bc055f7ac594ea120804b3520e30f14bd19b8cbebe751081d884fb96835d8a.jpg)**SM**—Shawn Main, designer

![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg)**BrH**—Bryan Hawley, developer

![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)**TABAK**—Matt Tabak, rules manager

![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg)**GSV**—Gavin Verhey, Beyond the Basics columnist and designer

![](https://i.ormos.uk/35/43/35438afe971b374c1becc398c36ffbc0f53d897202a99416ae4bdb18ebb4f244.jpg)**JDR**—Jules Robins, design intern

![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg)**TJA**—Tim Aten, *Shadows* lead editor

The original idea behind the *Shadows over Innistrad* block came from an off-site where different people within *Magic* R&D pitched ideas for formats, products, design principles, and worlds. Adam Lee pitched the idea of an Innistrad where Emrakul had corrupted things. A sort of cosmic-horror version of the world. It was a huge hit, and one that quickly made its way into our lineup of future world plans.

When working on the *Shadows over Innistrad* world, it was decided that we would spend the first set trying to discover the mystery of what was driving Innistrad insane, and then the second one with the reveal that Emrakul was behind it the whole time. That put a lot of pressure to create a version of Emrakul that was amazing, but different from the first one. The first version Ken Nagle, the set's lead designer, put into his *Eldritch Moon* design file looked like this:

Emrakul, the Promised End  
 {13}  
 Legendary Creature - Eldrazi  
 13/13  
 When you cast CARDNAME, exile all nonland permanents your opponents control.  
 Flying, trample  
 You may cast nonland cards exiled by CARDNAME by spending mana as though it were mana of any color to cast those cards.

Making a 13/13 for thirteen mana was basically a requirement. We needed to find a way to make the card impactful, without it being about reanimating or sneaking it into play like the first one. There was just no way we were going to top [Emrakul, the Aeons Torn](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Emrakul%2C+the+Aeons+Torn)'s "over-the-topness." The best we could aim for was to top it in playability in "fair" decks, and to make it cool in a way other than the "the game just ends" sense that the original Emrakul showed.

KEN: Might be too much like an Ulamog card (eating, though it's trying to be brainwashing), but trying to put most of the power in the cast trigger.

KEN: Now more ridiculous and hurts nonbasics, hoping it's a trump in the control mirror where you can get to thirteen mana, but maybe Ulamog or Kozilek already is that.

KEN: Cleaned up some text.

KEN: A thirteen-mana card is a blank in all our Limited playtests. Trying a cost reduction.

Ken wasn't wrong here. While this version of Emrakul was more impressive on some level than an Ulamog card, it felt like a souped-up version, rather than its own thing. It also wasn't doing what Emrakul was known for doing—warping physiology. We also had one other big question: both *Rise of the Eldrazi* and *Battle for Zendikar* were built around casting huge creatures with converted mana costs of 10 and higher—*Shadows over Innistrad* wasn't. That meant we needed to find some way to actually cast her. During design, Ben Hayes came up with a novel idea that played with the idea of delirum in the block, counting card types but letting you go beyond four.

Emrakul, Mother of Aberration  
 Legendary Creature - Eldrazi  
 13/13  
 CARDNAME costs 1 less to cast for each different card type among cards in your graveyard. (Card types are artifact, enchantment, creature, land, instant, sorcery, planeswalker, and tribal.)  
 Flying, incurable (This can't be exiled or returned to its owner's hand.)  
 When you cast CARDNAME, gain control of target permanent.

KEN: Better cast trigger to test the upper limit. Steals two things.

KEN: Instead of two things, now can steal a permanent of each type (since it already lists the card types in reminder text).

KEN: New incurable.

Emrakul, Mother of Aberration  
 Legendary Creature - Eldrazi  
 13/13  
 CARDNAME costs 1 less to cast for each card type in your graveyard. (Card types are artifact, enchantment, creature, land, instant, sorcery, planeswalker, and tribal.)  
 When you cast CARDNAME, for each permanent type, gain control of target permanent of that type.  
 Flying, incurable (This can't be exiled, returned to its owner's hand, or put into a library from the battlefield.)

Incurable was an early idea for a mechanic that could be a different kind of protection on creatures. Kind of like indestructible, for the opposite kind of spells. Very powerful with an [Upheaval](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Upheaval), rather than a [Wrath of God](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wrath+of+God). It was interesting, but a very hard mechanic to implement in the middle of a block. After all, the power would be largely based on the kinds of removal in *Shadows over Innistrad*, which was still very far from being completed. In the end, we abandoned the idea, but I wouldn't be surprised to see it or something like it someday.

SPS: Except for incurable, I love this.

KEN: Had this cast against me in Sealed and it felt social media-worthy. I still won but just barely.

KEN: Now tramples because my Spider and Spirit tokens let me survive against this. Emrakul has a legacy to uphold and needs to be the scariest thing in the Multiverse to fight against.

KEN: Cut incurable

EVL: Usually we let you get your cards back if you kill the thing that took them. Is that a bad story fit?

KEN: Then it's 1-for-1 against Murder. A better fix is she steals one thing. Ulamog and Kozilek offer 3-for-1s or better, and Emrakul is supposed to be "scarier."

DEL: "Up to one target" so that the ability can go on the stack if a permanent type is missing from the battlefield?

It was around this time that I took over the file, as the set moved from design to development. While the card was serviceable and I loved the cost-reduction mechanic, I didn't like the trigger very much. One of the things we do in development is run mini teams, where each member of the development team runs a small team with different people from around R&D and tries to improve the set. For *Eldritch Moon*, Melissa DeTora ran a mini team focusing on ensuring we'd be happy to have more card designs from the file see play in Constructed.

SPS: New version from the MDT miniteam.

SPS: trying without hexproof

The new version looked like this—much closer to the final version.

Emrakul, The Promised End  
 {13}  
 Legendary Creature - Eldrazi  
 13/13  
 CARDNAME costs one less to cast for each card type in your graveyard.  
 When you cast CARDNAME, you control target opponent during his or her next turn. After that turn, that opponent takes an extra turn.  
 Flying

The idea of a [Mindslaver](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver) was great. Emrakul was, after all, controlling the minds of a ton of the denizens of Innistrad—so why should the Planeswalkers be immune? Getting another turn after that meant that it wasn't a surefire death sentence like [Emrakul, the Aeons Torn](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Emrakul%2C+the+Aeons+Torn)'s cast trigger in *Rise of the Eldrazi*. There was a lot of counterplay here, but it was very fun. You often won when you cast Emrakul, but not every time. That was important.

MJJ: Cold to sweepers/edicts, this might want something extra.

SM: Love the [Mindslaver](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver) plus extra turn.

KEN: Does it want "you control target opponent until the end of that opponent's next turn. After that turn, that player takes an extra turn." This way she hits the table while you are controlling your opponent and she'll survive instant kill spells and edicts for at least a turn, like [Dragonlord Dromoka](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dragonlord+Dromoka). She also lets you attack that turn for upside. Other [Mindslaver](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver)s aren't active while you are attacking.

That was a fascinating suggestion from Ken. We hadn't really thought of something like that. It was a very novel line of text, so I decided to put it into the set.

Emrakul, The Promised End  
 {13}  
 Legendary Creature - Eldrazi  
 13/13  
 CARDNAME costs {1} less to cast for each card type among cards in your graveyard.  
 When you cast CARDNAME, gain control of target opponent until the end of that player's next turn. After that turn, that player takes an extra turn.  
 Flying, Trample

SPS: taking KEN's suggestion - now until the end of that player's next turn.

BrH: Having Emrakul die to [Doom Blade](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Doom+Blade) seems wrong to me. I'd like a protection ability here.

TABAK: I believe that [Doom Blade](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Doom+Blade) may be headed...elsewhere.

KEN: This was pretty fair in Future Future League compared to Ulamog. You get to run their best guy into the 13/13 which is flavorful, but it often won't save you against go-wide aggro. Maybe the control/combo matchups make up for it.

TABAK: Flashing this in during an opponent's upkeep is really good. You control them for like three weeks.

EVL: Should this be along the lines "until that player's next end of turn"?

GSV: Awesome. Worthy of the Emrakul name.

This version was very popular, and powerful—but it had a number of problems. The first was digital, where it was going to be a ton of work to implement. It turns out that switching control in the middle of a turn is a lot harder than switching control for an entire turn. If that were the whole problem, though, we would've kept it. The largest problem with the card was discovered when two decks playing it faced each other in the FFL. While the effect itself was brain-melty, when you cast the card and the opponent had one in their hand, all of a sudden we ended up with nested-control turns. It was just more than was really reasonable.

JDR: If we go with one of the alternatives that doesn't grant immediate control, can we make it clearer what the end result is? Something like, "When you cast Emrakul, target opponent takes an extra turn after this one. You control that player during that turn."

![](http://media.wizards.com/2016/ouhtebrpjwxcnw5_EMN/en_Z2nLZiWA1l.png)

Emrakul, The Promised End  
 {13}  
 Legendary Creature - Eldrazi  
 13/13  
 Emrakul, the Promised End costs {o1} less to cast for each card type among cards in your graveyard.  
 When you cast Emrakul, you gain control of target opponent during that player's next turn. After that turn, that player takes an extra turn.  
 Flying, trample, protection from instants

TJA: Now just a regular [Mindslaver](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver). Also protection from instants.

KEN: Can still be [Cancel](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cancel)ed despite protection from instants. :(

In the end, we felt that this card was plenty strong but also made for an overall more satisfying play experience. We added protection from instants so that it wouldn't die to [Doom Blade](https://web.archive.org/web/20160624000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Doom+Blade). We wanted a card that was worthy of the Emrakul name, but also one that wasn't as overpowered as the first one, and that you could actually cast in decks—not just cheat onto the battlefield. In the end, I am very happy with how she turned out, and I hope you all are too.

That's it for this week. I hope you are as excited for *Eldritch Moon* as I am for you to see it. Next week, I'll be back with a new preview card, as the season will be in full swing.  
  
 Until next time,

Sam ([@samstod](http://www.twitter.com/samstod))