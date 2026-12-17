---
id: jjsqrkms
kind: article
lang: en
path: /en/articles/latestdevelopments/2010/05-28-controlling-the-rebound
title: Controlling the Rebound
published: '2010-05-28'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: tom-lapille-059233bf
  name: Tom LaPille
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    lang_detected: en
    capture_id: 719879
    url: https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    captured_at: '2022-06-25 10:48:19+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    lang_detected: en
    capture_id: 719879
    url: https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    captured_at: '2022-06-25 10:48:19+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    lang_detected: en
    capture_id: 719879
    url: https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    captured_at: '2022-06-25 10:48:19+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    lang_detected: en
    capture_id: 719879
    url: https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
    captured_at: '2022-06-25 10:48:19+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: jjsqrkms
  url: https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
  page_key: magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
  lang: en
  template: drupal
  captured_at: '2022-06-25 10:48:19+00'
  capture_id: 719879
  wayback_url: https://web.archive.org/web/20220625104819id_/https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
- document_id: jjsqrkms
  url: https://www.wizards.com/magic/magazine/Article.aspx?x=mtg/daily/ld/92
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/92
  lang: en
  template: aspx
  captured_at: '2013-07-01 22:17:45+00'
  capture_id: 623803
  wayback_url: https://web.archive.org/web/20130701221745id_/https://www.wizards.com/magic/magazine/Article.aspx?x=mtg/daily/ld/92
- document_id: jjsqrkms
  url: http://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-28
  page_key: magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-28
  lang: en
  template: drupal
  captured_at: '2017-09-06 15:24:04+00'
  capture_id: 719883
  wayback_url: https://web.archive.org/web/20170906152404id_/http://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-28
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: jjsqrkms
  capture_id: 719879
  url: https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
  wayback_url: https://web.archive.org/web/20220625104819id_/https://magic.wizards.com/en/articles/archive/latest-developments/controlling-rebound-2010-05-27
  captured_at: '2022-06-25 10:48:19+00'
  template: drupal
  sha256: 34f581f7b806886a9143f11cba8cec9bcde5d34fd9865f12abe7e6ba95bf9046
render_recovery:
- code: image_without_source
  element: img
  reason: The preview omitted the image because it had no usable source address.
  occurrences: 1
---
Earlier this week, Mark Rosewater wrote about how the rebound mechanic was one of the last pieces to be added to the design of *Rise of the Eldrazi*. By that point, the designers were almost done with their work, and although a few of their rebound cards made it all the way through to print, most of their effort was focused on making sure that rebound was a fun mechanic overall rather than making sure that individual rebound cards were as strong as they could be. Once they were satisfied that it was fun, they left the task of worrying about each individual rebound card to the developers. 

Matt Place and the *Rise of the Eldrazi* development team spent some of their early time wrestling with those cards and trying to figure out what effects made for good rebound cards. As it turned out, there are a number of perfectly fine **Magic** cards that make for pretty dumb-feeling rebound cards. For example, pretty much anything that increments or decrements something without caring about the board, felt silly. For example, the text boxes "Draw a card. Rebound", "Gain 2 life. Rebound", and "CARDNAME deals 3 damage to target player. Rebound", all make you wonder why you're doing the extra bookkeeping when you could just have everything up front and the effect would be pretty much the same.

The *Rise of the Eldrazi* developers found three main categories of effects that were natural and interesting to put on rebound cards. They are as follows:

Effects That Are More Interesting on Two Different Turns Than Twice Now

Upon discovering that some effects didn't feel worth the bother of doing twice, the obvious thing to do was identify effects that were worth the delay. One of our challenges was that there weren't a ton of them. Making a creature unblockable was an obvious choice, and that's where [Distortion Strike](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Distortion+Strike) came from. However, we had to reach a little further to find more of these. [Relentless Assault](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Relentless+Assault) is a place we sometimes go, and it turns out that attacking twice per turn is a fine thing to do twice. [Surreal Memoir](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Surreal+Memoir), on the other hand, was less obvious. My initial impression was that a random Regrowth would not be particularly interesting to do twice, but I didn't take into account how good it was to cast another rebound card twice. The first time I returned a [Staggershock](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Staggershock) with a [Surreal Memoir](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Surreal+Memoir) was a revelation, and that turned me into a believer.

