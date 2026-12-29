---
id: wn7a2msj
kind: article
lang: en
path: /en/articles/makingmagic/2015/04-06-bleeding-cool
title: Bleeding Cool
published: '2015-04-06'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    lang_detected: en
    capture_id: 212420
    url: https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    captured_at: '2024-05-18 03:16:55+00'
    rule: jsonld.headline
  published:
    page_key: magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    lang_detected: en
    capture_id: 212420
    url: https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    captured_at: '2024-05-18 03:16:55+00'
    rule: jsonld.date_published
  authors:
    page_key: magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    lang_detected: en
    capture_id: 212420
    url: https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    captured_at: '2024-05-18 03:16:55+00'
    rule: jsonld.author
  column:
    page_key: magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    lang_detected: en
    capture_id: 212420
    url: https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
    captured_at: '2024-05-18 03:16:55+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: wn7a2msj
  url: https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
  page_key: magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
  lang: en
  template: contentful
  captured_at: '2024-05-18 03:16:55+00'
  capture_id: 212420
  wayback_url: https://web.archive.org/web/20240518031655id_/https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
- document_id: wn7a2msj
  url: http://magic.wizards.com/en/articles/archive/making-magic/bleeding-cool-2015-04-06
  page_key: magic.wizards.com/en/articles/archive/making-magic/bleeding-cool-2015-04-06
  lang: en
  template: drupal
  captured_at: '2016-05-19 16:38:13+00'
  capture_id: 867607
  wayback_url: https://web.archive.org/web/20160519163813id_/http://magic.wizards.com/en/articles/archive/making-magic/bleeding-cool-2015-04-06
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: wn7a2msj
  capture_id: 212420
  url: https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
  wayback_url: https://web.archive.org/web/20240518031655id_/https://magic.wizards.com/en/news/making-magic/bleeding-cool-2015-04-06
  captured_at: '2024-05-18 03:16:55+00'
  template: contentful
  sha256: 98822109bd26551a220ce2d517883c4f949316265d42fce157914d82fcc9f370
render_recovery:
- code: unsupported_link
  element: a
  target: mailto:making.magic@hotmail.com
  reason: The archived link opens an email client. The preview kept its text.
  labels:
  - email
  occurrences: 1
---
Welcome to Dragon Week! This week we're going to be talking about [the most popular creature type](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&subtype=+%5B%22Dragon%22%5D) in *Magic* and the focus of *Dragons of Tarkir*. As I've already talked about Dragons last time we had a Dragon theme week ([way back in 2003](/en/articles/makingmagic/2003/04-28-dragon-racing)), I thought this time I'd go in a slightly different direction and talk about a common topic that the Dragons of *Dragons of Tarkir* (and *Fate Reforged*) have brought up.

The topic is color-pie bleeding. The foundation of *Magic* is the color pie, which defines not only the philosophy of each color but also the mechanical representation. From time to time, we stretch what we mechanically (and also creatively) allow in each color. For example, Dragons are red's iconic creature. Why then are we allowing Dragons that don't have red in them? When we did an Angel set in *Avacyn Restored*, all of the Angels were a least partially white. Also, green is not supposed to have big fliers yet there are Dragons in mono-green in the last two sets. What's going on?

Today's article is going to examine why we bleed the color pie and how exactly we do it. It turns out there are right and wrong ways to do it, so today's article will walk us through all the rationale behind why and how we do it.

