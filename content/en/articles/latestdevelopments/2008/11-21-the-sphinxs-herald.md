---
id: 3e0bqmqs
kind: article
lang: en
path: /en/articles/latestdevelopments/2008/11-21-the-sphinxs-herald
title: The Sphinx's Herald
published: '2008-11-21'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: miketurian
  name: Mike Turian
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    lang_detected: en
    capture_id: 734861
    url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    captured_at: '2021-12-04 16:47:53+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    lang_detected: en
    capture_id: 734861
    url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    captured_at: '2021-12-04 16:47:53+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    lang_detected: en
    capture_id: 734861
    url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    captured_at: '2021-12-04 16:47:53+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    lang_detected: en
    capture_id: 734861
    url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
    captured_at: '2021-12-04 16:47:53+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - b263p0zh
  - m7aht99f
sources:
- document_id: 3e0bqmqs
  url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
  page_key: magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
  lang: en
  template: drupal
  captured_at: '2021-12-04 16:47:53+00'
  capture_id: 734861
  wayback_url: https://web.archive.org/web/20211204164753id_/https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
- document_id: b263p0zh
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/13
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/13
  lang: en
  template: aspx
  captured_at: '2013-09-21 13:27:48+00'
  capture_id: 613020
  wayback_url: https://web.archive.org/web/20130921132748id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/13
- document_id: m7aht99f
  url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-21
  page_key: magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-21
  lang: en
  template: drupal
  captured_at: '2022-10-04 18:52:38+00'
  capture_id: 734865
  wayback_url: https://web.archive.org/web/20221004185238id_/https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-21
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: 3e0bqmqs
  capture_id: 734861
  url: https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
  wayback_url: https://web.archive.org/web/20211204164753id_/https://magic.wizards.com/en/articles/archive/latest-developments/sphinxs-herald-2008-11-20
  captured_at: '2021-12-04 16:47:53+00'
  template: drupal
  sha256: a97f4cd6a40c55966ef7a9d4fd14776c1bdd13b1ffe2b77e273a5469eabc080e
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
  occurrences: 1
---
*As part of a special series, Latest Developments will be hosting a whole run of guest slots from some of the many people who work on **Magic** development. Enjoy!*  
 –Kelly Digges, **magicthegathering.com** editor

Hello, hello!

Last week, everyone's favorite Serious Fun author and **magicthegathering.com** editor, [Kelly Digges](https://web.archive.org/web/20081121000000/https://magic.wizards.com/Magic/Magazine/Archive.aspx?author=Kelly%20Digges), asked me to write this week's column, and let me know the theme of the week was Esper.

I went into the think tank, as I always do. Esper, Esper, Esper. After I discover I am writing an article, I wander around with an eye towards what direction I will take this column. My first thought was to discuss Esper development, how we gave life to the artifact shard, but then my brain went back to a particular disagreement I had with Mark Rosewater over [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign). I knew what my topic would be: Sphinxes.

Let us play a word association game: I'll say a word, and you say what comes to your mind.

Sphinxes ...

...

... Riddles!

![Cerulean Sphinx](https://i.ormos.uk/ad/76/ad76d819ee0346a7a31f21c0fc9d939d599c2bb508652ea9c4516a0f92f26cee.jpg)

The Riddle of the Sphinx

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Petra+Sphinx)](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx)

From [Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx):

> "*What walks on four legs in the morning, two legs in the afternoon, and three legs in the evening?"*

This riddle originates in Greek Mythology; the Sphinx guarded the city of Thebes, asking each traveler. Oedipus solved the riddle, answering "Man."

[Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx) asks its target to guess what the top card of their library is. A right answer rewards them with the card; a wrong one and the card is milled. Considering the Sphinx of Greek mythology would devour the owner of an incorrect guess, milling for one card doesn't seem like such a harsh punishment.

The riddle I won't be able to solve is: why is [Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx) a white card? Sphinxes are very blue. They are a mythological creature that is known for placing value on knowledge above all else. What could be bluer than that?

The other riddle behind [Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx) is: why doesn't it fly? Every (non-Goat) Sphinx in **Magic** flies, except for the [Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx).

