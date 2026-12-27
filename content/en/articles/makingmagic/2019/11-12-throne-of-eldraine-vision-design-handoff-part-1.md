---
id: 2w2pd5nh
kind: article
lang: en
path: /en/articles/makingmagic/2019/11-12-throne-of-eldraine-vision-design-handoff-part-1
title: Throne of Eldraine Vision Design Handoff, Part 1
published: '2019-11-12'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    lang_detected: en
    capture_id: 231018
    url: https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    captured_at: '2024-05-24 16:39:57+00'
    rule: jsonld.headline
  published:
    page_key: magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    lang_detected: en
    capture_id: 231018
    url: https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    captured_at: '2024-05-24 16:39:57+00'
    rule: jsonld.date_published
  authors:
    page_key: magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    lang_detected: en
    capture_id: 231018
    url: https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    captured_at: '2024-05-24 16:39:57+00'
    rule: jsonld.author
  column:
    page_key: magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    lang_detected: en
    capture_id: 231018
    url: https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
    captured_at: '2024-05-24 16:39:57+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: 2w2pd5nh
  url: https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
  page_key: magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
  lang: en
  template: contentful
  captured_at: '2024-05-24 16:39:57+00'
  capture_id: 231018
  wayback_url: https://web.archive.org/web/20240524163957id_/https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
- document_id: 2w2pd5nh
  url: https://magic.wizards.com/en/articles/archive/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
  page_key: magic.wizards.com/en/articles/archive/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
  lang: en
  template: drupal
  captured_at: '2021-09-28 16:01:47+00'
  capture_id: 928124
  wayback_url: https://web.archive.org/web/20210928160147id_/https://magic.wizards.com/en/articles/archive/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 2w2pd5nh
  capture_id: 231018
  url: https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
  wayback_url: https://web.archive.org/web/20240524163957id_/https://magic.wizards.com/en/news/making-magic/throne-eldraine-vision-design-handoff-part-1-2019-11-11
  captured_at: '2024-05-24 16:39:57+00'
  template: contentful
  sha256: 1cbc77cd42e0e4e651148b59e5663dbbe279680b868286bbc117180597f013a8
render_recovery:
- code: unsupported_link
  element: a
  target: mailto:making.magic@hotmail.com
  reason: The archived link opens an email client. The preview kept its text.
  labels:
  - email me
  occurrences: 1
- code: unsupported_embedded_media
  element: iframe
  target: https://share.transistor.fm/e/magic-the-gathering-drive-to-work-podcast/playlist/dark
  reason: The preview omitted the iframe that loads this separate page.
  occurrences: 1
---
As part of the normal process of leading a Vision Design team, you have to create a vision design handoff document for the Set Design team you're handing off the design to. The point of the document is to crystallize the vision of the set and explain where the set is mechanically to allow a smooth transition to the new team. A lot of changes happen between vision design and the set being released, so I thought it would be an interesting and informative look into the process as a whole and the design of *Throne of Eldraine* in particular (referred to by its code name, "Archery," throughout this document).

Here's how this is going to work: I will show you the actual document and will be jumping in from time to time to explain what's going on or give larger context. There is one paragraph in this document I can't show you and will have to black out, but I will explain why I have to black it out when I do so. Also, this document is over 7,000 words long (not counting all my words talking about it), so I'm going to break it up into two different articles. As the document itself has two parts, that seemed like the best natural breaking point. That said, let's dive right in.

# "Archery" Vision Design Handoff Document

**Vision Design team**:

*   Mark Rosewater (lead)
*   Peter Lee
*   Ethan Fleischer
*   Mark Gottlieb
*   Pete Ingram
*   Dan Burdick
*   Andrew Brown
*   Sam Stoddard
*   Mickey Cushing

**Creative Liaisons**:

*   Kelly Digges
*   Cynthia Sheppard

We always start the document by introducing the Vision Design team as well as the creative liaisons, from the Creative team, who work closely with the Vision Design team. The Vision Design team itself was never more than five people, but this particular set had a number of swaps during its four-month period. We work on a lot of products, so it's not uncommon to have team members get swapped out for one another. For no reason tied to this set, we had more swaps than normal. On the Creative team, Kelly was in charge of text and story and Cynthia was the art director. We worked closely with both of them on the worldbuilding to make sure the design and creative were in sync.