![](https://i.ormos.uk/24/7d/247da070bcbf94b979bcf44da1a54352a9f5102f520c18f8a5a76c7f77a5fdc2.jpg)  

Effects That are More Interesting With a Delay

One of the interesting things about *Time Spiral's* suspend mechanic is that both players get to see a little bit of what is coming, and play accordingly. Cards like [Greater Gargadon](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Greater+Gargadon) and [Curse of the Cabal](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Curse+of+the+Cabal) played in this space even more explicitly, as they even gave players things to do while they are suspended.

The first rebound card in this space that I interacted with was called Play Your Stuff. Can you guess which card it is now?

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Recurring+Insight)](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Recurring+Insight)

  

I don't know if *Rise of the Eldrazi* lead designer Brian Tinsman created Play Your Stuff, but I do know that he controlled what playtest names cards got in design, so the name is likely his. That tells us that he understood the effect that the card would have on the game. While it's in the exile zone, your opponent has a mission: get cards out of his hand. The mission aspect of Play Your Stuff was the best part of it in game, so we looked for other ways to achieve that. This exploration led us to two categories of spells. The first being cards that do different things depending on something that the opponent can influence, like [Recurring Insight](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Recurring+Insight) does. That led us to [Survival Cache](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Survival+Cache) and [Nomads' Assembly](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nomads%27+Assembly).

<table><tbody><tr><td><div><div><a href="https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Survival+Cache"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Survival+Cache"></a></div></div></td><td><div><div><a href="https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nomads%27+Assembly"><img alt="" src="https://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Nomads%27+Assembly"></a></div></div></td></tr></tbody></table>

The other thing we discovered is that while it isn't particularly fun to constantly have removal spells staring at you in the exile zone waiting to go off, it is interesting to have that experience every once in a while. This doesn't give you a mission in quite the same way that a [Recurring Insight](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Recurring+Insight) does, but it does change the way you play. [Staggershock](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Staggershock) and [Consuming Vapors](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Consuming+Vapors) let us hit this note a little bit without being overbearing.

![](https://i.ormos.uk/98/c4/98c4f84293f410beeaa3a06bb108d4419120ebdd4b3294d26d887b55d20dd4e2.jpg)  

Effects That Are Interesting as Both Instants and Sorceries

In my mind, easily the most successful of the rebound cards to come out of design is [Prey's Vengeance](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prey%27s+Vengeance), originally known as "Big Small Big". Other than in name, the card never changed from design to print. We loved it for several reasons. One is that [Giant Growth](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) is a fun card. We love instants that mess with combat. **Magic** can get a little dry if every combat step goes exactly as planned, and cards like [Giant Growth](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) are a big part of why some of them don't. On the other hand, there is also a simple joy in making a creature huge ahead of time and bashing with it, as is evidenced by the popularity of cards like Monstrous Growth. Making a creature big is compelling no matter when you're doing it, so [Prey's Vengeance](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prey%27s+Vengeance) is fun both when you use it the first time and when it comes back in your upkeep.

![](https://i.ormos.uk/67/c3/67c3349d94c1ae65f0ec0a8a407a013db05b37522b496736d54d151a7734cb33.jpg)  

There are, of course, plenty of instant speed combat tricks that work well with rebound, so we tried to choose a few that worked differently from each other. [Prey's Vengeance](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prey%27s+Vengeance) was so fun that we wanted to keep it, so we looked to other colors for different twists. [Emerge Unscathed](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Emerge+Unscathed) can be used as a combat trick, but just as often the first time around it saves a creature from a removal spell, then comes back to give a creature whatever protection it needs to get past enemy blockers. [Virulent Swipe](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Virulent+Swipe) is at its best when helping a creature take down something far bigger than itself then comes back again to help next turn. All of these play a little differently, so it's not easy to maneuver around all three of them at once.

![](https://i.ormos.uk/01/c4/01c42aabaeb51338e25478053a95b783f0fd9bdec489e4c31059094e46c9a293.jpg)  

But wait—there's more!

Everything Gains Rebound

Every time we do a mechanic, someone inevitably brings up the idea of making a card that says "All your applicable cards gain mechanic". When this happens, we have to decide whether this effect is cool or lame with that particular keyword. 

There are times, of course, when it's totally lame. We could have made a card in *Shards of Alara* that said "Creatures you control gain exalted." That would send a confusing deck building message: play tons of creatures in your deck, so you can attack with only one of them each turn. Generally speaking, keywords that push you toward building a linear deck don't lend themselves to this kind of card. If you were interested in all your cards having that kind of ability, you would probably have built your deck so that they already did, and in that case you wouldn't need a card to help you.

On the other hand, sometimes this strikes us as totally awesome. One example of this is [Maelstrom Nexus](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Maelstrom+Nexus). Although players can and have built decks around the cascade mechanic, such as [Hypergenesis](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hypergenesis) this past Extended season and [Swans of Bryn Argoll](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swans+of+Bryn+Argoll)-[Seismic Assault](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seismic+Assault) combo in last year's Standard, there is nothing intrinsic to the mechanic that makes doing so particularly advantageous. Far more decks play cascade cards like [Bloodbraid Elf](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bloodbraid+Elf) and [Bituminous Blast](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bituminous+Blast) with no particular self-interaction in mind. Rebound is more like cascade than exalted in this way, so the idea of all one's spells suddenly gaining rebound seemed cool rather than lame. Therefore, we made the card.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Cast+Through+Time)](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cast+Through+Time)

  

Before I sign off for this week, I'd like to congratulate [Lurebound Scarecrow](https://web.archive.org/web/20100528000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lurebound+Scarecrow) on nearly sneaking his way into this article. His rules text made a compelling case for inclusion, and I'm not sure I would have caught him if he hadn't been an entirely wrong card type.

![](https://i.ormos.uk/58/23/5823c1f9d283891b07339d6d5c80e65fcd1b56b9ee7bdbb3d684019c27e1be30.jpg)  

By the time you read this, I'll be in San Juan, Puerto Rico to attend our second Pro Tour of the year. The format this weekend will be *Zendikar* block constructed. As an academic exercise, I spent some time going over the **Magic Online***Zendikar* block tournament results and playing some block myself, and I came up with a block deck list I'm fairly confident in. Unfortunately, I can't play in the Pro Tour myself, so I'll never know how well I would have done. If you want to play against me this weekend, though, you can find me in the Champion Challenge area. I look forward to crushing people three at a time as I preview *Archenemy*, this summer's multiplayer **Magic** product, and the first paper **Magic** product for which I served as the lead developer!

Last Week's Poll

<table><tbody><tr><td colspan="3"><b> What do you think of Standard with <i>Rise of the Eldrazi</i>? </b></td></tr><tr><td>It's awesome!</td><td>1178</td><td>20.2%</td></tr><tr><td>It's good.</td><td>1949</td><td>33.4%</td></tr><tr><td>It's okay.</td><td>1315</td><td>22.6%</td></tr><tr><td>It's bad.</td><td>293</td><td>5.0%</td></tr><tr><td>It's terrible!</td><td>257</td><td>4.4%</td></tr><tr><td>I don't have an opinion.</td><td>838</td><td>14.4%</td></tr><tr><td><b>Total</b></td><td><b>5830</b></td><td><b>100.0%</b></td></tr></tbody></table>

  

This Week's Poll

<table><tbody><tr><td><div><b>Which of the four schemes from the <i>Archenemy</i> Rules Article is your favorite?</b>All In Good TimeMy Undead Horde AwakensWhich of You Burns BrightestMay Civilization Collapse</div></td></tr></tbody></table>