![Isperia the Inscrutable](https://i.ormos.uk/12/de/12de5084afa4743d1e056a91d658a2bc3ca141948441abe67f4e42b81efe17ae.jpg)

The Modern Era

Around the time of *Ravnica: City of Guilds*, Brady Dommermuth presented to Development the idea of the iconic big creature. He wanted to make sure that each color had a go-to creature type for big creatures that would represent itself well.

I'm sure you can guess what red's creature was ....

Dragons!

And white's?

Angels!

But some of the colors' best options were unclear. For instance, black has Demons and Vampires. Green has Elementals and Beasts. Blue has, well, Shapeshifters. The problem with Shapeshifters as an iconic race is that they are by definition hard to define.

Sphinx, on the other hand, represents itself well as a creature type that feels blue because of the value it places high value on wisdom and intelligence. More importantly, Sphinxes allow for awesome designs. *Ravnica* was the first set to try out Sphinxes with [Cerulean Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cerulean+Sphinx) and [Belltower Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Belltower+Sphinx).

<table><tbody><tr><td><div><div><a href="https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cerulean+Sphinx"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Cerulean+Sphinx"></a></div></div></td><td><div><div><a href="https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Belltower+Sphinx"><img alt="" src="https://i.ormos.uk/81/21/8121623c13557359195551dc416d2f84dfb32f0a456643a673b4a88a00318a2f.jpg"></a></div></div></td></tr></tbody></table>

**Magic** Ramp;D was trying on Sphinxes for size. **Magic** hadn't had a Sphinx since [Mistform Ultimus](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mistform+Ultimus), and [Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx+) before that. Neither of the *Ravnica* Sphinxes even came with a riddle in the flavor text. We started off with cards that didn't represent the intelligence side of Sphinxes as much as the big flying creature side.

With *Coldsnap*, the land of snow and ice brought us [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx). [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx) plays much more heavily on the idea that Sphinxes present riddles. It isn't an easy card to figure out what to do with.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Vexing+Sphinx)](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx)

Each turn you discard to the [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx), the number of cards you will draw when it goes to the graveyard grows. One way to use the Sphinx is with reanimation. Any discard always makes for a nice combo with reanimation. Another combo is to use [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx) with cards like [Squee, Goblin Nabob](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Squee%2C+Goblin+Nabob) that return to your hand again and again. Or you could take advantage of the return of madness in *Time Spiral* with the discard ability.

Finally, the [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx) isn't bad as a straight-up beater. The trick with cumulative upkeep is that it gives one additional age counter before the card disappears. So if you play the [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx), discard one card to it on the next turn, attack for 4, and then don't pay the cumulative upkeep, you will get to draw 2 cards during that upkeep. 

The fact that we wanted to make Sphinxes start feeling more iconic led us to place [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx) at rare. At the end of the day, I think [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx) is a fun card, but just a tad too out there for showing off how cool Sphinxes can be.

Before I get to the Esper Sphinxes, I wanted to briefly touch upon [Isperia the Inscrutable](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Isperia+the+Inscrutable) and [Serra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Sphinx). 

<table><tbody><tr><td><div><div><a href="https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Isperia+the+Inscrutable"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Isperia+the+Inscrutable"></a></div></div></td><td><div><div><a href="https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Sphinx"><img alt="" src="https://i.ormos.uk/47/97/4797cc990fb8c9c5f2bcf5a04d86be5ca251c2db7703c4341f4afba890539907.jpg"></a></div></div></td></tr></tbody></table>

[Isperia](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Isperia) shows how we can make a splashy Sphinx. The combination of big power / toughness numbers, legendary, and flying get [Isperia](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Isperia) started down the path to Sphinx success. The guessing game ability is kooky but fun. First, you need to figure out a card in your opponent's hand. Then you need to have built your deck to fetch out another awesome flier.

[Serra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Sphinx) was a "timeshifted" [Serra Angel](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Angel) from *Planar Chaos*. Moving a creature into blue with vigilance wasn't revolutionary to be sure. What it does offer is the opportunity to show how Alpha could have been a different world.

![Sphinx Sovereign](https://i.ormos.uk/42/d2/42d2d02a2b67ca3dddbdb008378ce0765412655ebd37697d67298fec46dea377.jpg)

Esper Sphinxes

Up until *Shards of Alara*, we have seen two categories of Sphinxes: the Sphinxes that are simple blue fliers ([Serra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Sphinx), [Belltower Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Belltower+Sphinx) and [Cerulean Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cerulean+Sphinx)) and the Sphinxes that add a Sphinx-like riddle to game play and deck building ([Isperia the Inscrutable](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Isperia+the+Inscrutable), [Petra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Petra+Sphinx), and [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx)).

This presented a larger issue for **Magic** Ramp;D to answer: what do we want Sphinxes to represent and how?

We were committed to making Sphinx an iconic race, but what would be the best way? We couldn't continually do complicated challenge cards like [Vexing Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vexing+Sphinx) and expect them to resonate with our less experienced players. At the same time, while [Serra Angel](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Angel) may have been a totally awesome creature in Beta, I didn't expect experienced players to go heads over heels about [Serra Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serra+Sphinx).

Esper brings three new Sphinxes to **Magic**. [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign), [Sharding Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharding+Sphinx), and [Sharuum the Hegemon](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharuum+the+Hegemon) were all revealed when **Magic** travelled to Alara. They each tried to strike a balance between making Sphinxes present awesome riddles and not being so tricky that people don't use them.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sphinx+Sovereign)](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign)

[Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign) was the cause of my argument with Mark Rosewater. The *Shards of Alara* development team, led by Devin Low, spent many hours on our cycle of legendary creatures. We knew that since *Shards of Alara* would have Heralds to fetch the big iconics, those big creatures—such as [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign)—would be under extra scrutiny. Each card had to be an awesome, fetch-worthy bomb.

One thing that I looked at in figuring out whether a card was a worthy bomb was by looking at the card through Timmy's eyes. We wanted to make sure they felt awesome. Of Timmy, Johnny, and Spike appeal, the things that make a card awesome to Timmy most represent the qualities we value in big, iconic creatures. 

Here was the ability from the original design that was submitted:

> Flying  
>  At the end of your turn, if CARDNAME is untapped, gain 3 life. At the end of your turn, if CARDNAME is tapped, lose 1 life and draw a card.

The development team changed it to (and it was printed as):

> Flying  
>  At the end of your turn, you gain 3 life if CARDNAME is untapped. Otherwise, each opponent loses 3 life.

So what were Mark Rosewater and I arguing about? I wanted to add the line of text "U: Tap or untap [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign)."

I felt that a Sphinx as powerful as [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign) would be able to control itself so well that it could decide which ability it wanted to have on any given turn. I liked that it made the card "more awesome" by reducing the tension.

Mark countered that "Decision trees are awesome." Mark wanted the [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign) to provide a decision to its owner. Should I tap and attack for 6 damage (and then 3 more), or stay back and gain 3 life?

The "[Twiddle](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Twiddle)" ability lived on [Sphinx Sovereign](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx+Sovereign) for a month and then was removed, leaving the card clean, simple, and a bit less "tricky."

Sharding Sphinx

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sharding+Sphinx)](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharding+Sphinx)

