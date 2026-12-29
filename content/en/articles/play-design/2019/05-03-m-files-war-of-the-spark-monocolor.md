---
id: cje90wyc
kind: article
lang: en
path: /en/articles/play-design/2019/05-03-m-files-war-of-the-spark-monocolor
title: 'M-files: War of the Spark – Monocolor'
published: '2019-05-03'
column_slug: play-design
column: Play Design
authors:
- slug: dan-musser-bfe6f90f
  name: Dan Musser
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    lang_detected: en
    capture_id: 1134265
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    captured_at: '2022-08-08 20:08:47+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    lang_detected: en
    capture_id: 1134265
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    captured_at: '2022-08-08 20:08:47+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    lang_detected: en
    capture_id: 1134265
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    captured_at: '2022-08-08 20:08:47+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    lang_detected: en
    capture_id: 1134265
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
    captured_at: '2022-08-08 20:08:47+00'
    rule: url.article_section
sources:
- document_id: cje90wyc
  url: https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
  page_key: magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
  lang: en
  template: drupal
  captured_at: '2022-08-08 20:08:47+00'
  capture_id: 1134265
  wayback_url: https://web.archive.org/web/20220808200847id_/https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: cje90wyc
  capture_id: 1134265
  url: https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
  wayback_url: https://web.archive.org/web/20220808200847id_/https://magic.wizards.com/en/articles/archive/play-design/m-files-war-spark-monocolor-2019-05-03
  captured_at: '2022-08-08 20:08:47+00'
  template: drupal
  sha256: df0dc7aa30329e43c548c62911bac0b0689b66583606da32abdec319879df79a
