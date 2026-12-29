---
id: 4dsr3cmq
kind: article
lang: en
path: /en/articles/makingmagic/2014/04-07-the-incredible-journey-part-1
title: The Incredible Journey, Part 1
published: '2014-04-07'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    lang_detected: en
    capture_id: 652417
    url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    captured_at: '2014-04-27 08:30:23+00'
    rule: aspx.article_heading
  published:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    lang_detected: en
    capture_id: 652417
    url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    captured_at: '2014-04-27 08:30:23+00'
    rule: aspx.byline_date
  authors:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    lang_detected: en
    capture_id: 652417
    url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    captured_at: '2014-04-27 08:30:23+00'
    rule: aspx.byline
  column:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    lang_detected: en
    capture_id: 652417
    url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
    captured_at: '2014-04-27 08:30:23+00'
    rule: aspx.archive_link_column
    registry_match: registry.explicit
  duplicate_sources:
  - tx87yse5
sources:
- document_id: 4dsr3cmq
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
  lang: en
  template: aspx
  captured_at: '2014-04-27 08:30:23+00'
  capture_id: 652417
  wayback_url: https://web.archive.org/web/20140427083023id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
- document_id: tx87yse5
  url: https://magic.wizards.com/en/articles/archive/making-magic/incredible-journey-part-1-2014-04-07
  page_key: magic.wizards.com/en/articles/archive/making-magic/incredible-journey-part-1-2014-04-07
  lang: en
  template: drupal
  captured_at: '2022-05-23 03:15:10+00'
  capture_id: 890286
  wayback_url: https://web.archive.org/web/20220523031510id_/https://magic.wizards.com/en/articles/archive/making-magic/incredible-journey-part-1-2014-04-07
- document_id: z1d9gkhz
  url: https://magic.wizards.com/en/articles/archive/incredible-journey-part-1-2014-04-06
  page_key: magic.wizards.com/en/articles/archive/incredible-journey-part-1-2014-04-06
  lang: en
  template: drupal
  captured_at: '2022-01-25 03:02:28+00'
  capture_id: 711556
  wayback_url: https://web.archive.org/web/20220125030228id_/https://magic.wizards.com/en/articles/archive/incredible-journey-part-1-2014-04-06
- document_id: qd4r86ss
  url: https://magic.wizards.com/en/news/making-magic/incredible-journey-part-1-2014-04-07
  page_key: magic.wizards.com/en/news/making-magic/incredible-journey-part-1-2014-04-07
  lang: en
  template: contentful
  captured_at: '2024-05-18 03:38:33+00'
  capture_id: 221132
  wayback_url: https://web.archive.org/web/20240518033833id_/https://magic.wizards.com/en/news/making-magic/incredible-journey-part-1-2014-04-07
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: 4dsr3cmq
  capture_id: 652417
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
  wayback_url: https://web.archive.org/web/20140427083023id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/294
  captured_at: '2014-04-27 08:30:23+00'
  template: aspx
  sha256: a331b8fd3d4b9c66690106653b5c7de7e742d8870f1eed0e8e2d2c61d081c5de
render_recovery:
- code: unsupported_embedded_media
  element: iframe
  target: http://vine.co/v/MAUOUiBrBMT/card
  reason: The preview omitted the iframe that loads this separate page.
  occurrences: 1
display_title: The Incredible <i>Journey</i>, Part 1
---
Welcome to the first week of *Journey into Nyx* previews. All this week and next, we'll be previewing the third and final set of the *Theros* block. As I write the design column, it seems like perhaps I should tell the story of how *Journey into Nyx* got designed. It even ties directly into my preview card. Convenient how that all works out. There's a lot to talk about, so let's get started. 

### Journey: The Band

Before I tell the story of the design, I would like, as usual, to introduce the design team.

**Ethan Fleischer (Lead)** 