For the longest time in *Shards of Alara* development, [Sharding Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharding+Sphinx) would make a 1/1 flying Thopter each time a flyer you controlled dealt damage. Shortly, we came to our senses. Why would an Esper Sphinx "shard" when a flier dealt damage? That doesn't make any sense. We changed it to trigger on artifact creatures.

At the same time, [Sharding Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharding+Sphinx) was picked as one of the many *Shards of Alara* cards included in [**Duel of the Planeswalkers**](https://web.archive.org/web/20081121000000/https://magic.wizards.com/magic/digital/article.aspx?x=mtg/digital/duels/whatis). Wizards of the Coast is coming out with **Duel of the Planeswalkers** for the Xbox 360 Live Arcade next year, and **Magic** Ramp;D has worked with the game's creators to make sure every element is great.

One way in which **Duel of the Planeswalkers** works differently than paper **Magic** is the timer. In a game of **Magic**, you must wait patiently for your opponent to make their decision. Since **Duel of the Planeswalkers** is a video game, we still give you plenty of time and the stack still exists, but the game doesn't just wait forever for you to OK a given action.

Tom LaPille found out that it doesn't wait forever the hard way. Devin Low attacked him with a [Sharding Sphinx](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharding+Sphinx) and a lot of little artifact creatures. Tom wanted to play [Fog](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fog) and then attack back for the win. Unfortunately for Tom, he didn't interrupt the game in time, and Devin got too many flying Thopter tokens. Poor Tom!

Sharuum the Hegemon

> *To gain audience with the hegemon, one must bring a riddle she has not heard.*

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sharuum+the+Hegemon)](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharuum+the+Hegemon)