render_recovery: []
---
![](https://i.ormos.uk/fa/f7/faf79626a378410ba865c72ccca355ae4ee29d8e8d0c3380b5f181e2b713999e.jpg)

Greetings, fellow development enthusiasts. Our latest and greatest expansion set, *War of the Spark*, is finally out, and I am here to give you a look behind the mysterious Chain Veil of design, development, and whatever other fun dev words you've heard before!

*War of the Spark* is more story driven than most sets we make, and for that reason, I want take a small pause here and say that there are minor story spoilers in some of the commentary you are about to read. Please continue at your own peril.

Now that you are ready to continue, I also want to note that the style of this article is just a bit different than ones I have written in the past. Regular readers of the column will notice more depth. Instead of mentioning many cards briefly, I have decided to comment on slightly fewer cards but in more detail. I have also chosen cards with a bit more "juice" to their commentary.

Speaking of commentary, let's meet our cast of Wizards who have graced these cards with their words:

## Cast of Commenters

![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg)**DGH** – Dave Humpherys, lead set designer

![](https://i.ormos.uk/39/86/3986c2b117d52443524155fb683f803dfed074d3c8a6a7b491c36c132f752b92.jpg)**DSJ** – Donald Smith, Jr., play designer

![](https://i.ormos.uk/82/03/8203e54721fc4f012b32f121c1bbfb3c79d07e591c5e1d71d45433029e629cc1.jpg)**TOMR** – Tom Ross, former play designer

![](https://i.ormos.uk/dd/5b/dd5b36ed5c5c918218371bda13c7064cf292be614b36fc53d9679ecd6b71588e.jpg)**ELI** – Eli Shiffrin, rules manager

![](https://i.ormos.uk/af/ad/afad134c39a8069844fd333432659cc60d7d6b9581524321fb4ae35e443bbc9e.jpg)**ALLI** – Allison Medwin, digital product manager

![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)**TABAK** – Matt Tabak, senior editor

![](https://i.ormos.uk/19/49/1949645a01d310c86c6b0ac3edcf907cff356780740f155304fc31430b5cc543.jpg)**MDT** – Melissa DeTora, play designer

![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg)**AF** – Aaron Forsythe, senior director of R&D

![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)**ID** – Ian Duke, lead play designer

![](https://i.ormos.uk/4f/3a/4f3aa2e2a1e19b915eadfaf9bc9ed852d08c638ae80c921d9519889c1006bfce.jpg)**PTL** – Pete Lee, former lead exploratory designer

![](https://i.ormos.uk/39/49/3949c350f34b7a828d48a053045a7bc1cd1619c5e23b3276653cb8b0dea83f04.jpg)**EEF** – Ethan Fleischer, designer

![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg)**MJG** – Mark Globus, former director of product design

![](https://i.ormos.uk/a3/b8/a3b88e7d7f0d7e9bc111f4e1149c808d9a8720ad945e30ef48046e924f760e83.jpg)**DOUGB**: Doug Beyer, lead writer

![](https://i.ormos.uk/5c/bf/5cbfaea6502ae9342b6d573f9edd9b8ccac53be3a0cd16066f3c4780e4e7397c.jpg)**GJ** – Glenn Jones, editor

![](https://i.ormos.uk/ae/44/ae44f5efd1b347b79dac49271ca1bb3fe5f3043d0369f06e99b86aa894d36fc6.jpg)**ABRO** – Andrew Brown, play designer

![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg)**AP** – Adam Prosak, play designer

![](https://i.ormos.uk/38/4d/384d54b425483f8dec5ab2f5eade8939ef8377f5add7bcf7260b1674c5ac7335.jpg)**PC** – Paul Cheon, play designer

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**ERIK**: Erik Lauer, set designer

![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg)**GSV** – Gavin Verhey, product designer

![](https://i.ormos.uk/58/18/58182c8f04c91d292b0c044d72c2c3a5c48f40a95f28905aeed0ac4f507059d4.jpg)**NKM**: Nat Moes, former editor

![](https://i.ormos.uk/4d/df/4ddf17870927d1fa29f7c99e3b74f59ad7b39456776c837fd321939967d75c7b.jpg)**MT** – Mike Turian, principal product designer

![](https://i.ormos.uk/bb/51/bb512a638f0021d8fe3b4f1ad049759a64ce62ed693cc19982d1e841c5f95c9b.jpg)**DBURD** – Dan Burdick, former play design manager

![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)**MJJ** – Mons Johnson, Duel Masters lead developer

![](https://i.ormos.uk/85/af/85af9384b993c201d89b83c6d7a339df4e96bd1ec5030b95718b98f9c41dab33.png)**DMUS** – Dan Musser, play designer

* * *

**Tomik, Distinguished Advokist**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Tomik%2C+Distinguished+Advokist)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tomik%2C+Distinguished+Advokist)

DGH: New text (for Legacy?)

DGH: Also added flying

DSJ: This rate might make the cut to fill the last few slots in [FFL](/en/articles/play-design/2017/07-07-designing-hour-of-devastation-cards-to-meet-ffl-goals)'s white weenie decks. Not a bad thing, but something to keep an eye on.

TOMR: Cool card! Definitely going in my WW FFL deck. Can the wording be tweaked to stop [World Shaper](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=World+Shaper)? Like "Lands can't enter the battlefield from your opponent's graveyard"?

DGH: Changing to Tom's suggestion. Need to reality check this with [Fall of the Thran](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fall+of+the+Thran).

DGH: New last paragraph. Check again with rules/editing. Check with digital.

ELI: Better than "can't leave the battlefield"; I think it's fine. Will investigate more.

ALLI: *MTG Arena*'s given the thumbs up to "lands can't leave opponents' graveyards."

ALLI: Following a *Magic Online* conversation, here are proposed new words to dodge the "can't prevent impossible decisions" problem:

Flying  
 Lands can't be the target of spells or abilities your opponents control.  
 When Tomik enters the battlefield, exile all land cards from all graveyards.  
 If a land card would be put into a graveyard from anywhere, exile it instead.

TABAK: While this barely fits at minimum, that is a dumpster fire of a card. By the time I get done reading the third ability, I've forgotten what the first one does.

ELI: You forgot what flying does?! Oh, dear.

MDT: With this text, opponent can't target their lands with positive effects like Nissa's animate land etc. Is that the intent?

DGH: Yes, since I want to stop Dark Depths–type shenanigans, which probably means this has to be the case.

AF: I assume this shows up some in Standard as a [French vanilla](/en/articles/makingmagic/2017/10-16-odds-ends-ixalan-part-2#vanilla-creatures).

ID: Yes, and to turn on the creature land.

Tomik was an interesting example of finding words that match the intended goal of the card. Dave wanted a card that could see some Eternal play, interacting with cards that mess around with lands and graveyards. Additionally, it was important that the card be useful in Standard. As you can see from the discussion above, there were many proposals to try and achieve these goals.

But what specific cards did we want to have this interact with? Which cards would still function even with Tomik on the battlefield? Which words function on *Magic Online* and *MTG Arena*? These were all questions that the development team was left to answer.

As a 2/3 flying creature that only costs two mana, Tomik would see Standard play without much more in his text box. Check. With 3 toughness, Tomik would survive one hit from the legacy Lands deck's most potent removal spell, [Punishing Fire](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Punishing+Fire). Check. Having land cards be mostly untargetable, regardless of their location, significantly hinders decks looking to abuse them. Check. Both digital offerings could implement this set of rules text without issue. Check.

For more on [Tomik, Distinguished Advokist](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tomik%2C+Distinguished+Advokist), you can check out Melissa's preview article [here](/en/articles/card-preview/2019/04-05-tomik-distinguished-advokist).

* * *

**Gideon Blackblade**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=460940)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=460940)

PTL: New design from Mark Rosewater.

DGH: His static is supposed to affect himself?

PTL: Static "creatures you control get +1/+1" -> "Attacking creatures you control have first strike."

EEF: This turns into a Soldier. Classic Gideon.

DGH: Creature slot

DGH: Redesigned. Is lifelink okay here character-wise?

DOUGB: Lifelink is okay

MJG: Sweet!

ELI: The forced sacrifice on the last ability implies that Gideon has to survive the -6 to get to exile a thing. Is it really necessary? Another card spotlights his self-sacrifice.

DGH: Will move the sacrifice to the second sentence to see if that helps if that is part of the issue?

DGH: Added a loyalty

DGH: Down to three mana

DGH: Demote to rare

DOUGB: Story-wise, Gideon's sacrifice is to keep Liliana alive, not to kill a thing. Exiling something isn't wrong for his card, but I'd prefer it not be paired with "sacrifice me."

DGH: Makes sense. Will rethink this one.

DGH: Deleted sac as part of the last ability to maybe lessen the creative concern, since I think it was there in part for flavor but contradicting it.

DGH: Back to mythic rare

GJ: This Gideon looks really cool.

Gideon started with the normal song and dance—one of his abilities turned him into a creature. Once a creature, his static ability would affect himself and other creatures you control. But Dave had something else up his sleeve this time. Since every iteration of Gideon has always had an ability to make himself a creature, why not turn *that* into the static! People loved this change, and we moved forward from there.

Earlier versions of Gideon required his ultimate to also sacrifice himself. Often when using the ultimate, Gideon's loyalty would be reduced to 0 and would be sacrificed for that reason before his ability caused you to sacrifice him. Eli pointed this out, and a discussion about why Gideon was being sacrificed at all was sparked. Doug came to the rescue and illuminated us all to the story moment where Gideon sacrifices himself to save Liliana. If his card was sacrificing itself to exile a creature, that wouldn't really highlight the story moment very well. Plus, [Gideon's Sacrifice](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gideon%27s+Sacrifice) was already being depicted on its own card.

Story has always helped guide the text that shows up on cards, however, you can see the impact of that here more than in most sets. As a reward, you get a slightly stronger Gideon that does not require him to sacrifice himself. Rejoice!

* * *

**Augur of Bolas**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Augur+of+Bolas)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Augur+of+Bolas)

DGH: Reprint from *Magic 2013*

MJG: Nice reprint!

ABRO: This is nice.

PC: Is there potential here to make a new variant that allows you to get planeswalkers as well?

DGH: Reprinting cards with PW names is super powerful here, especially one for Bolas.

AP: The glue for one of my favorite Standard decks of all time (White-Blue Flash). I am unreasonably excited to cast this again.

TABAK: I too am excited for you to put the top three cards of your deck on the bottom.

Holy Bolas, that's a beautiful piece of art. Great work, [Alex](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5b%22Alex+Konstad%22%5d)!

Paul's suggestion is exciting, but Dave has an excellent point. With 37 planeswalkers (if you count the Tezzeret Buy-a-Box promo), *War of the Spark* had a high demand for Planeswalker-related cards from both functional and story perspectives. Regardless of how well [Augur of Bolas](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Augur+of+Bolas) works with planeswalkers, it has proven itself as a viable Constructed option in the past. That fact combined with name dropping the big bad of the set made it a slam dunk instead of creating a new card to fill that role.

* * *

**Spark Double**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Spark+Double)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spark+Double)

DGH: New from Jules

ID: This seems really cool to me. Having two of the same planeswalker or legend opens up a lot of fun deck building.

ELI: Narrower Clone at 3U is a little sad. Can we get away with this at 2U or 1UU?

GSV: Does this need to be limited to your own stuff?

DGH: From quick conversations, it sounds like this would likely need to cost one more mana to hit opposing stuff.

AF: *Magic 2019* has "Clone your own creature" for 2U at uncommon. It seems hitting a planeswalker costs a lot here.

DGH: Is adding proliferate to this unreasonable?

DGH: Added proliferate

GSV: I would check with rules to make sure the templating here works. Loading proliferate into an "as" trigger smells like something that could have trouble working to me.

DGH: Fair. Added that without thinking about the "as." Will make it its own trigger.

DGH: Help? Does [ETB](/en/articles/play-design/2017/07-14-the-m-files-hour-of-devastation-part-1#enters-the-battlefield-effects) work on opposing cloning? It loses other text. Does this need some sort of "except" text? Maybe it's just supposed to enter with loyalty or +1/+1.

DGH: Never mind on some of the last comment, but this still could use editing/rules help I'd guess.

DGH: Words from Eli

TABAK: Fun fact: it can qualify for both bonuses. Hello, Gideon.

ELI: This set's Gideon but no other Gideons.

DGH: Any loops here with persist (or similar stuff) that we care about?

MDT: Does this need "you control"? Already is restrictive with only targeting legendaries. [Clever Impersonator](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Clever+Impersonator) wasn't over the line.

ERIK: I like this one more than [Clever Impersonator](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Clever+Impersonator); it is 1 loyalty stronger with your own planeswalker but does not discourage your opponent from playing planeswalkers.

DGH: I like the "you control." I would be interested in letting this copy nonlegendaries without the counter, but it isn't clear that is easy to word? Eli, Tabak?

ELI: See Templating Comments for a first draft of words for that. Not entirely thrilled with it, but there's so many clauses.

DGH: Trying Eli's words since I think we want that functionality to make this a bit less narrow, and assuming we can afford an improved clone in this way.

ELI: For what it's worth, Tabak and I will hammer on the words more for something better if this sticks around; we know the words are quite a weird mouthful.

DSJ: This will be the fourth blue "Clone your own creature" card in the FFL.

AF: Hard to read.

DGH: Changed to get counter even if it is not legendary

DGH: Reordered sentences to move the counter nearer the clone part so it didn't sound related to the legendary part.

DGH: Why do clones need "you may have"?

ELI: So you're not forced to copy creatures with drawbacks if the board state changes in between casting and resolving. Note that this isn't an extra click for digital; the choice is "pick a creature or don't," not "y/n? pick a creature."

Definition time. A *clone* is the shorthand name for cards that copy other cards, named after the [original card](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=99) from *Limited Edition (Alpha)*.

At the beginning, [Spark Double](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spark+Double) only copied your own legendary creature or planeswalker. There were some interesting rules interactions that came up during the development of good ol' Sparky here. What happens when you add a proliferate trigger to an "as this enters the battlefield" ability? Certainly, adding proliferate rules text after the required words necessary for a clone would make a card too long.

The reason Dave was looking for something additional this card could do was because reducing the converted mana cost to 3 was just a bit too powerful for Standard. During that exploration, he suggested [Spark Double](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spark+Double) come into play with an extra +1/+1 counter or loyalty. That ended up being the boost the card needed to deserve its cost of 4. At some point, it also gained the ability to clone nonlegendary things you control, adding even more power!

You'll have noticed that recent designs of most cards that involve cloning only let you copy your own things. This is mostly because of Erik's point, it feels super bad when you play your really cool, expensive card only for your opponent to come back with a cheaper cloned version that could potentially destroy yours that very turn! Why did you even play your cool thing? If only you had never played your cool thing, your opponent couldn't have copied it and won the game. This negative line of thinking and emotional response can all simply be avoided by making a change to the way clone type cards are designed.

Finally, what's this about cloning Gideons? Without going into too much detail, clones "generally" only copy what you see printed on the card you are copying (unless that thing is also another copy, eww). For this reason, because [Gideon Blackblade](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gideon+Blackblade)'s static ability causes him to always be a creature on your turn, you will get both an extra loyalty and an extra +1/+1 counter if it's your turn. But since other Gideons are only creatures when something modifies them (usually their own loyalty ability), that effect would not be copied and [Spark Double](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spark+Double) would enter the battlefield only as a planeswalker if it were to copy one of those.

* * *

**Bolas's Citadel**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Bolas%27s+Citadel)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bolas%27s+Citadel)

DGH: New scary design. Template help likely needed, especially as far as playing lands.

DGH: Trying Eli's clearest wording suggestion.

GSV: I am excited to build with this!

ELI: Per Dave via desk chat, changed to pay life rather than mana instead of life plus mana.

DGH: New words to better capture intent

JDR: This is terrifying and sweet. [Heroes' Reunion](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Heroes%27+Reunion) deck, here I come!

GSV: Wow. I am excited to brew with this. Definitely feels like it could be mythic rare to me.

ABRO: Agree with Gavin, feels mythic rare. Also cool.

NKM: This feels dangerous in Vintage, maybe Legacy too? I think I can play this turn one and then play the rest of my deck.

ALLI: The land ability here doesn't feel mono-black at all, even in the context of being able to play any nonland as well.

DGH: Reordering abilities so you see lands part after the life part, might help a tiny bit?

NKM: This is really powerful in storm combo.

DGH: New words. Still likely some color pie issues.

ERIK: Isn't this a lot stronger than Ad Nauseam in a one-turn-kill deck?

ELI: You get stopped if you hit a second land.

NKM: The deck I build with this card will have 0-1 land.

GJ: This card looks quite solid in Vintage and probably on par with Legacy options.

MT: Seems mythic rare

MJJ: Seems busted

DGH: Look at words for 2 life for a land (only one per turn still).

ELI: Add on a new ability "Whenever you play a land from your library, CARDNAME deals 2 damage to you." Be wary of how much that sounds like it lets you play more than one land, though.

DGH: Are there life-loss words to match the spells part? Damage looks weird.

DGH: Put in some likely inaccurate words.

DBURD: Taking 2 damage for playing a land reads inelegantly. Would rather try at six mana.

DGH: Up to six mana. Reverted the life loss for land.

AF: Seems amazing. And terrifying. I approve.

DGH: Added a tap ability.

DGH: Does this fit still, I'd guess?

MJJ: If ten isn't enough, [Mayhem Devil](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mayhem+Devil) can provide the other ten.

TABAK: Confirm sacrificing itself to the last ability is okay?

TABAK: Dave said that's okay.

I love this card. Who wants to pay mana for spells? Not me. Nope.

All right, all right, the development story here is quite interesting, so let's focus on that. First off, you can see from the comments that the card started at five mana but had some awkward text that made you pay life to play lands sitting on top of your deck. We felt that playing a land for zero life was a little too generous for a five-cost card, even if you were still restricted to only playing one land per turn because of game rules. No one liked having to put special rules on the card so that you had to pay life for lands, so we thought it might be reasonable to increase the mana cost to six and let lands come in for free (still only one per turn).

Even costing six mana, [Bolas's Citadel](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bolas%27s+Citadel) proved strong and scary in FFL. But also, *really exciting*! Sometimes, with enough setup, turns would take many minutes while playing ten to fifteen cards (or more) off the top of your deck. Going through all that work, the player would generally win with a ton of permanents, even if they had to pass the turn then attack for hundreds on their following turn. When we realized the player was likely to win anyway, we decided to try and cut that time down a bit by adding the activated ability you see now. Instead of taking many minutes to produce a huge board of permanents then kill your opponent later, you could just sacrifice most of those permanents and kill them now. Genius.

* * *

**Ilharg, the Raze-Boar**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ilharg%2C+the+Raze-Boar)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ilharg%2C+the+Raze-Boar)

DGH: New design

EEF: I would prefer it if this God didn't have the same mechanic as the God-Eternals. Lean into the difference.

ELI: +1 EEF

TABAK: Review: Is this really a God? No matter what we choose, *do not anger the Boar God.*

PC: Cool ability, but I would have guessed that you have to sacrifice the creature at end of combat much like [Through the Breach](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Through+the+Breach)/[Sneak Attack](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sneak+Attack). Feels more green otherwise.

DGH: Added return to hand to be less green.

AP: Does this not die to third from the top of your library like the other Gods?

ELI: @AP, Ilharg isn't a God-Eternal though.

GJ: Contending for my favorite card in the set.

DGH: 5/5 -> 6/6

DGH: God -> Avatar per Doug. See if this helps with the card not having God-like mechanical text.

DOUGB: Back to God.

DGH: Adding in the God-Eternal text too.

Ilharg, the mythical Boar God from Gruul stories of old. As you can see, there was some tension on whether we should use the same text to prevent permanent death here as we did on the God-Eternals in the set. In the end, all *War of the Spark* creatures with the God subtype were treated with the same ability. Do you think Ilharg should have received different treatment?

Outside of story concerns, Paul had a great point. Green loves creatures more than red, and if we don't highlight that somehow, the color pie can get mushy. As a red card, there should be some way Ilharg puts creatures into play differently than green does. A green card would simply put the creature into play and be done with it. Dave's solution was that the creature would return to the hand at the end of turn. This way, green still treats creatures a little better and the line between red and green cards remains intact!

* * *

**Evolution Sage**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Evolution+Sage+)](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Evolution+Sage+)

DGH: Changed to landfall, is this rate reasonable?

DGH: +1/+1

DGH: 3G 3/3 -> 2G 1/1

PC: This card has been very impressive in Limited.

YS: Exciting with [Scapeshift](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scapeshift).

DMUS: Love it

KEN: Very Commander-relevant.

DGH: 1/1 -> 2/1

DGH: 2/2?

ID: 2/1 -> 2/2. Buff and Chainwhirler.

DGH: 2/2 ->3/2

The evolution of this Sage is truly inspired by the Simic Combine. Fun and impressive in Limited, exciting for Commander. As [Evolution Sage](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Evolution+Sage) grew in our hearts, so did it grow in its stats. Once it became a three-drop, it just kept getting bigger and bigger. Eventually evolving into the swole Sage you see today. Thanks a lot, [Goblin Chainwhirler](https://web.archive.org/web/20190503000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Chainwhirler).

What will you be proliferating with your land drops?

* * *

Would you look at that? Out of time already. Join me next time for all the exciting multicolor goodness. Spoiler alert: Sparks will fly!

Dan Musser  
[@daniis7](http://www.twitter.com/daniis7)