"Archery" is the beginning of a brand-new arc, taking a breather from the Gatewatch to visit a brand-new plane and watch the start of a new Planeswalker story. It was built as a spiritual successor to *Innistrad* using top-down genre tropes as a foundation. Let me begin with the vision statement:

***"Archery" is about letting the player tell their own story through gameplay.***

In my vision design documents, I like to always have a vision statement, something that boils down what is going to make this set different from all other sets. One of the most important takeaways Set Design team members have to get from this document is a clear vision for where the design needs to be headed.

To best explain what I mean by this, I am going to use a metaphor. Imagine you purchased a LEGO set called "Superhero Movies of 2017." Inside the box were a number of bags. One bag was LEGO Wonder Woman. Another was LEGO Spider-Man. A third was LEGO Guardians of the Galaxy. Now you could put together Wonder Woman and the Amazon Warriors. You could assemble World War I soldiers and Captain Steve Rogers. You could recreate the whole Wonder Woman movie. Or you could put together Spider-Man and Iron Man and the Vulture. Or you could build all of the Guardians of the Galaxy, complete with their spaceship. Each build could be contained within the movie it comes from.

But there's a completely different way to play. You can put Wonder Woman's head on Gamora's body and give her web shooters. You could give Rocket Iron Man's armor and the Vulture's wings. You could mix and match to your heart's content.

That is what "Archery" is doing. It's playing around with archetypal pieces from Camelot and fairy tales. You can cast a Sleep Spell on the Beautiful Princess to await True Love's Kiss to wake her up. Or you can give a Poison Apple to the Fairy Godmother armed with Excalibur. The Vision team has been referring to the latter as the Mad Lib effect, letting players mix and match things that don't normally go together. We feel that both recreating the original story or playing Mad Libs will be satisfying game experiences.

Longtime readers will know I'm a big fan of metaphors. I find they do a great job of helping to ground a newer concept to something the audience is already familiar with. The big takeaway I had while working on *Throne of Eldraine* was that this was a top-down set that worked differently from other top-down sets because it was playing in a space that was a) well known, and b) created by combining familiar components. This lent itself very well to a modular system where players could enjoy watching how the various game pieces interacted with one another.

Also, because of the storytelling aspect of the genre we were playing with, the set itself wanted to be useful for telling stories. Yes, normal *Magic* does this to a certain extent, but not as loudly as *Throne of Eldraine* was going to. That's what I was conveying here. This was the thing that was going to make this set shine in its own unique way (aka, the vision).

Also, note I'm referencing 2017. That's when I wrote this document. Vision design hands off two years before the set sees print.

The set breaks into two parts, the Camelot-inspired portion and the fairy-tale portion. I'm going to walk through how each is executed.

Today's column will be about the Camelot part of the design.

# CAMELOT

"Archery" is an introduction to the plane of \[name to come\], the home of Planeswalkers Rowan and Will, and it is setting up the stability that the story begins with. We come to a relatively happy world. There are conflicts, but nothing that the infrastructure that has been built up over centuries can't handle. The stability of the world is communicated through what we are calling the Camelot portion of the set, where we tie into Arthurian mythology. It's the part that represents the structure of society and government on the Plane.

If you remember my cake metaphor about *Throne of Eldraine*, that the Camelot part is the structural cake part and the fairy tale is the flashy icing part, this is me saying that without the cake metaphor (which I totally would have used had I come up with it at the time of the handoff).

The Camelot portion has the issue that we're doing something we do often enough—royalty and Knights in a medieval society—that it has a higher barrier to feel new. (Obviously, we're going to lean a lot on the creative to help with this.) Mechanically, we've chosen to give this a very structured identity. It has the loudest mechanical theme. It has the majority of the keywords. It has almost all the cycles. Its ethos is tied into the color wheel the strongest. The set is crafted to give the Camelot portion a strong structural weight to balance with the fairy-tale portion, which is going to pull focus, being the more novel part of the design.

One of the important lessons of vision design was understanding what each portion of the set was responsible for. Camelot didn't have the depth of resonance that the fairy tales did, or the splash that would help the set feel new, but what it did have was a lot of structural elements we could build the world around. As Cynthia liked to put it, "We can't make a race of Cinderellas." This is me spelling out how and why the Camelot part fit structurally into the design of the set. Once again, Vision Design's main job is creating the blueprint that Set Design is going to build the set from. Most of the walls of the proverbial house were going to be built out of the Camelot portion of the set.