![](https://i.ormos.uk/0e/51/0e51c5223bd393bd3b92c715ca4307c2dd7505a3c92f31f760f2086b6ab153de.jpg)

[](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Foe-Razer+Regent)Foe-Razer Regent | Art by [Lucas Graciano](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5B%22Lucas+Graciano%22%5D)

# "Do I Not Bleed?"

Let's start with the major question. If the color pie is so important (and it is—you can [read this if you want me talking more at length about why](/en/articles/makingmagic/2003/08-18-the-value-of-pie)), why then do we ever bleed it? Why do we allow colors to do something that they normally don't do?

> **Upsides to Bleeding**
> 
> **#1: It Allows Us to Differentiate Between Worlds**
> 
> I talk all the time about how *Magic* is a pendulum (think of a piece of pointed metal swinging over a pit of sand) that R&D keeps pushing in different directions. We keep the game fresh by constantly moving the game to new places. I use the pendulum metaphor because there is a center to the game and we want to make sure the game doesn't drift, long term, and keeps coming back to the center. The default color pie is that center. But as you move away from it and try to create new unique worlds, each with its own take on the color pie, it's important that we have the ability to change things. If World A and World B had all the cards doing 100% the same things, the two wouldn't feel very different.
> 
> The nature of our system is that we are constantly trying to find new ways to tweak what we do. Bleeding is an important part of this. Part of what makes a new world exciting is that it dips its toe in places that *Magic* doesn't normally dip (or hasn't dipped in a long time). Now, as you'll see today, the majority of each set stays in familiar territory, but it is the outliers that tend to grab attention and make it feel different.
> 
> **#2: It Opens Up Design Space**
> 
> You don't have to change much to change everything. One of the challenges of designing *Magic* sets is we have to keep the gameplay fresh. There's a lot of repetition in design, but it's crucial that each set explores some new design space. The stuff we do every time is somewhat tapped out after 22 years, so it's the unexplored areas that have the greatest opportunity to find new things. Now, I should stress that unexplored territory involves much more than bleeding, but bleeding is an area that will give us access to new things to do.
> 
> **#3: It Helps Us to Capture New Flavor**
> 
> The color pie is flexible and allows a significant amount of variance, but bleeding things allows us to find creative areas that we couldn't explore before. For example, Vampires, by default, are black. Over the years, we've made numerous black Vampires and we've managed to portray them in various ways, but when *Innistrad* pushed them into red, all of a sudden we had access to Vampires with [a very different feel](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&format=%5b%22Innistrad+Block%22%5d&subtype=+%5b%22Vampire%22%5d&color=+%5bR%5d) than we'd ever had before.
> 
> **#4: It's Exciting**
> 
> Players (or, one could argue, humans) are drawn to novelty. Seeing something you've never seen before is exciting. Color bleed makes for good previews because it causes a lot of stir and gets players talking. They stand out as cards because they are often unlike anything the players have ever seen.

So it sounds like bleeding is great. Why aren't we doing it constantly? Well, because there are some pretty big downsides.

> **Downsides to Bleeding**
> 
> **#1: It Has the Potential to Kill the Game**
> 
> Let's start with the biggest reason—it's dangerous. The color pie exists in the first place because it is crucial in making *Magic* work. The mana system pushes players to play fewer colors while the color pie pushes them to play more. This delicate balance is important. It allows us to make lots of different cards that can all be relevant in different ways. It ensures a rock/paper/scissors metagame by making sure that all decks have weaknesses that can be exploited if that archetype gets too powerful. It helps make the decks more focused thematically, which in turn enhances flavor.
> 
> In short, the color pie does a lot of very important work and bleeding it is playing with fire. Now, as you will see, not all bleeding is the same, but nonetheless you are messing with forces that have the potential to harm the game in a very substantial way. (If you want to read more about how the color pie is an integral part of *Magic*, you can [read this article](/en/articles/makingmagic/2009/03-02-magic-design-seminar-looking-within).)
> 
> **#2: It Confuses Player's Understanding of the Color Pie**
> 
> Every time we print a card that does something the color isn't supposed to do, we are teaching everyone that yes, the color does do this. See, the card's right here. *Planar Chaos*, the set where we messed with the color pie as the theme of the set, has caused me no end of headaches. Players are constantly quoting *Planar Chaos* cards as proof that a color can do something and I then have to explain why it doesn't. On [my blog](http://markrosewater.tumblr.com/) it's even a rule that you can't quote *Planar Chaos* when arguing color pie.
> 
> **#3: It Messes with the Balance Between the Colors**
> 
> The colors' strengths and weaknesses are carefully crafted to make sure there is a balance. When colors start doing things they normally cannot, this can offset this balance and create problems.
> 
> **#4: It Can Lessen Excitement on Other Cards**
> 
> Stealing focus is only good if that is the result you want. Bleeds can sometimes draw attention to themselves and away from other facets we want players to focus on.

So in the end, bleeding can do good and it can do bad. The potential for bad, though, is a much bigger risk than the potential for good, so it's something we have to do very carefully. Next, I am going to talk about the spectrum of bleeding and explain why and how we use each segment along the spectrum.

# Segment #0: The "Every Set" Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Stubborn+Denial)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stubborn+Denial)

