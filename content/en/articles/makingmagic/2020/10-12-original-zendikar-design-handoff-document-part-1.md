---
id: h6sf14y9
kind: article
lang: en
path: /en/articles/makingmagic/2020/10-12-original-zendikar-design-handoff-document-part-1
title: Original Zendikar Design Handoff Document, Part 1
published: '2020-10-12'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    lang_detected: en
    capture_id: 225276
    url: https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    captured_at: '2024-05-24 16:40:01+00'
    rule: jsonld.headline
  published:
    page_key: magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    lang_detected: en
    capture_id: 225276
    url: https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    captured_at: '2024-05-24 16:40:01+00'
    rule: jsonld.date_published
  authors:
    page_key: magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    lang_detected: en
    capture_id: 225276
    url: https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    captured_at: '2024-05-24 16:40:01+00'
    rule: jsonld.author
  column:
    page_key: magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    lang_detected: en
    capture_id: 225276
    url: https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
    captured_at: '2024-05-24 16:40:01+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - r97cy47x
sources:
- document_id: h6sf14y9
  url: https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
  page_key: magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
  lang: en
  template: contentful
  captured_at: '2024-05-24 16:40:01+00'
  capture_id: 225276
  wayback_url: https://web.archive.org/web/20240524164001id_/https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
- document_id: r97cy47x
  url: https://magic.wizards.com/en/articles/archive/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
  page_key: magic.wizards.com/en/articles/archive/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
  lang: en
  template: drupal
  captured_at: '2022-05-20 11:07:06+00'
  capture_id: 901690
  wayback_url: https://web.archive.org/web/20220520110706id_/https://magic.wizards.com/en/articles/archive/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: h6sf14y9
  capture_id: 225276
  url: https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
  wayback_url: https://web.archive.org/web/20240524164001id_/https://magic.wizards.com/en/news/making-magic/original-zendikar-design-handoff-document-part-1-2020-10-12
  captured_at: '2024-05-24 16:40:01+00'
  template: contentful
  sha256: e5c2de6a00ea81b12245a42ea057f17f6e7a4fde7db926edd6f01287a5b067ae
render_recovery:
- code: unsupported_link
  element: a
  target: mailto:making.magic@hotmail.com
  reason: The archived link opens an email client. The preview kept its text.
  labels:
  - email
  occurrences: 1
- code: unsupported_embedded_media
  element: iframe
  target: https://share.transistor.fm/e/magic-the-gathering-drive-to-work-podcast/playlist/dark
  reason: The preview omitted the iframe that loads this separate page.
  occurrences: 1