Here are all the things we are doing to give the Camelot portion its identity:

## The Courts

The civilized world is broken up into five courts. As this is a *Magic* set, and the courts fill the role of providing the ethos for the world, each court is associated with one of the colors of *Magic*. Each court has its own structure and its own virtue that guides how it behaves.

When crafting a new Plane, the Vision Design team has to work closely with the Creative team to figure out how the color pie is going to be expressed in the world. The color pie is *Magic*'s core foundation, and to make a plane feel like a *Magic* Plane, it's important we find a way to filter the world through the five colors. The idea of there being five courts, one of each color, happened very early (in exploratory design and worldbuilding).

**The White Court**

The white court values the virtue of loyalty. They are all about helping out one another for the greater good. From a mechanical standpoint, we play up effects that allow one creature to help another or things that help out the group as a whole.

**The Blue Court**

The blue court values the virtue of knowledge. They are the ones trying to improve the world through discovery. From a mechanical standpoint, we play up effects that interact with cards through things like drawing, looting, and scrying.

**The Black Court**

The black court values the virtue of persistence. They are the ones who are most steadfast in achieving their goals, taking the steps that are necessary to ensure the stability of the courts. From a mechanical standpoint, we play up black's ability to return from the graveyard, both to hand and to the battlefield.

**The Red Court**

The red court values the virtue of courage. They are the ones who believe the key to victory is never being afraid to take the offensive. From a mechanical standpoint, we play up red's aggressive nature in combat, giving them extra incentives to attack.

**The Green Court**

The green court values the virtue of strength. They are the ones who believe that the key to winning the important fights is to outpower the opponents. From a mechanical standpoint, we play up both green's size and its ability to make creatures bigger, both temporarily and permanently.

Note that as I explain the theme of each court, I also touch upon how it can connect to its mechanical identity.

Obviously, each of the virtues plays into mechanical space the color already focuses on, but we've notched it up a little to highlight it in the set. There are a number of cycles that play up the virtues of the courts:

A note before we jump into the mechanical aspects of the Camelot part of the set. Vision Design creates cards not because they're necessarily going to see print, but because they're proof of the concept of things that matter for the set and demonstrate possible ways to execute on them. For each mechanic, I'll explain what was important. Also, this document is not the only communication between the Vision Design team and the Set Design team. The lead designer usually talks with the Set Design team in person, and there's a lot of back and forth as set design progresses. Finally, I tend to put actual card designs in my vision design handoffs, as they do a good job of showing how what I'm talking about directly and concretely applies to the design. R&D is trained to see things in card form, so I take advantage of that in my documents.

## Knight Cycle (Common)

Knight of Loyalty  
 2W  
 Creature — Human Knight  
 2/2  
 When CARDNAME enters the battlefield, Knights you control get +1/+1 until end of turn.

Common has cycles of Knights all labeled "Knight of \[Virtue\]." They are all 2M 2/2 creatures with an enters-the-battlefield effect that plays into the mechanical theme of its virtue.

This cycle was showing the need for something at common to help sell the virtues of the five courts (aka help play up the lens of the color pie on this world). Set design found other ways to do this.

## Oath Cycle (Common)

Oath of Persistence  
 1B  
 Enchantment — Aura  
 Enchant black creature  
 Enchanted creature gets +1/+1.  
 When enchanted creature dies, return that card to the battlefield under its owner's control.

Common has an Aura cycle all labeled "Oath of \[Virtue\]." Each is an enchant creature that can only enchant that color (and thus is pushed a bit power-wise) and has an ability that plays into the mechanical theme of its virtue.

This cycle was demonstrating one of the ways the set could push monocolored play. Set design ended up not wanting to dedicate five common slots to an aura cycle.

## Quest Cycles (Uncommon and Rare)

Seek Lost Knowledge  
 U  
 Enchantment – Quest  
 Hexproof  
 (*Mark each task as you achieve it. When the Quest is completed, sacrifice it for your reward.)*

• You control a Knight or Wizard  
 • You draw two cards in one turn  
 • You control an artifact  
 Reward – Draw 3 cards

This mechanic will be explained more below. The uncommon cycle is designed for Limited play and the rare cycle is a Constructed build-around, all thematically tied to the courts. The flavor of the quests is that of Knights of that particular court being sent on an important mission. The rares could be tied to fairy-tale stories as well as Camelot.