![](https://i.ormos.uk/7c/f2/7cf2fa94df58dc594e5462af58cfc0bbcdf1f1015d5d71abda5ac20121635fcb.jpg)

Five years ago, Ethan Fleischer was just another **Magic** player. He lived in Portland, Oregon, with his family of five and managed the philosophy section of the largest independant bookstore in the world ([Powell's Books](http://en.wikipedia.org/wiki/Powell%27s_Books), for those who have never had the pleasure of visiting it). Ethan was in school learning animation when he heard we were running a [second Great Designer Search](/en/articles/greatdesignersearch2/2011/03-07-the-great-designer-search-2) (GDS). On a whim, he decided to enter it, doing far better than he had expected. Upon winning the GDS2, Ethan came up to Seattle for a six-month internship, which he would turn into a fulltime job.

When you first begin as a **Magic** designer, you are put onto a number of different design teams as well as the occasional development team. Ethan's first design team was *Gatecrash*, where he learned we were using one of his designs from the GDS2, evolve, as the keyword mechanic for the Simic. I then put Ethan on the *Theros* design team as what we call my "strong second," where I put him in charge of overseeing the upkeep of the file. Ethan was also put on the design team of *Born of the Gods*. 

The master plan for having Ethan on every design team of the *Theros* block was that, come the third block of the set, Ethan was going to get his first design lead. There's really no easy way to work your way up to your first design lead, so I made sure he had as much knowledge of the block as possible and then tossed him in the deep end. (Okay, I was there as a metaphorical lifeguard.) 

A first design lead can be very daunting, but Ethan attacked it with gusto. At my request, Ethan had done a significant amount of research on Greek mythology. Also, as part of the GDS2, he had built his own world and started created elements of the first large expansion of the "block" set on his world. These two things, combined with the experience of being on both previous design teams, I felt, gave Ethan the best chance for success.

I've led a lot of design teams, so when I talk about it I might make it sometimes feel like leading a design is run of the mill, but in reality—especially when it's your first time—it is anything but. Ethan did a wonderful job stepping up and delivering a beautiful completion to the *Theros* block. The reason I chose Ethan as the winner of GDS2 was that I enjoyed how he processed design. He's very good at seeing the bigger picture and understanding what elements matter most. Watching him lead the design for *Journey into Nyx*, I was happy to see I had chosen my winner well. 

**Dan Emmons** 

![](https://i.ormos.uk/59/22/5922afff4a9b55ce1c712eefd60326a5976f00103d2a7e8235608f5fb02ce18e.jpg)

Dan is the most junior of the **Magic** designers. He first got attention helping out the finalists of the GDS2, but his road to **Magic** design was a very different one from Ethan. Dan joined Wizards of the Coast in game support (what used to be called customer service). Shortly after being hired, he came to me to ask what he could do to be a game designer. I told him to start with hole filling and if things went well we would advance from there. Well, things did go well—very, very well. Dan was then put onto some smaller design teams and eventually ended up on the design team of *Dragon's Maze*. **Magic** was doing so well that we had a new design team slot created and my first choice was Dan. 

Dan has unbounded energy as a designer and will always give you lots of options. He also really enjoys thinking about the reasons behind the designs and I find him a boon to a design team because he always asks great questions about things that the design team really needs to think about. I had no doubt Dan would be a great addition to *Journey into Nyx* and he was. 

**Erik Lauer** 

![](https://i.ormos.uk/6b/8a/6b8a8b95b110424bf99be6780e58ac2599ef7d1339f063c257c887b8c8d30d6f.jpg)

My first interaction with Erik Lauer was as a pro player. He was the main deck builder, known as the "Mad Genius," of a very prominent **Magic** team known as Team CMU (named after [Carnegie Mellon University](http://en.wikipedia.org/wiki/Carnegie_Mellon_University), where some of the original members attended). Erik built the Necro deck that Randy Buehler used to win the first Pro Tour (Chicago '97) and would later Top 8 himself at PT Rome. Randy and I had become friends, and I later recommended him to Bill Rose for a job in R&D. Randy did well in the job, eventually becoming my boss as director of **Magic** R&D (Aaron Forsythe's current job). Randy was the one who brought Erik to R&D. Erik has also done well in R&D and is currently head developer, my equivalent on the development side. 

Every design team has a developer on it, what we call a "development representative," or "dev rep," so Erik has had numerous chances to serve on design teams. Erik is quite smart and has a very logical outlook on how he perceives **Magic**. He is quite good at looking at how something is executed and being able to explain whether or not, in the end, it will accomplish the mechanical role the design team is attempting for it. Erik has also proven pretty good at making cool individual card designs. 

**Mark Rosewater** 

![](https://i.ormos.uk/a1/6b/a16b75a59a3910ed0c319b6c9a85b7c7aea902f7f0a59a7253afccede809bb9a.jpg)

As I said above, my major role here was to be a support for Ethan on his first design lead. He and I met one-on-one each week to walk through how the design was going and talk through issues. As for my past history, if you don't know it, [I have a large archive of articles for you to read](https://web.archive.org/web/20140501120753/http://www.wizards.com/Magic/Magazine/Archive.aspx?author=Mark%20Rosewater). 

  
  

**Matt Tabak** 

![](https://i.ormos.uk/6c/70/6c709b4120cfd6138ea23f04994ec3f4dee7f1a3c8b6fed05875fc2efc5e868c.jpg)

Matt is a man of multiple hats. Most of you probably know him as the rules manager, the man who makes sure the wheels don't come flying off the game. When he's not busy managing rules, Matt is a member of the **Magic** editing team. He also is very tall and not so easy to high five. 

  
  
  

Matt was on the design team for *Dark Ascension*. Things obviously went well and we invited him back for a second design-team stint. It's always nice having the rules manager on a design team because you often get questions where the answer is, "We should go ask Matt." Having Matt one chair over makes those talks pretty simple. Also, it's very nice to be able to get a rough sense of templates early on, and although we normally get rough templates from Matt in design, having him there speeds it along. 

Because he comes from such a different vantage point from most of the designers and developers, he has a unique way of looking at the game, and as such, designs some very interesting cards. Forget for a second that he's my archnemesis when I say he was a pleasure to have on the team. 

### Third and Game

With the introductions out of the way, it's time to start talking about the design of *Journey into Nyx*. Well, almost. Before, I get to that, I need to talk a little about third sets. In fact, I wrote [an entire article about third sets](/en/articles/makingmagic/2013/04-29-third-times-the-charm), where I went back and looked at every third set in history. Here's a secret about third sets I didn't talk about in that article: they're a pain! 

![](https://i.ormos.uk/d4/b8/d4b8f4be5761b412a9b420ed09f2433b346b3e61f7bdd98490b262017ec7184a.jpg) 

Art by [Greg Staples](https://web.archive.org/web/20140407000000/http://gatherer.wizards.com/pages/search/default.aspx?output=spoiler&method=visual&action=advanced&artist=[%22greg%20staples%22])

Let me walk you through why:

**#1: You have to deliver on what the first two sets established, yet you have to keep the block from getting stale** 

I talk a lot about the power of patterns. If there are three of something, and the first and second things act in a certain way, there are expectations that the third will as well. This means that players come to the third set with a lot of expectations. Yet, at the same time, the third set has to deal with fatigue. The players have already spent seven to eight months interacting with this block. They want things shaken up a little to add some newness. The third set has to be old and comfortable yet new and different. These two things are pulling in opposite directions, yet the third set has deliver on both.

**#2: The first two sets used up a lot of stuff** 

Let's say you want to have a garage sale. You go through your house to find things you think will sell well. And then you use them in your garage sale. Now, the next time you go to have a garage sale (assuming you have one four months later), you don't have as much stuff to choose from because the first garage sale used a lot of the good stuff, but you find stuff and have a second garage sale. Now, three months later, let's say you want to have yet another garage sale. You're going to have some problems, because your house at this point is pretty picked over. Third sets forever have to deal with being third.

**#3: You have to work with what's come before** 

Not only do you have less stuff to choose from, you also have more limitations on what you can do because you have to follow decisions previously made in the block. You also have to make sure that your new stuff is synergistic with the old stuff in the block, which just makes your options more and more limited.

**#4: You've got a story to tell** 

When you're doing the large first set, you're working with creative to craft the story. By the third set, there's a story already and it's your job to follow it as best you can. Yeah, you can tweak things a little, but more often than not you have to make your mechanics work with what the story is.

**#5: Development puts things off limits** 

By the time the third set starts design, the first set has been in development for quite a while and it's figured out a lot of things. Usually, that means development has figured out what problem areas the first set has stumbled onto and it warns you away from those. While having this feedback is very valuable, it's yet another thing restricting what you can do.

Once you examine all the limitations, you learn that you're going to have to be very creative because there are a lot of restrictions. The tale of *Journey into Nyx* design is the tale of a team sent on a quest with angry and fickle gods all around them. Can they find their metaphorical golden fleece? 

### "I Love it When a Plan Comes Together"

As head designer, one of my responsibilities is to look out for all my design teams. I'm well aware of the complications of doing a third set, having done numerous ones myself, so I always try to make sure in the block plan we do something to help out the third set. The key is carving out a mechanical space to allow the third set to have something all its own. It needs to be something that fits into what the block is doing but something we can do without for the first two sets—something useful but not critical. Finally, it's ideal if it's something enough players want that its absence will be noted and players will ask us for it.

![](https://i.ormos.uk/45/9f/459f6a26fb47d49e8b92144f243e8813a119564b28b68acaaf07b44920f9d278.jpg) 

Art by [Raymond Swanland](https://web.archive.org/web/20140407000000/http://gatherer.wizards.com/pages/search/default.aspx?output=spoiler&method=visual&action=advanced&artist=[%22raymond%20swanland%22])

The first set to ever do this was *Apocalypse* in the *Invasion* block. *Invasion* was the first multicolor-themed block. While working on the first set, we figured out that we could hold back enemy-colored cards. They were useful but not crucial. By holding them back, we were then able to give the third set a very strong identity. Now, not every set has something as meaty as enemy-color gold cards to hold back, but it was important that we found something. 

In addition, we needed to make sure that the block held together as a cohesive whole. Part of block planning is making sure that each set plays a role in the larger block. In the case of *Theros*, the block was heading toward a conflict between the gods and the denizens of the world. (This creative element would shift some over time, but during design, the conflict was an all-out war.) Part of figuring out the design for *Journey into Nyx* was figuring out what that conflict meant. It turns out that both problems had the same solution. 

The key to designing a conflict is making sure that you give each side a mechanical identity. For *Journey into Nyx*, that would mean defining both the gods and the denizens of the world through game play. To do that, we started by looking at what the block had previously done. I'll start with the Gods. 

### The Gods

**The Gods:** Well, duh. These indestructible enchantment creatures have been one of the main focuses of the block. 

**The Gods Equipment:** These legendary Equipment are the first artifact enchantments in **Magic**. 

**Bestow:** This mechanic of enchantment creatures that can be either creatures or Auras were creations of the gods. 

**Inspired:** This *Born of the Gods* mechanic represents the influence of the gods on the mortals of the world. 

**Auras:** Throughout the block, enchantments, particularly Auras, represent the impact of the gods upon the world of *Theros*. 

**Global Enchantment Creatures:** Besides the Gods and the bestow creatures, there are a number of enchantment creatures with static abilities. 

As you look through the gods' side of the equation, one thing comes through loud and clear. The gods are synonymous with enchantments in this block. That means, if you wanted to allow players to put together a deck representing the gods' side, it would have a strong enchantment component—a very strong enchantment component. In fact, when you stop to think about what a deck made up of the gods' side is, it seems it would be a deck of nothing but enchantments.

![](https://i.ormos.uk/35/e2/35e2c55e8f3807f4b52a4beea87c7588befea4f5c91a9d54e9723fe2eea4f9a2.jpg) 

Art by [Matt Stewart](https://web.archive.org/web/20140407000000/http://gatherer.wizards.com/pages/search/default.aspx?output=spoiler&method=visual&action=advanced&artist=[%22matt%20stewart%22])

This brings us back to the first point. Is there something *Theros* block really wants but that we could hold back for the third set? And the answer became obvious. What have players wanted to do from the moment we introduced an enchantment theme, including the first ever (well, ignoring one futureshifted card) enchantment creatures? They have wanted to make an all-enchantment deck. The existence of enchantment creatures makes this viable for the first time in the history of **Magic**. 

So why haven't they? Because they needed something that we held back on. You see, there was something that the block wanted but didn't need, something useful but not crucial. That thing? "Enchantment matters" cards. Let me explain. Usually, when we do a mechanical theme, we include cards that encourage you to play a lot of that subset of cards together. For example, in *Mirrodin*, the first block all about artifacts, we included a lot of cards and even a whole mechanic that said, "Hey, put as many artifacts in a deck as you can." 

We knew it was something players were going to want, but as we started creating *Theros* we quickly realized that it wasn't something we had to have. The set actually worked just fine without it. In fact, by not giving players something to make a deck full of enchantments, we encouraged them to combine different elements of the set together. 

That's when we realized that if we were building toward a conflict, that perhaps that is the thing we could save. The final set wanted the gods' side to band together, which meant, finally, the story would encourage us to enable the all-enchantment deck. By holding back on the "enchantment matters" cards, we could save something for the final set, and something we knew a lot of players would eagerly want.

So for all of those who have been writing to me begging for some "enchantment matters" cards, I have some good news for you. *Journey into Nyx* not only has a bunch of individual cards for you, but we even have a whole mechanic. Which all leads us to today's preview card. 

If you're eager to build an all-enchantment deck, have I got a card for you. It is called Eidolon of Blossoms and it's about time for you all to get acquainted. 

![](https://i.ormos.uk/3c/62/3c6275c8d9a2a764c7a9f74525ce9fa2555d457f71a16a9e410c1f696f7d4398.jpg) 

  

Eidolon of Blossoms shows off constellation, one of *Journey into Nyx*'s two new mechanics. Constellation is a mechanic that triggers whenever the card it's on (always an enchantment), or another enchantment, enters the battlefield. In this particular case, it does the thing that has been the most requested all block—an "Enchantress." Okay, it's a Spirit by creature type, but it does the thing that all the classic [Enchantresses](https://web.archive.org/web/20140407000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&name=+[Enchantress]&type=+[%22Creature%22]) have done—it draws you a card for each enchantment that enters the battlefield. Unlike every previous "enchantress," this one is itself an enchantment, which means that playing additional ones will also net you cards. 

The constellation mechanic came about because we had a simple goal, which was, we wanted a mechanic that tied the gods' side together. As the connective tissue was enchantments, that meant the mechanic had to have an "enchantment matters" component. We tried a number of ideas, but the one that stuck was originally called enchantmentfall. Much like landfall, it rewarded enchantments entering the battlefield.

The one tweak we made to it was deciding to stick the mechanic only on enchantments. We did this because we wanted constellation to be seen as a god thing and the gods were synonymous with enchantments. Also, it allowed us to have the constellation cards generate an effect not just whenever another enchantment entered the battlefield, but when the constellation cards themselves entered the battlefield, ensuring that they would always generate their effects at least once. This also allowed us to make other "enchantment matters" cards, which could then interact with the constellation cards.

I only get one preview, but I promise that there are plenty more "enchantment matters" cards in the set, including a number more cards with constellation. There are also more bestow cards, more inspired cards, more global enchantment creatures, and even some (gasp) noncreature global enchantments.

### But Wait, There's More

This, of course, leads to the next question. All right, I've explained all about the god side. What is the mechanical identity for the denizens of the world? What does *Journey into Nyx* have to offer them? That's a great question. One I'll be answering next week with Week Two of *Journey into Nyx* previews. I'll show off the set's other new mechanic, as well as explain to you what all is going on with the nonenchantment part of the set. As you'll see, it's the more complex side of the story. 

![](https://i.ormos.uk/cb/32/cb32d5dd877c6097bda3f720e1eae6266c1d21026e58c0a8f4a0e44505306781.jpg) 

Eidolon of Blossoms | Art by [Min Yum](https://web.archive.org/web/20140407000000/http://gatherer.wizards.com/pages/search/default.aspx?output=spoiler&method=visual&action=advanced&artist=[%22min%20yum%22])

As always, I'm eager to get your reaction to what I've showed off today. You can email me, respond to this thread or talk to me through any of my social media ([Twitter](https://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), [Google+](https://plus.google.com/107824009487778543249/posts), and [Instagram](http://instagram.com/mtgmaro#)). 

Until then, may you have an enchanted evening.

  

* * *

  

### "Drive to Work #110 & #111—*Judgment*, Part 2 and Part 3"

This week's two podcasts are the second and third parts of my three-part series on the design of *Judgment*, the third and final set in the *Odyssey* block. 

<table>&#10;  <tbody><tr>&#10;    <td>&#10;      &#10;      &#10;      <div id="magic1"> Multi </div>&#10;      &#10;    </td>&#10;  </tr>&#10;</tbody></table>

  

*   [**Episode 111**](https://media.ormos.uk/03/b0/03b0e447f681f0eb27f8cc8f7ab109cfd4215acf91440dab08f93475765758a5.mp3) : *Judgment, Part 3* (13.6 MB)
*   [**Episode 110**](https://media.ormos.uk/76/cc/76cc57798bd37fb99fdd278a235891a0b63ac6c364a0f9f08486cd379e6c25d4.mp3) : *Judgment, Part 2* (14.3 MB)
*   [**Episode 109**](https://media.ormos.uk/a7/d2/a7d288cf216a4307d726b64477796f957717d60e64f1a5992962f1a278465caa.mp3) : *Judgment, Part 1* (13.1 MB)
*   [**Episode 108**](https://media.ormos.uk/e5/f9/e5f9fb1e44789b958008459cf4100b41d199af6c0fce67632e04a826cb9e26d0.mp3) : *Invitational, Part 4* (15.9 MB)
*   [**Episode 107**](https://media.ormos.uk/f2/af/f2af4a669a45bd08eade0e0fd19331a330b9541e0376a0c0c2d2ccd34bfd153c.mp3) : *Design Skeleton* (17.8 MB)  

*   [**Complete Drive To Work Podcast Archive**](/en/articles/makingmagic/undated/drive-to-work-podcast-archive)

  
  

* * *

  

### So You Want to Work at Wizards?

Whenever I post job openings, people always respond very positively. It's good for us, as it helps us find **Magic** players with appropriate skills, and it's good for you, as it helps you find jobs inside Wizards of the Coast you're skilled at. As long we all continue to benefit like that, I'll continue to post job openings.

Today, we're looking for two jobs in our organized play (OP) department. 

The first is for senior manager, organized play promotions. The requirements are:

*   5+ years of marketing experience in gaming / leisure industry
*   3+ years of management experience
*   3+ years of budget management experience
*   BS Degree (Marketing Preferred)

And asks for the following knowledge, skills, and abilities:

*   Demonstrated marketing skills
*   Strong strategic and analytical skills
*   Demonstrated ability to offer creative solutions
*   Leadership and managerial skills
*   Good knowledge of consumer outreach tools and services
*   Demonstrated ability to think globally
*   Excellent communication skills
*   Ability to work effectively with diverse groups of people
*   Demonstrated ability to be insightful of consumer/marketplace behavior
*   Familiarity with Wizards of the Coast products
*   Good presentation skills

If you think that sounds like you, see the full job listing [here](https://web.archive.org/web/20140407000000/http://company.wizards.com/about/careers/senior-manager-organized-play-promotions-job-renton-wa-us?careers-view=1). 

The second is for senior manager, organized play programs & operations. The requirements are: 

*   Strong analytical skills
*   Ability to think both strategically and tactically (attention to details).
*   Demonstrated ability to offer creative solutions
*   Leadership and managerial skills
*   Demonstrated ability to think globally
*   Excellent communication skills, especially written
*   Ability to work effectively with diverse groups of people
*   Solid understanding of technology tools and programs
*   Familiarity with Wizards of the Coast products
*   Good presentation skills
*   Ability to prioritize projects with conflicting deadlines

And asks for the following knowledge, skills, and abilities: 

*   3+ years of management experience
*   3+ years of prior experience in hobby game industry
*   3+ years of experience developing marketing plans for products or services
*   3+ years of budget management experience

If you think that sounds like you, see the full job listing [here](https://web.archive.org/web/20140407000000/http://company.wizards.com/about/careers/senior-manager-organized-play-programs-operations-job-renton-wa-us?careers-view=1). 

![](https://i.ormos.uk/0d/4d/0d4df1c86071a2369ed32d2ce0f183a1e651fa13b450a88aabd3ff47a77244e5.png)

![](https://i.ormos.uk/9f/a0/9fa07821341a1a7999cfdc7cf7ffde57ad6a1ed6d0d939432d442e456796dd88.png) 

[![](https://i.ormos.uk/6a/f1/6af19438b6c5df794d0b76c75d7e0fb8c7a72b1fb5e2f21fa46accdedd2309df.png)](/en/events/2008/prerelease-facts/worldwide-prerelease-tournaments) [![](https://i.ormos.uk/7e/2f/7e2f721e833e1906529e9b9d08416c9486ed6137113a27497b7036ba8362f12b.png)](https://web.archive.org/web/20140427050043/http://www.wizards.com/Magic/TCG/Products.aspx?x=mtg/tcg/products/journeyintonyx)

  

<table>&#10;      <tbody><tr>&#10;        <td>&#10;          <a href="https://twitter.com/share">Tweet</a>&#10;        </td>&#10;        <td>&#10;          <div>Words</div>&#10;        </td>&#10;        <td>&#10;          <div id="fb-root">&#10;            <div>Words</div>&#10;          </div>&#10;        </td>&#10;      </tr>&#10;    </tbody></table>

  
 ![](https://i.ormos.uk/ee/bc/eebc9f1b548c59b7947a90d215262e44e4a9582c81af01566b4ec9ea53d7b0b6.jpg) ![](https://i.ormos.uk/a0/65/a0658c1b6a62118932db3811fc9a92220443b977b8ae41aa22408223195eb6ab.jpg)

 

![Mark Rosewater](https://i.ormos.uk/36/f7/36f721b7d86cd6baa42e539d43b8e75e0b0213a5a1b8570f547b0e9cfc889867.jpg "Mark Rosewater")

<table>&#10;    <tbody><tr>&#10;      <td>&#10;        <b>Mark Rosewater</b>&#10;        <br>&#10;        <a href="https://twitter.com/maro254">@maro254</a>&#10;        <br>&#10;        <a href="https://web.archive.org/web/20140407000000/http://www.wizards.com/company/emailtoauthor.asp?author=Mark%20Rosewater&amp;headline=[The%20Incredible%20Journey]">Email Mark</a>&#10;      </td>&#10;      <td>&#10;        <br>&#10;        <a href="https://web.archive.org/web/20140415025705/http://www.wizards.com/magic/magazine/archive.aspx?author=mark%20rosewater">Author Archive</a>&#10;        <br>&#10;        <a href="https://web.archive.org/web/20140410010616/https://www.wizards.com/magic/magazine/archive.aspx?tag=making%20magic&amp;description=making%20magic">Making Magic Archive</a>&#10;      </td>&#10;    </tr>&#10;  </tbody></table>

  

Working for **Magic** R&D since October, 1995, Mark Rosewater is currently the head designer. His hobbies include spending time with his family, talking about **Magic** on every known medium (including [a daily blog](http://markrosewater.tumblr.com/) and a [weekly podcast](https://itunes.apple.com/us/podcast/magic-gathering-drive-to-work/id580709168)), and writing about himself in the third person. 

 