---
Starting last year, I began posting the documents that I hand off at the end of vision design to let the Set Design team know the vision for the set (*Throne of Eldraine*, [Part 1](https://web.archive.org/web/20210501065419/https://magic.wizards.com/en/articles/archive/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-1) and [Part 2](/en/articles/makingmagic/2019/11-18-throne-of-eldraine-vision-design-handoff-part-2), [*Ikoria: Lair of Behemoths*](/en/articles/makingmagic/2020/05-04-ikoria-vision-design-handoff), and [*Zendikar Rising*](/en/articles/makingmagic/2020/09-28-zendikar-rising-vision-design-handoff-document)), and they've proven very popular. It dawned on me that I have a lot of these documents sitting on my computer and that it might be fun to look at some from the past. As we're in the middle of a return to Zendikar, I thought it might be fun to go to the original *Zendikar* and see what that document looked like.

A few caveats before we begin:

1.  How these documents are put together has changed a bunch over time, so this one is a little different than the recent ones I've posted. (For example, no sample cards.) I believe this document was handed over in early 2008.
2.  This was back when R&D had the design/development model, so I'd spent more time on the set than I do on vision design (closer to a year in contrast to the four months I get now), which means the set was much further along.
3.  Most of the text below is the actual document as it was turned in. The boxed text is my notes, which explain things to help you get some larger context.

# "Live" Design Document

Original *Zendikar* block was codenamed "Live," "Long," and "Prosper." It was a set of codenames suggested by the public. This document came before we started calling them handoff documents.

"Live" design can essentially be broken down into three parts: a land component, a mana component, and a flavor component. I will explain what I mean by each part.

By the time, we started making the public-facing message, the "land component" and "mana component" themes just got concentrated down to "land component" with the idea that mana is part of land's identity.

**Land component** – The set started its design by tapping into what we felt was one the most open veins of design—land mechanics. The team spent a great deal of time examining different mechanics and ended up with what we thought was the cream of the crop.

Because Bill Rose, the vice president of R&D then and now, was a bit skeptical of my idea for a land-focused world, I was given three months to create a proof of concept. The design team (me, Doug Beyer, Graeme Hopkins, Ken Nagle, and Matt Place) spent the vast majority of that time working on land mechanics. We created over 40 different mechanics and ended up with landfall. Obviously, Bill liked what we had done enough to let us finish making it.

**Mana component** – One of the side effects of making players care about land is that you start to encourage them to play with more land. To take advantage of that and to help make sure that playing lots of land was good for the environment, we decided to add a mix of cards that let you spend all the extra mana you have available.

I think I pulled out "mana component" as a separate category at a time to better explain why kicker was in the set, but no one seemed to bristle at kicker just being good in a "land set."

**Flavor component** – Once we had defined the land as the mechanical heart of the block, we went to the Creative team to explain what kind of world would beget such a thing. Creative liked the idea of a world where the land has extra qualities that made it more powerful and different than other lands. As such, it would attract Planeswalkers and others who sought the special mana. This led to a world that starts defending itself (maybe naturally, possibly through an outside force). This led to the idea we've called High Adventure World, filled with big prizes, grand adventurers, and great dangers. Numerous mechanics were created to flesh out the High Adventure World feel.

We later shortened "High Adventure World" to just "Adventure World." You'll note that I like to break down sets in component pieces to help people visualize what role each part plays. I also want to point out the Eldrazi didn't exist yet as a concept on the world. That would come about as the Creative team tried to solve what the third set in the block was going to be about.

I am going to walk through each section in order, explaining what is in the set and why we've included it. In addition, I'll add any lessons we've learned along the way. Finally, "Live" is the first set to fully incorporate New World Order into the design. This had a huge influence, so I'm going to point out the impact whenever I can. I will be abbreviating New World Order as NWO.

For those unaware of R&D history, Matt Place and I came up with the idea of New World Order (check out [this article](/en/articles/makingmagic/2011/12-01-new-world-order) if you have no idea what I'm talking about) after watching employees struggle at the *Morningtide* employee Prerelease. Some of the ideas got added retroactively to *Shards of Alara* block, but *Zendikar* was the first set to be built from the ground up incorporating New World Order.

# Land Component

The land component breaks into several parts:

## Landfall

Yes, "landfall" was what we called the mechanic in design.

All our playtesting showed that two land mechanics stood heads above the rest. The first was what we refer to as landfall. Landfall is an unnamed trigger mechanic. It is "whenever a land comes into play under your control." We tried keywording it, but it seemed unnecessary and made the cards more confusing rather than less, so we took off the keyword.

At that point, we didn't use the word on the cards. Obviously, that decision got overridden in development.

The reason landfall has worked so well is that it makes lands a resource, but in a way that encourages players to do something they are already doing. We messed around with mechanics that rewarded you for not playing a land (called landshort), and it resulted in players often having to do things they would normally prefer not to do. Landfall also had the huge advantage that a single card worked fine with it in any deck, as all decks play land.

Landshort rewarded you for not playing lands as a resource, and it was not fun. Playtesters kept mana screwing themselves. Landshort came first, then we came up with landfall by making negative landshort.

The reason the mechanic is so weighted toward common is that it is the thing that most defines the feel of the environment and is the one new thing we chose under New World Order to put into common. (One of the ways to maintain NWO is to have less new things to track at common; the current philosophy is to have less things but to make use of them more. Landfall is the only "new" triggered thing—aka something you have to keep track of happening—at common.)

New World Order was still a pretty new thing, so I was using this document to remind the developers of how the design was making use of it.

Here's what exists in the set:

**Common (10)**

**Creatures with landfall that enhance others in their cycle** – These cards are designed such that the thing you gain makes sense when lands can be played. Green is the only color to have an ability that can be reactive, it was allowed this because green is the color that can easiest get lands into play at other times. Note that part of meeting NWO is that these cards only affect themselves and thus create much less board complication.

Development ended up removing the white and red cards from this cycle. Green's ability is the only one that doesn't enhance itself, but we felt life gain was NWO compliant. This isn't the ability I'm referencing above. I don't remember what it was.

**Cycle of "battlewand" creatures that get +1/+1 until end of turn with landfall** – We chose to make one cycle with the exact same effect to help simplify landfall at common. Also, these cards play nicely together and give low-level players an easy deck to build.

This cycle got turned from +1/+1 to +2/+2. I remember when Henry Stern, the initial lead developer for the set, made the change, my response was, "Really?! Okay, if you think it's not going to cause any problems." I have no idea why we called them "battlewand."

**Uncommon (11)**

**Cycle of visionary creatures (currently all 2/2 for 2C) using landfall to produce an effect** – These cards were originally common but moved to uncommon, both because they break NWO protocol and common is not supposed to be careful about both repeatable effects and cards that affect other permanents. The cycle is currently very tight—2/2 for 2C—but this part is not crucial to their design.

This whole cycle went away. I believe development felt that we had more landfall cards than we needed.

**Three "coffee card" enchantments** – At landfall, these cards can add a counter and then can choose whether to sacrifice to get an effect based on the number of counters. This used to be a full cycle, but we didn't like the white and black ones, so we just dropped it down to three. It could easily be turned into a cycle again if the development team wanted it to. Note that the cards can only be sacrificed at landfall. There is no cost to sac the cards, but there could be (although no cost is much cleaner).

This cycle (the Expeditions) was put back to a full cycle and then moved to common in development. The reason we nicknamed them "coffee cards" was because every landfall got you a "punch" on your card that you could turn in for something.

**Three other random landfall effects** – We decided to fill out uncommon so that every color had at least two uncommon landfall cards. Green ended up getting three, which we felt was okay because green seemed the most attuned to land. These cards have landfall with bigger effects that we thought were exciting but that we didn't want at common.

These were the ones that stayed at uncommon. Green ended up getting only two uncommons, and blue and red each got one.

**Rare/Mythic Rare (3)**

**Few miscellaneous landfall cards** – These cards have no connection other than having landfall.

The printed set ended up having three landfall rares, but I highly doubt it was the exact three we handed over.

## Spell Lands

The other big land innovation is lands that come with spells attached. We are saving lands that double as permanents for "Long" so there are no lands that turn into creatures or have activations that feel like spells that are repeatable turn after turn. (The rare mega-lands grant comes-into-play effects on other cards, so we felt they were more like spells.) Also note that we decided to link up the land negatives such that all the lands come into play tapped (yes, exceptions do exist at rare) and all the cycles below have basic land types. While this might need to be changed for power reasons (especially on the rare cycle), we do feel that the basic land-ness on the nonbasic lands is one of the signatures of the set.

The basic land thing didn't stick as it made the lands a little too good (it let you basically fetch spells with basic land fetching).

Playtesting showed that the "comes into play" lands wanted to have low costs to use for two reasons. One, it increased your ability to play the effect. We liked this because not getting your effect the majority of the time felt bad. Second, small costs meant small effects, and the cards played better with small effects.

This theme ended up getting dialed back a bit in development.

Here's what the set has:

**Common (10)**

**"Comes into play" lands** – these are lands that have a comes-into-play effect. Some of them require an optional mana payment to get that effect. These lands all come into play tapped, have a basic land type, and tap for the appropriate color. At common there are two cycles:

*   Zero-cost effects (common) – These lands cost nothing to get the effect. The effect is still optional and is on-color for the basic land type.

This is the only common land cycle to stay.

*   One-cost effects (common) – These lands have a small effect costing C.

The development team thought we had too many spell lands and liked the free ones better, so this cycle was pulled.

**Uncommon (10)**

**Bigger "comes into play" lands** – There is another cycle at uncommon:

This cycle of spell lands was also pulled in development.

*   Two-cost (uncommon) – These lands have a slightly larger effect costing 1C.

**Dual lands** – This is a cycle of five lands. Each comes into play tapped and gains you 1 life. Each land has two allied basic land types and thus taps for two different colors of mana. I've included this cycle here because the life gain acts as a small spell effect. This dual land cycle was designed specifically for this set and fits very well in multiple ways ("comes into play" effect, basic land types, comes into play tapped, etc.)

This cycle, the Refuges, stayed in the set, but lost their basic land types.

**Rare (5)**

**Mega-lands** – This is a cycle of lands that come into play tapped, have a basic land type, and tap for the appropriate color. In addition, each land creates an effect when they or any other basic land of their kind comes into play if there are seven other lands in play. (The current cards need some templating help by the way.) These effects are rather big and splashy but are unable to go off until late game. I am not sure whether they want the basic land types or need to be legendary. As both are development power concerns, I left the cards in their most open (and probably most powerful) version.

This cycle changed a lot in development. Only [Valakut, the Molten Pinnacle](https://web.archive.org/web/20201012000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Valakut%2C+the+Molten+Pinnacle) really comes close to hitting what this original cycle did.

These land spells are to me very much the heart of the design. These exist in the number that they do (ten at common, ten at uncommon, and five at rare) because their volume very much shapes the environment. Part of the dynamic of the block is to get players to reevaluate how they use their lands and how they think about lands in general. A big part of that (in "Live") is that the lands take up some of the role that spells normally do. Among other things, this allows smaller spells that normally don't see play into decks and the restriction of when you can play lands means that you have to reevaluate when you do things. (As an example, you often want to play the landfall card before you play your land for the turn.)

I feel the combination of landfall and the spell lands are the foundation of the "new feel" of the set. Without existing in substantial volume, they cannot create enough volume to shift the block's feel. That is why there are ten landfall cards and ten spell lands at common, and eleven landfall cards and ten spell lands at uncommon. I believe strongly that their volume is an important part of this block's feel.

Development did not agree with me on the volume issue. Landfall was lowered some, especially at uncommon, and the spell lands were pulled way back.

## Interacts with Land

In addition to landfall and spell lands, there are a few other elements of the set that interact with lands.

**Count basics** – There is a cycle of cards spread between common and uncommon that count basic land types. (Red for some reason ended up with two, but it only needs one.) These exist partly because we wanted monocolor builds to be possible, following on the heels of *Shards of Alara*'s three-color block and partly because we wanted more spells that feel like they care about land.

This ended up not being a cycle, but four cards spread across common and uncommon (a common green card and uncommon white, black, and green cards).

**Explorers** – This is a creature cycle at uncommon. When the creatures are put into the graveyard from play, they allow you to get a basic land of the appropriate type (and thus interact with all the basic land types on nonbasic lands) and put it either into play tapped or into your hand. The choice started as a tool to figure out which way we wanted the mechanic to go, but playing with it made us decide to keep it as is. The reason was that it was intriguing how the decision went both ways and often made for a cool decision as to what to get. It also gives the cycle a very unique feel that the design team really liked.

This cycle didn't make it, partly because we didn't end up using the basic land types on the nonbasic lands. I did like the choice between the hand and the battlefield tapped. I'm a bit sad that never got used.

**Interact with land themes** – Because the colors all share the same tools (often we will color separate mechanics, but this set's mechanics didn't lend themselves to it), the design team wanted to add some themes to each color that would allow them to interact with land differently. To help hide this (and take the word "land" off some cards) a lot of the themes were broadened to allow them to do their thing to cards other than just lands. Also note that we worked hard to find cards that would have this function yet feel very natural in any set.

Here are the color themes. Each card has two commons and one uncommon in theme:

Some of these themes made it into the set, but not as structured as this spells it out, and not in these numbers.

**White** = Bounce lands – Deployed Soldier, Saving Throw, and Veteran Hang Glider  
 **Blue** = Discard lands – Human Looter, Study, and Sneaky Swimmer  
 **Black** = Use or return lands from graveyard – Dig Up, Zombie Horde, and Graveplot Horror  
 **Red** = Turn lands into things – Rock Eating Orc, Rocky Time, and Magma Infusion  
 **Green** = Sacrifice lands – Harrow, Feral Chicken, and Earth Monster

White had two cards that bounced your own permanents. Blue had two cards that filtered cards allowing you to discard lands. Black had one card that returned lands from the graveyard. Red had no land-transformation spells. Green had two cards that sacrificed lands.

These cards were also designed to create fun interactions. ("I block with this enchanted land so that I can get it into the graveyard to allow my other creature to live for another turn.") Note that there are a few cards that subtly do things above in colors other than what is listed (blue has a bounce spell, or black can cause itself to discard.)

These cards are important because they both create identity for the colors, allowing decks to be built around them, and they allow exciting moments of discovery where players get to feel good about themselves for finding the interactions.

# Until Next Time

That's all the time I have for today. Next week, I'll get into the mana and flavor component parts of the document. As always, I'm eager to hear your feedback through email, or you can contact me through any of my social media accounts ([Twitter](https://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), [Instagram](http://instagram.com/mtgmaro), and [TikTok](https://www.tiktok.com/@markrosewater)).

Join me next week for Part 2.

Until then, may your ideas spur whole new (metaphorical) worlds.

### Drive to Work

*   [**Episode 781**](/podcasts/a89501c0b9c9e0d46558b54080ed1a281bc7dbb73e6360291af12bd556b10efe) Ken Nagle · [MP3](https://media.ormos.uk/a8/95/a89501c0b9c9e0d46558b54080ed1a281bc7dbb73e6360291af12bd556b10efe.mp3?download=1)
*   [**Episode 780**](/podcasts/9d7613ec1572dba92e480e13a539906f665f61f3967fbf2d36b9d3dd882119de) Four-Color Factions · [MP3](https://media.ormos.uk/9d/76/9d7613ec1572dba92e480e13a539906f665f61f3967fbf2d36b9d3dd882119de.mp3?download=1)
*   [**Episode 779**](/podcasts/f29e1b7308b442703d23e8417a3c1ce139d4147c0ea480e6333ac23605120ba3) Worth Wollpert · [MP3](https://media.ormos.uk/f2/9e/f29e1b7308b442703d23e8417a3c1ce139d4147c0ea480e6333ac23605120ba3.mp3?download=1)
*   [**Episode 778**](/podcasts/3e3691775300b7367d5bd7ce3d7b565bde4a7fc49348df365f44e8ffc28a63e7) Evergreen Origins · [MP3](https://media.ormos.uk/3e/36/3e3691775300b7367d5bd7ce3d7b565bde4a7fc49348df365f44e8ffc28a63e7.mp3?download=1)