At one time [Sharuum the Hegemon](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharuum+the+Hegemon) brought a riddle of her own to the table. She made you wonder: What does that copy represent? And how about that one? And that one over there? When [Sharuum the Hegemon](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharuum+the+Hegemon) dealt combat damage to a player, you got to make a token copy of another artifact in play. So Sharuum would leave token copies of artifacts all over the board. While copying artifacts all over the place is fun, the scattering of Obelisks and small artifacts all over the board was just too much to keep track of.

Instead we went with:

> Flying  
>  When CARDNAME comes into play, you may return target artifact card from your graveyard to play.

This card made my developer senses tingle. The ability to reanimate into play has the secret recipe to many broken **Magic** cards. [Disciple of the Vault](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Disciple+of+the+Vault), a sacrifice outlet, and two Sharuum are an instant win. We tried [Sharuum the Hegemon](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sharuum+the+Hegemon) in lots of our FFL playtest decks and gave it our developer stamp of approval! With a lot of new artifact permanents coming out in Esper, Sharuum lets you set up many awesome combos.

Kelly Digges took advantage of Sharuum as his General in Elder Dragon Highlander. Take a look at his deck in his most recent column, [General Mayhem](https://web.archive.org/web/20081121000000/https://magic.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/sf/13). He mentions that I played [Buried Alive](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Buried+Alive) and got [Lord of the Pit](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lord+of+the+Pit), [Dwarven Blastminer](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dwarven+Blastminer), and [Havoc Demon](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Havoc+Demon) into my graveyard out of my [Rakdos the Defiler](https://web.archive.org/web/20081121000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rakdos+the+Defiler) deck. Kelly joked in his article, "Mike assured us that this was his entire plan, and he certainly wasn't going to do anything with all those cards in his graveyard. Uh-huh."

But I really didn't have anything to do with those cards! Here is my deck list, in case you feel the need to play a Demon deck:

<section class="archive-deck" data-deck id="rakdos_the_defiler">
<h2>Rakdos the Defiler</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (98)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (9)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDemonic%5D+%5BHordes%5D">Demonic Hordes</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDwarven%5D+%5BBlastminer%5D">Dwarven Blastminer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrinning%5D+%5BDemon%5D">Grinning Demon</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHavoc%5D+%5BDemon%5D">Havoc Demon</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKagemaro,%5D+%5BFirst%5D+%5Bto%5D+%5BSuffer%5D">Kagemaro, First to Suffer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKuro,%5D+%5BPitlord%5D">Kuro, Pitlord</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLord%5D+%5Bof%5D+%5Bthe%5D+%5BPit%5D">Lord of the Pit</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRakdos%5D+%5BAugermage%5D">Rakdos Augermage</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTaurean%5D+%5BMauler%5D">Taurean Mauler</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (20)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BArc%5D+%5BLightning%5D">Arc Lightning</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDiabolic%5D+%5BTutor%5D">Diabolic Tutor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBarter%5D+%5Bin%5D+%5BBlood%5D">Barter in Blood</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBuried%5D+%5BAlive%5D">Buried Alive</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChainer%5D+%5BEdict%5D">Chainer's Edict</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDamnation%5D">Damnation</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDecree%5D+%5Bof%5D+%5BPain%5D">Decree of Pain</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDemonfire%5D">Demonfire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDemonic%5D+%5BTutor%5D">Demonic Tutor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEarthquake%5D">Earthquake</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFirebolt%5D">Firebolt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlamebreak%5D">Flamebreak</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInsurrection%5D">Insurrection</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPhyrexian%5D+%5BPurge%5D">Phyrexian Purge</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPillage%5D">Pillage</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRuination%5D">Ruination</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThreaten%5D">Threaten</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVoid%5D">Void</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVolcanic%5D+%5BHammer%5D">Volcanic Hammer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWheel%5D+%5Bof%5D+%5BFortune%5D">Wheel of Fortune</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (17)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBeacon%5D+%5Bof%5D+%5BDestruction%5D">Beacon of Destruction</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChar%5D">Char</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDark%5D+%5BRitual%5D">Dark Ritual</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDemonic%5D+%5BConsultation%5D">Demonic Consultation</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDisembowel%5D">Disembowel</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHidetsugu%5D+%5BSecond%5D+%5BRite%5D">Hidetsugu's Second Rite</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIncinerate%5D">Incinerate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BBolt%5D">Lightning Bolt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPrice%5D+%5Bof%5D+%5BProgress%5D">Price of Progress</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPulse%5D+%5Bof%5D+%5Bthe%5D+%5BForge%5D">Pulse of the Forge</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRack%5D+%5Band%5D+%5BRuin%5D">Rack and Ruin</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BReiterate%5D">Reiterate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSeething%5D+%5BSong%5D">Seething Song</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShock%5D">Shock</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShunt%5D">Shunt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSmother%5D">Smother</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWord%5D+%5Bof%5D+%5BSeizing%5D">Word of Seizing</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFellwar%5D+%5BStone%5D">Fellwar Stone</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLightning%5D+%5BGreaves%5D">Lightning Greaves</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMind%5D+%5BStone%5D">Mind Stone</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPyrite%5D+%5BSpellbomb%5D">Pyrite Spellbomb</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BManabarbs%5D">Manabarbs</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPhyrexian%5D+%5BArena%5D">Phyrexian Arena</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpiteful%5D+%5BVisions%5D">Spiteful Visions</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (45)</h4>
<ul>
<li data-quantity="16"><span class="archive-deck-quantity">16</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="19"><span class="archive-deck-quantity">19</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBloodstained%5D+%5BMire%5D">Bloodstained Mire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKeldon%5D+%5BMegaliths%5D">Keldon Megaliths</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRix%5D+%5BMaadi,%5D+%5BDungeon%5D+%5BPalace%5D">Rix Maadi, Dungeon Palace</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShadowblood%5D+%5BRidge%5D">Shadowblood Ridge</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShinka,%5D+%5Bthe%5D+%5BBloodsoaked%5D+%5BKeep%5D">Shinka, the Bloodsoaked Keep</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShizo,%5D+%5BDeath%5D+%5BStorehouse%5D">Shizo, Death's Storehouse</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSulfurous%5D+%5BSprings%5D">Sulfurous Springs</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemple%5D+%5Bof%5D+%5Bthe%5D+%5BFalse%5D+%5BGod%5D">Temple of the False God</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThawing%5D+%5BGlaciers%5D">Thawing Glaciers</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUrborg,%5D+%5BTomb%5D+%5Bof%5D+%5BYawgmoth%5D">Urborg, Tomb of Yawgmoth</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  
![](https://i.ormos.uk/89/85/89852609327fa6551b9ff454044f154ca0dcc70d8c02528c7f8a0af9cdf2c6fa.jpg)

Elder Dragon Highlander is a great format for fun multiplayer play. If you want to win, I wouldn't recommend my deck. Kelly's seemed a lot better than mine. 

Before I go I wanted to let people know that I will be a VIP on [the first ever **Magic** Cruise](http://legionevents.com/cruise/) from February 7-11. We will be celebrating the release of *Conflux* with Launch Parties, Leagues, and more! I will be there talking about the making of *Conflux*, answering any questions people have, and doing a lot of gunslinging. You can even [win a spot on the cruise](https://web.archive.org/web/20081121000000/https://magic.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/feature/13a) on **Magic Online**! 

This week I will leave you with a riddle. If you have a good riddle, go ahead and post it in the forums!

> *What is black when you buy it, red when you use it, and grey when you throw it away?*