This is the quest mechanic that I talked about in one of my preview articles. I'll talk more about this below.

## Banner Cycle (Uncommon)

This uncommon artifact cycle shows off the banner for each court. They are artifacts that provide mana of the appropriate color and also have a triggered effect whenever you play a spell of the appropriate color. The effects are trying to play into the mechanical space of the court, but with a little more latitude as we don't want every court-themed cycle to have the same effects.

Bear Standard  
 3  
 Artifact  
 Whenever you cast a green spell, target creature gets +2/+2 until end of turn.

Like with the Auras, the Vision Design team was a little more aggressive in trying to push monocolored play. The Set Design team found that it didn't have to push quite so hard to make it happen and removed a lot of these lower-rarity cycles.

## Court Castle Cycle (Uncommon)

Red Court Castle  
 Land  
 T: Add C  
 1,T: Add RR

This uncommon land cycle shows off the courts in art and helps players play heavier color concentrations.

This was our attempt in making a cycle of lands to help support monocolor play in Limited. Set Design found it wasn't necessary.

## Leader Cycle (Rare)

Glorious Queen  
 RB06  
 BBB  
 Creature – Elf Noble  
 3/3  
 Lifelink  
 Whenever you cast a black spell, target opponent loses 1 life and you gain 1 life.

This cycle was designed around the leaders of each court. The cycle is all creatures that have a triggered effect when you play the appropriate color. They are similar to the banners but with slightly larger effects as the cycle is rare. This cycle could be tied to the courts through a means other than the leaders (maybe champions of the court), as those are probably going to be individually designed for flavor.

This cycle for the leaders did stick, and you can see how this card evolved into Ayara.

## Legendary Artifact Cycle (Rare)

Round Table  
 3W (or 5)  
 Legendary Artifact  
 Knights you control get +1/+1.  
 T: Add one mana of any color to your mana pool. Spend this mana only to cast Knight spells or to activate Knight abilities.

Each court has a special magical artifact that plays a big part in how the court functions in the story. These artifacts are all colored appropriately and have big splashy effects.

This cycle also stuck around, although, it went through many iterations in set design.

## Monocolor Play

Each court has its own philosophy which it aggressively pushes. We reflect this in the set through a monocolor theme, that is cards that encourage you to play all or mostly one color. This is something we want to push for Limited with some players playing just one color and others playing a two-color deck that prioritizes one color over the other.

Note from the editor: No really, we removed this text. You can't see it yet. It isn't ready for you. You'll find out what's coming soon enough, but now is not the time. There will be a point at which, at some future date, you learn about the thing—this magical thing—being so unfairly hidden from you. And O, how wondrous will that day be. But it is not this day.

This paragraph talks about upcoming sets that aren't public yet, so I sadly have to black it out.

There are a number of tools built into the set to help with this monocolor theme:

**Choice Costs**

This is a tool bigger than just monocolor play, but has the biggest impact on this theme, so I'm going to talk about it here. Choice costs are mana costs where there are two mana costs in the upper right-hand corner. The current plan is that one cost is the primary cost and the second cost, now in parenthesis, is an alternate cost. The primary cost is used when determining converted mana cost. The plan is to put the cost with the heaviest concentration of color as the primary cost to help out devotion down the road.

Choice costs come into three categories: (I also list a fourth category we experimented with and abandoned.)

**Category #1: Cheaper costs through color concentration – 1WW (or 4W)**

This category rewards playing more of a single color by making spells cheaper to cast. This plays in the space we formerly used in two-brids, but this system both requires no math and allows us to change the correlation between colored and colorless mana on a cost-by-cost basis (two-brid requires a 2:1 ratio).

**Category #2: Extra effects through color concentration – 1WW (or 2W)**

This category rewards playing more of a single color by adding an additional rider to the spell. Currently in the file, each instance of this type of spell is labeled with the ability word "focus." The riders tend to do one of two things: make the effect larger or add a second effect that is synergistic with the first. The flavor we are going for is paying more color makes the spell feel "stronger."

**Category #3: Artifacts that can be cast cheaper with color – 1WW (or 6)**

This category is all artifact cards, both creatures and noncreatures, that lean toward a particular color. Using that color to cast them makes them cheaper. Note that regardless of the cost spent, the artifact is colored. This will matter with some of the other monocolor themes. Many of the colored artifacts are used flavorfully to hit some of the fairy-tale tropes (see more below).