I've numbered this 0 because this segment is where there is no bleeding. These are the basic effects of the colors that we do every single set. Sometimes these will be reprints and sometimes these will be tweaks, often involving one or more of the new mechanics. This is design's bread and butter. These, for example, are the kinds of effects you put into your design skeleton ([described here](/en/articles/makingmagic/2012/03-01-nuts-bolts-design-skeleton) if you don't know what that is) because you know your set is going to have them. The majority of your cards are going to fall into this category.

# Segment #1: The "Every Block" Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=End+Hostilities)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=End+Hostilities)

This next segment is for effects you do but with less regularity. Rather than do this effect every set, you do it, on average, about once a block. This can be for several reasons. Perhaps it's the type of effect that we don't want too many duplicates of in Standard. Perhaps it's something splashy that we want to keep cool and not overexpose. Perhaps it's something narrow that there's never much need for beyond a single card. This segment is not as core to the color pie as Segment #0 but it's not yet what I would call a true bleed. Colors do get to do these effects, just not as often as the staple ones.

# Segment #2: The "When Needed" Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Past+in+Flames)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Past+in+Flames)

This segment is the cards that do effects we do occasionally but not every block. These effects are usually a little narrower and are only something we use when we need them. The most common use for these mechanics is when a set has a theme that we want to run through all the colors. As an example, normally white, black, and green are the colors with cards that interact with the graveyard, but when we do a block with a graveyard theme or subtheme, such as *Innistrad*, we need to have things that blue or red do. As this theme is something we hit upon on a regular basis, we've carved out small mechanical areas for blue and red. I like to think of these as supplemental mechanics that we break out when we need them. You can think of these as subtle bleeds that we've created for a long-term use.

# Segment #3: The "Plays Up Block Theme" Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Chained+to+the+Rocks)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chained+to+the+Rocks)

This segment is cards that do something the color normally does but then connects it to something more unorthodox. A good example of this would be [Chained to the Rocks](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chained+to+the+Rocks) from *Theros*. The main ability of the card makes use of [Oblivion Ring](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Oblivion+Ring) technology (exiling the chosen target while the permanent stays on the battlefield) but it has a quirky quality of requiring the enchanting of a Mountain. The first part is very white and shows up in most sets. The second part is unique to this card. The reason the card saw print was that the total package makes a very flavorful card that makes sense specifically in a Greek-mythology-inspired set. In other words, it made a card that works only in the block in which it was printed.

# Segment #4: The "2+2 Doesn't Equal 4" Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Rescue+from+the+Underworld)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rescue+from+the+Underworld)

This segment of cards takes two in-flavor abilities and then combines them to do something that is out of flavor for the color. The example I'll use here is the card [Rescue from the Underworld](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rescue+from+the+Underworld) in *Theros*. Sacrificing a creature is very black. Reanimating a creature (or in this case two) is also very black. The combined effect, though, is that the card essentially flickers the creature, which is an ability found in white and blue but not black. Much like [Chained to the Rocks](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chained+to+the+Rocks) above, [Rescue from the Underworld](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rescue+from+the+Underworld) saw print because the total package of the card flavorfully fit the feel of the block.

# Segment #5: The "On Rare Occasion" Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Herdchaser+Dragon)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Herdchaser+Dragon)

This next segment is effects that are normally out of color pie but that we allow to exist very occasionally—usually on special cards. Dragons existing outside of red fall into this category, as does big green fliers. Because these effects are so rarely used we try to be careful and save them for where they will matter most. It's why, for example, I was upset with [Hornet Queen](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Queen) in *Magic 2015* but supportive of the mono-green Dragons in *Fate Reforged* and *Dragons of Tarkir*. [](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Queen)Hornet Queen, while flavorful in a vacuum, does very little to play into the overall themes of *Magic 2015*. In contrast, the Tarkir block is defined by the existence of the Dragons. If big green fliers is something we only get to use every five years or so, Tarkir block clearly was the proper choice.

# Segment #6: The Bending Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=43566)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=43566)

This next segment is what I refer to as color-bending cards. These are cards doing things clearly out of color pie, but not things that undermine the weakness of the color. Note that these cards shouldn't be bending the color pie for no reason, but rather to serve a larger cause. A good example from this segment would be [Form of the Dragon](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=43566) from *Scourge*. The flavor of the card is that it turns you, the caster, into a Dragon. To capture the sense that you are flying, the card prevents creatures without flying from attacking you. This [](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Moat)Moat-like effect is not a red ability, but all the pieces together felt so red that we allowed the card the bleed. Note that red has a lot of abilities to both destroy and block nonflying creatures such that the bleed, while out of color, was not fundamentally allowing red to do something it's supposed to be have trouble with.

# Segment #7: The Breaking Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Hornet+Sting)](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Sting)

This last segment is my personal bane. These are the cards that do what I call break the color pie. They do effects outside the color that actively help the color overcome some weakness that's been built into it. The classic example of this segment is [](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Sting)Hornet Sting. One of green's weaknesses is supposed to be that it needs its creatures to deal with other creatures. It has things like fight and [Lure](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lure) effects, as well as just having slightly larger creatures, as a means of its creature control. It is not supposed to be able to use its spells to directly kill creatures. [Hornet Sting](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Sting) violates this rule. As a result, this card, which feels very weak on its surface, was sideboarded in Constructed play because green so badly needed the effect that it was willing to overpay for it. When I talk about cards endangering the game, these cards are the ones I'm talking about because they start breaking down the barriers between the colors.

# "It's a Bleeder!"

To make matters more complicated, the players have some very strong feelings on this topic. The two most vocal groups are what I'll dub the Agents of Chaos and the Agents of Order.

**Agents of Chaos**

This group sees the color pie as an unneeded and unwanted set of rules. These players bristle every time you explain why some card cannot be made, especially if there is a flavorful way to justify it. To them, *Magic* is a sandbox and they want every toy available to play with. This group is constantly pressuring us to make cards doing things that have not been done. Having specific weaknesses for colors seems stupid to them and they are always on the lookout for cards that let a specific color deal with a problem it has always had. Their response to the cycles of Dragons in *Fate Reforged* and *Dragons of Tarkir*: "Excellent. Now when can we expect cycles of Angels, Sphinxes, Demons, and Hydras?"

**Agents of Order**

This group sees the color pie as a sacred thing. As far as these players are concerned, no color bleeding should occur. Every time a color bleed card is printed it is documented and then commented upon. These players constantly pressure us to never color bleed again. Their response to the cycles of Dragons in *Fate Reforged* and *Dragons of Tarkir*: "No, no, no, no. What's next? Black creatures that must attack and red creatures that cannot block?"

![](https://i.ormos.uk/48/8c/488cb728d20e11b2c99351882e9e113368f39a72d271dbd2a8c61bbed4f50a70.jpg)

[](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gleam+of+Authority)Gleam of Authority | Art by [Jakub Kasper](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5B%22Jakub%20Kasper%22%5D)

The correct answer is that we need a balance. Too much bleeding, especially the wrong kind, and we truly endanger the game. Not enough, and every set starts feeling too similar and the game stops losing a lot of its charm. As I explained today, I think the key to proper bleeding is understanding the following:

**• Is This Bending or Breaking the Color Pie?**

This distinction is very important. Does the existence of the bleed undercut the separations between the colors? Is this card more likely to allow decks to stay monocolor and not have to branch out? Is this card lessening a weakness endemic to a color? In short, is the bleed doing something that will make the colors less distinct long term? If the answer to any of these questions is *yes*, the card should not be made.

**• Does the Card as a Whole Feel on Color?**

Even when bleeding, the goal is to keep cards in flavor. Elements can bleed but the overall effect of the card should match the color it's on. [Form of the Dragon](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=43566) is a great example of this lesson in practice. [Moat](https://web.archive.org/web/20150406000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=43566) is not red but turning someone into a Dragon is.

**• Are You Doing This Bleed to Help the Set or Make a Cool Card in a Vacuum?**

Color bleeding—like anything else in design—is a resource, and one that has to be used sparingly. As such, it is best used when it is advancing the set as a whole rather than just itself. If it makes an individual card sing, keep it until you have a set where that individual card can be part of the larger theme.

**• Is the Bleed Filling a Need in the Set or Is the Set a Means to Justify the Bleed?**

You should bleed because you need to not because you want to. Doing something you've never done before for the sake of having done it is bad design. Every tool, especially bleeding, should be used because it advances the design as a whole.

The big takeaway here is that color bleeding has a place in *Magic* design but it something that should be used very carefully and deliberately.

As always, I'm interested in hearing your feedback on this topic. You can write to me through my email or any of my social media ([Twitter](https://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), [Google+](https://plus.google.com/107824009487778543249/posts), and [Instagram](http://instagram.com/mtgmaro)).

Join me next week when I'll double down.

Until then, may you bleed carefully.

# "Drive to Work #214—2008"

This podcast is another in my "20 Years in 20 Podcasts" series.

# "Drive to Work #215—Traveling"

Matt Cavotta joins me on this episode as he and I talk all about traveling around the world for *Magic*.

*   **[Episode 215](https://media.ormos.uk/0d/6c/0d6c51378c924914e99d89a1986e6f297b7441c57f79cfbb9f0efe9c85f24987.mp3)** Traveling  (14.3 MB)
*   **[Episode 214](https://media.ormos.uk/0b/84/0b8452b4cc8b7a801144c218994d70a238b658092f51ca063f52340b2424b4ec.mp3)** 2008 (14.1 MB)
*   [**Episode 213** ](https://media.ormos.uk/3d/92/3d929978e04305a257102d0d7316ec45a3e15df5e13bd9d867fd15ea10049845.mp3)10 Things Every Game Needs (14.0 MB)
*   [**Episode 212** ](https://media.ormos.uk/40/7c/407c50029f1f8bc31e11ebb70a6a6f423a6d125a60174c7f9cb0a2e7b42fdb7e.mp3)Technology (15.1 MB)
*   ****[Episode 211](https://media.ormos.uk/fc/ae/fcae89522e49ee732871e89c5fa25a2aa29f9a90252f5163a4b336f31a2f3938.mp3)**** Mistakes (16.8 MB)  

*   [**Complete Drive To Work Podcast Archive**](/en/articles/media/undated/podcasts-media-articles)