**Category #4: Multicolor cards that can be cast with different color mana – 1WW (or 2U) – ABANDONED**

We experimented with this category because the monocolor theme likes having cards that can go into two different monocolor decks. To avoid being hybrid cards, the first attempt at this category had cards where the card had a cheaper cost in one of the two colors. When this proved unsatisfying, we tried cards where the converted mana cost was the same, but one cost had more concentration of colored mana. In the end, we just changed these into hybrid spells.

This is a good example where Vision Design pushes a theme a little bit harder to make something more novel and Set Design pulls back a bit using what they feel they need to accomplish their goals for the set. I was a big fan of the choice costs, but there was a lot of baggage that came with using them (the biggest being in rules interactions and confusion of what constituted the card's cost). Obviously, the adamant mechanic came out of this exploration. Of all the things pulled out in set design, this was actually the thing I was saddest to see leave as there was something very visceral I really liked about cards having two costs. It is the role of Vision Design to push toward new spaces and Set Design to challenge when and where it makes the most sense.

**Color Restrictions**

This category helps out monocolor by having effects that either only work on a certain color or work better when targeting a certain color. The team experimented with a bunch of different cards in this space. The only thing still in the file is the Oath cycle that only enchants creatures of the appropriate color.

This went away because it wasn't needed to get people to play monocolor.

**Color Triggers**

This category is filled with permanents that trigger whenever a spell of a particular color is cast. Both the uncommon banner cycle and rare leader cycle (see above) fall into this category.

This stayed, but was scaled back.

## Knight Flavor

In a game centered on combat, an important part of capturing the Camelot feel is the Knights. We are capturing this in several ways:

**Knight Tribal**

All five colors will have Knights, each flavored to match their court. The Knight tribal cards are being focused into just two colors, white and black. This means you'll have many options when building a Knight tribal deck, but you'll have to use either white or black as one of the colors. The tribal effects have a Knight flavoring, so they tend to focus on rewards for summoning Knights or buffing your Knights in ways that will help them in combat.

The Knight tribal component was added to red by Set Design, as they felt the theme was big enough for three colors (and allowed more Draft archetypes to access it).

**Combat Mechanic**

The attribute most associated with Knights is being a good fighter, so we felt it was important to have a combat mechanic in the set which shows up mostly, if not exclusively, on Knights. We've tried a bunch of mechanics:

**Chivalry N (*Whenever this creature blocks or becomes blocked, it gets +1/+1 until end of turn.*)**

This was a renamed bushido. It ended up being too weak on offense and too strong on defense.

**Renown N (*When this creature deals combat damage to a player, if it isn't renowned, put N +1/+1 counters on it and it becomes renowned.*)**

This mechanic didn't make the Knights any better in combat and thus didn't do a great job of selling the "trained fighters" aspect. It did play up the "going on a quest" feel, but we're hitting that on another mechanic (see Quests below).

**Valiance (*Whenever this creature deals combat damage to a player, put a +1/+1 counter on it.*)**

This is the "Slith mechanic." The flavor wasn't bad, but it's snowball-y.

**Cooperation (*Whenever this creature deals combat damage to a player, put a +1/+1 counter on another target creature.*)**

This variant on the "Slith mechanic" did a much better job of capturing how the Knights work together and was less snowball-y.

**Joust N (*When this creature is blocked, it gets +0/+N until end of turn. If not blocked, it gets +N/+0 instead.*)**

This mechanic was a tweak on frenzy, adding a related effect if blocked to help with gameplay. The mechanic played well, but proved to be too hard to grok.

**Discipline N (*Whenever this card becomes blocked, put N +1/+1 counters on this card.*)**

This final combat mechanic is a tweak on bushido. It only works on attack, but has a permanent reward. This mechanic both played well in playtesting and adds to the growth/+1/+1 counter theme in the set.

The Vision Design team is recommending discipline, but more importantly, it's important for the Knights to have a named creature combat keyword even if Set Design chooses a different option.

We spent a good deal of time exploring a Knight fighting keyword. The reason I included so many in this document was that we hadn't found the perfect answer for it and I wanted the Set Design team to see what we'd explored. I was hoping that our exploration might inspire them. In the end, Set Design decided it wasn't necessary for the Knights to have a keyword.

**Quests**

Attack the Castle  
 W  
 Enchantment – Quest  
 Hexproof  
 (*Mark each task as you achieve it. When the Quest is completed, sacrifice it for your reward.)*  
 • You control a Knight or Soldier  
 • You control an aura or equipment  
 • You attack with at least three creatures  
 Reward – Put two +1/+1 counters on each creature you control.

Besides fighting, another notable thing about Knights is that they go on quests. We've captured this with a new mechanic. Quest cards are enchantments that require three tasks to perform. The actions can be performed in any order. Once all three tasks have been performed, the Quest can be sacrificed for a larger effect. Whether it's automatically sacrificed or the controller can sacrifice it when they want to is a switch that can be toggled by Set Design. They all have hexproof to keep the opponent from destroying it moments before you complete the Quest.

We feel this mechanic can be the splashy mechanic of the set. The frame will require some work, especially something to help players mark which tasks they've completed. It's possible that the Quests are something other than enchantments (although, Vision Design recommends enchantments), maybe even a new card type. If that happens, they can lose hexproof.

The uncommon cycle is tied directly to the Knights and the courts. (Currently, the first task is having a Knight or other color-specific creature type.) The rare cycle can also be tied to the Knights or possibly to different fairy-tale stories.

Every set wants something splashy, and this was our attempt at that thing for *Throne of Eldraine*. Set Design did play with it for quite a while, but eventually decided that Adventure served the role of the splash in the set and it and Quest were a bit too close with one another to do both. Quest first showed up in original *Zendikar* design, but ended up not getting used there. I do hope to one day find a home for it.

## Build-Up Theme

Another theme that runs through the whole set but leans toward the Camelot side is a build-up theme using positive Auras, Equipment, and +1/+1 counters. We can see Knights as they strengthen themselves with magic, weapons, and training. This theme is centered in white and green.

This theme got toned down quite a bit in set design, although, traces of it can still be seen.

## Camelot Tropes

The final thing we did for the Camelot part of the set is hit a bunch of tropes:

**CW01 Loyal Squire –** Every Knight has a faithful squire.

**CW03 Animated Suit of Armor –** A common trope seen in pop culture.

**CW06 Castle Rampart –** The courts are protected by their castle.

**CW07 Knight of Loyalty –** White's part of the cycle of Knights of Virtue.

**CW08 Queen's Knight –** Playing up the Knights' connection to the royalty. Also a subtle nod to the Guinevere and Lancelot story.

While we made cards inspired by Guinevere and Lancelot, we chose to stay clear of the "Guinevere and Lancelot" story.

**CW09 Knight with Lance –** The lance is a classic Knight weapon.

**CW10 Oath of Loyalty –** White's part of the Oath of Virtue cycle. Playing into Knights making oaths to royalty.

**CW16 Strategic Strike –** Capturing the Knights as strategic fighters.

**UW02 Honor-Bound Knight –** Hitting the trope of Knights being honor-bound to duty.

**UW03 Court Wizard –** The court always has a wizard or two to perform necessary magic.

**UW06 Chamberlain –** The person who manages the castle.

**UW09 Attack the Castle –** Lots of castle-attacking in Camelot.

**UW13 Shining Armor –** The attire of a noble Knight.

**RW02 Pure Knight –** One of the tropes is a knight of the highest moral standing.

**RW03 Challenging Knight –** This Knight lives to challenge others to prove their worth.

**RW04 Just Queen –** A queen of high moral standard.

**RW04 Queen Guinevere –** The wife of the white leader who runs the white court in his absence, modeled after Queen Guinevere.

Often in vision design when two cards get designed that both can't coexist, we put them into the same slot to signify that one will eventually go. We don't often ship both to Set Design, but as this was a heavy top-down set, we did.

**RW06 Form the Round Table –** The Round Table was the collection of knights that Arthur put together.

**RW09 Knightly Honor –** Hitting the importance of honor among Knights.

**RW10 Round Table –** The actual table the Knights of the Round Table sat around.

**RW11 Palace Dungeon** – Every castle has a place to keep the prisoners.

**CU02 Wise Wizard –** Another nod to the court wizards.

**CU05 Knight of Knowledge** - Blue's part of the cycle of Knights of Virtue.

**CU06 Banishing Knight** – Playing into the Knight's quest to rid the kingdom of the unwanted.

**CU13 Oath of Knowledge -** Blue's part of the Oath of Virtue cycle. Playing into Knights making oaths to royalty.

**UU08 Seek Lost Knowledge –** Merlin was always searching after lost information.

**UU11 Mystical Lance –** Playing up magical Knight Equipment.

**UU12 Cap of Knowledge –** Merlin was known for wearing a wizard's cap.

**RU06 Wise King –** Playing into the trope of the king who carefully weighs every decision.

**CB02 Omen Witch** – Hitting the trope of dark magic users using the black arts to see into the future.

**CB05 Knight of Persistence -** Black's part of the cycle of Knights of Virtue.

**CB06 Blacker Knight –** Playing into the trope of the black Knight that ventured out to do evil deeds.

**CB08 Assassin's Assistant –** Assassins were a dark part of the court.

**CB09 Returned Knight –** Hitting the trope of the Zombie Knight brought back from the dead to serve a dark lord.

**CB10 Dark Crystal Ball –** An object that lets wizards and witches peer into the future.

This and the Magic Mirror were deemed to be too similar, so this was dropped.

**CB11 Oath of Persistence -** Black's part of the Oath of Virtue cycle. Playing into Knights making oaths to royalty.

**UB03 Deathless Knight –** Some Knights have over-the-top claims about their prowess.

**UB10 Undying Knight –** A Knight that is impossible to kill.

**UB13 The Dolorous Stroke –** A wound that won't heal. The Fisher King had it.

This was one of the deeper-cut references that didn't make it. R&D uses the term "deeper cut" to mean a top-down reference that only people who know the source material well will understand.

**RB02 Pretender to the Throne –** Deceit at the highest levels.

**RB04 Backstabbing Assassin –** Another nod at assassins that deal in high-level kills.

**RB05 Glorious Queen –** A nod toward the concept of an evil queen.

**RB06 Witches' Cauldron –** Main tool of witches.

**RB08 Draught of Morgan –** A dark potion created by Morgan le Fey.

Another deeper-cut reference that didn't make it.

**CR03 Eager to Prove Knight –** Playing into trope of a Knight who will do anything to prove himself.

**CR06 Knight of Courage -** Red's part of the cycle of Knights of Virtue.

**CR10 Oath of Courage -** Red's part of the Oath of Virtue cycle. Playing into Knights making oaths to royalty.

**CR12 Power of Courage –** Playing up the knight's willingness to face danger.

**CR13 Magical Floating Dagger –** Another magical weapon.

**CR14 Tempt with Power –** Hitting trope of Knights being tested by temptation.

**CR15 Charge! –** Knights charging into battle.

**CR17 Boiling Oil –** A common weapon to protect a castle.

**UR02 Annoying Jester –** The jester is another staple of the court.

Somehow, we ended up without any jesters. I assume that was a conscious decision by the Creative team.

**UR05 Knighted Dragonslayer –** Playing into the trope of a Knight who slays dragons.

**UR07 Brave Knight –** The trope of a Knight without fear.

**UR09 Win the Tournament –** Knights compete in tournaments to show their prowess.

**UR12 Mystical Scroll –** Another tool of Merlin.

**RR05 Kidnapping Dragon –** The trope of a Dragon that kidnaps royalty (usually princesses).

**RR08 Sword in the Stone –** Arthur became king because he pulled the sword out of the stone.

There are actually two different famous swords tied to King Arthur. We included both in the vision design handoff, but we found in set design that most people thought they were the same sword, so we condensed them into one. When we return to Eldraine, I'll make sure to get a sword in the stone card as I was sad we were missing one. (It's one of the best-known tropes of Camelot).

**RR09 Magic Wand –** Another iconic tool of wizards.

**RR10 Everlasting Tournament –** The Red court has an ongoing tournament that never ends.

**CG05 Palace Knight –** A Knight that guards the palace.

**CG07 Knight of Strength -** Green's part of the cycle of Knights of Virtue.

**CG16 Joust –** Jousting was a popular means for Knights to fight in public.

As I explained, this would get changed to red as the red court is where the jousting happened on Eldraine.

**CG16 Oath of Strength -** Green's part of the Oath of Virtue cycle. Playing into Knights making oaths to royalty.

**UG05 Strong Knight –** A knight of unbelievable strength.

**UG06 Tourney Challenger –** Someone, usually in disguise, who enters a tournament only to win it to everyone's surprise, often seen in Robin Hood stories.

**UG07 Questing Beast –** Referring to a quest that involves killing a fearsome beast.

Here you can see that I was unaware this was a reference to a specific creature. (The same reason most people miss that this is a legendary creature).

**UG11 Wake the Sleeping Giant –** A quest to interact with a giant.

**UG13 Rally the Troops –** Playing up that Knights often come together to fight.

**RG04 Strong Queen –** A queen capable of winning her own fights.

**RG09 Stonehenge –** A classic ancient English monument, it has magical properties in this story.

**RZ04 Lady of the Lake –** The creature that created Excalibur and put the sword in the stone.

**RZ05 Robin Hood –** Meant to be a card that captures the Robin Hood archetype of an outcast that robs the rich to give to the poor.

**MZ01 Merlin Mentor –** Nod to Merlin.

**CA05 Barrel of Swords –** A weapons collection in a castle.

**UA04 Hound Standard –** Crest of the white court.

**UA05 Owl Standard -** Crest of the blue court.

**UA06 Snake Standard -** Crest of the black court.

**UA07 Lion Standard -** Crest of the red court.

**UA08 Bear Standard -** Crest of the green court.

**RA01 Haunted Plate Mail –** Haunted armor that moves by itself.

**MA01 Excalibur –** Arthur's magical sword.

**UL01 White Court Castle –** Shows off what the white court looks like.

**UL02 Blue Court Castle –** Shows off what the blue court looks like.

**UL03 Black Court Castle –** Shows off what the black court looks like.

**UL04 Red Court Castle –** Shows off what the red court looks like.

**UL05 Green Court Castle –** Shows off what the green court looks like.

**RL01 Knight's Quarters –** Where the Knights live.

This isn't something we list in most vision design documents, usually only with top-down designs that have a lot of individual card-by-card design components. The fairy-tale list you'll see next week gets into a lot finer detail. We found the knowledge of Arthurian lore was lower, so I felt it best to list everything. This list also gets into general tropes of the genre as much as specific Camelot references as more of the world building was going to sit on the Camelot part of the set.

* * *

Whew! As I explained above, there was too much to fit into one column, so I'll be back next week with the fairy-tale portion of the document. As always, I'm eager to hear your feedback about today's column. Did you like seeing this document and is it something you'd like me to do more of in the future? You can email me or contact me through any of my social media accounts ([Twitter](https://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), and [Instagram](http://instagram.com/mtgmaro)).

Join me next week for part 2.

Until then, may you find a use for work you did years ago.

### Drive to Work

*   [**Episode 688**](/podcasts/2bd394c93d1e0070d1bdc39916922fc848fb05f3dfb01e5c258ebb5afff0ab59) Subtypes · [MP3](https://media.ormos.uk/2b/d3/2bd394c93d1e0070d1bdc39916922fc848fb05f3dfb01e5c258ebb5afff0ab59.mp3?download=1)
*   [**Episode 687**](/podcasts/7a3c4be432a29aee5bc47eeb32301c15d2b90b7738b919ba695368b0d509905f) Throne of Eldraine Cards, Part 2 · [MP3](https://media.ormos.uk/7a/3c/7a3c4be432a29aee5bc47eeb32301c15d2b90b7738b919ba695368b0d509905f.mp3?download=1)
*   [**Episode 686**](/podcasts/c0dda9a2956dc03a67b7b3d2343637b300e92a6131aab01b2ae42f2e4579412c) Throne of Eldraine Cards, Part 1 · [MP3](https://media.ormos.uk/c0/dd/c0dda9a2956dc03a67b7b3d2343637b300e92a6131aab01b2ae42f2e4579412c.mp3?download=1)
*   [**Episode 685**](/podcasts/011698a169e68e0f7946b97fc535f6001a6b2887202f357a5bb502fdbb7fa384) Things Not Going According to Plan · [MP3](https://media.ormos.uk/01/16/011698a169e68e0f7946b97fc535f6001a6b2887202f357a5bb502fdbb7fa384.mp3?download=1)
*   [**Episode 684**](/podcasts/eb6b6f346e1414cb20b38ae6429eb852d8f4620a550544f754db1fb9dcbd5642) Throne of Eldraine · [MP3](https://media.ormos.uk/eb/6b/eb6b6f346e1414cb20b38ae6429eb852d8f4620a550544f754db1fb9dcbd5642.mp3?download=1)