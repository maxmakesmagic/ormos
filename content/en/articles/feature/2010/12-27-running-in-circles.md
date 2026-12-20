---
id: 1tcjns4h
kind: article
lang: en
path: /en/articles/feature/2010/12-27-running-in-circles
title: Running In Circles
published: '2010-12-27'
column_slug: feature
column: Feature
authors:
- slug: alexisjanson
  name: Alexis Janson
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/running-circles-2010-12-27
    lang_detected: en
    capture_id: 1162469
    url: https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
    captured_at: '2022-09-25 04:57:53+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/running-circles-2010-12-27
    lang_detected: en
    capture_id: 1162469
    url: https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
    captured_at: '2022-09-25 04:57:53+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/running-circles-2010-12-27
    lang_detected: en
    capture_id: 1162469
    url: https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
    captured_at: '2022-09-25 04:57:53+00'
    rule: drupal.div_author
  column:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/feature/123
    lang_detected: en
    capture_id: 578210
    url: http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/feature/123
    captured_at: '2011-04-03 13:36:06+00'
    rule: aspx.archive_link_column
    registry_match: registry.explicit
sources:
- document_id: 1tcjns4h
  url: https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
  page_key: magic.wizards.com/en/articles/archive/running-circles-2010-12-27
  lang: en
  template: drupal
  captured_at: '2022-09-25 04:57:53+00'
  capture_id: 1162469
  wayback_url: https://web.archive.org/web/20220925045753id_/https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
- document_id: 1tcjns4h
  url: http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/feature/123
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/feature/123
  lang: en
  template: aspx
  captured_at: '2011-04-03 13:36:06+00'
  capture_id: 578210
  wayback_url: https://web.archive.org/web/20110403133606id_/http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/feature/123
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 1tcjns4h
  capture_id: 1162469
  url: https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
  wayback_url: https://web.archive.org/web/20220925045753id_/https://magic.wizards.com/en/articles/archive/running-circles-2010-12-27
  captured_at: '2022-09-25 04:57:53+00'
  template: drupal
  sha256: 0da4399b1f11fbea250fae79eebd32001500c24c66d1fd7090d6bb5888986fd9
render_recovery: []
---
*Wizards of the Coast offices are closed for the holidays, so we're rerunning some of our favorite articles of the year. Each column author picked two of his articles to rerun, and I, as the editor of Daily MTG, picked the features. We did run two new features last week, however: the December 20 [Banned & Restricted announcement](https://web.archive.org/web/20101227000000/https://magic.wizards.com/en/articles/archive/december-20-2010-dci-banned-restricted-list-announcement-2010-12-20), and an all-new episode of the [Great Designer Search 2](/en/articles/greatdesignersearch2/2010/12-15-gds2-design-challenge-3-contestants-submissions), complete with judging, elimination, and the latest Design Challenge.*

*I chose Alexis's article about* Scars of Mirrodin *design because, even as someone inside the building who's done some **Magic** design and development work—I always learn something from her articles about the process, practice, and philosophy of game design in general (and **Magic** design in particular). This article is packed with solid, meaty info about how the design team distilled the mechanics and themes of Scars from a huge possibility space.*

*We'll be back on Monday, January 3, 2011 with all-new articles, and* Mirrodin Besieged *previews kick into gear not long after. See you then!*

*Kelly Digges*  
*Daily MTG Editor*  
***magicthegathering.com***

*This article originally ran on October 11, 2010.*

 

When the *Scars of Mirrodin* design team first met, we discussed the goals for the set and block, and laid out the items that were expected to be in the final design. At that time, we already knew it would be Mirrodin against Phyrexia, that poison would return, and that artifacts would matter. When the set hit the printers, it contained Mirrodin throwbacks, Mirran cards, Phyrexian cards, poison, and tons of cards that made artifacts matter.

What transpired between those two endpoints was surprisingly complex—even with this specific vision, *Scars of Mirrodin* had more iteration and dead ends than any other design team I've been on. What follows is my attempt to describe just how much work goes into a set that never makes it onto a single printed card.

### Recycling Mirrodin

Returning to an existing block presented us a puzzle. We knew what Mirrodin was, and we knew what represented it mechanically. We wanted to maintain that familiar feel as much as possible.

![](https://i.ormos.uk/c0/fc/c0fce4a389c978419cbd95ad56db9c2dd17edcaa1460d30c976321411a5b5d05.jpg)

Our first order of business was looking at the existing elements from *Mirrodin* block. Artifacts and some sort of "artifacts matter" cards were the obvious inclusions. Equipment and indestructible would likely show up, but these had become evergreen and carried little weight here. Scry had just been reprinted in ***Magic** 2011*, and entwine and sunburst were too unrelated to the core *Mirrodin* flavor we were aiming for. That didn't leave a lot of existing space to explore, but we dutifully picked through it all.

**Artifacts that involve color:** This was the first design space to be mined. Fortunately for this article, *Shards of Alara* had already used one of the most simple and interesting evolutions available to us—artifacts with colored mana cost. Had Esper not existed, our journey might've ended here. Without an elegant way to reinvent this space, we decided it was better to avoid it for now.

![](https://i.ormos.uk/41/e4/41e4acd6ae3db5181597cd5ac58e6571d7817f31c97df589d9e71b3dd1fbb81e.jpg)

Without a "Get Out Of Jail Free" card, we had to get to work. We toyed with artifacts that cared about colored mana; different ways of playing with colored mana in your mana pool; [Crystal Shard](https://web.archive.org/web/20101227000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Crystal+Shard) variations; [Spellbomb](https://web.archive.org/web/20101227000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&name=+%5BSpellbomb%5D&format=%5B%22Mirrodin+Block%22%5D) variations; and many other "color matters" artifact mechanics.

Even though we tried a dozen new mechanics in this space, we ultimately settled on simply using colored activations, with a small tweak on a new cycle of [Spellbombs](https://web.archive.org/web/20101227000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&name=+%5BSpellbomb%5D&set=%5B%22Scars+of+Mirrodin%22%5D). Everything else felt too mechanical or complicated, and nothing was fun enough to make up for it.

![](https://i.ormos.uk/33/5e/335e491b601262adb03045426423acf00684cd3bf7d0a3d4238b8070a6668eb5.jpg)

**Affinity:** Seeing as how this worked out so perfectly in the last *Mirrodin* block, we figured there was nothing left to explore here and moved on. I had a great paragraph explaining why we skipped affinity, but like everything else related to affinity it got banned.

*(Note: MaRo's [article](https://web.archive.org/web/20101227000000/https://magic.wizards.com/en/articles/archive/something-wicked-way-comes-part-2-2010-09-13) challenges this timeline and says affinity came before imprint, but this is wrong—we didn't seriously put affinity into the file until late.)*

**Myr:** Our earliest *Scars of Mirrodin* design had Myr. Actually, it had small artifact creatures that happened to say "Myr" on the typeline. Since playtest stickers don't have art, I couldn't really be sure whether they were real Myr, or if it was just some sort of myrsquerade. It wasn't until later that our Myr gained some identity.

![](https://i.ormos.uk/07/87/0787fad0332576350ec7c5bd116feb6eafd5859d13d0f7ee2452c7a0bb2b8b53.jpg)

Fairly early in design, we needed more artifacts that would stick around and help enable the various "artifacts matter" cards and mechanics floating around. We also needed a bit more mana-fixing. Naturally, this is where we hit upon reprinting the five [mana-Myr](https://web.archive.org/web/20101227000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&text=+%5Bto%5D+%5Byour%5D+%5Bmana%5D+%5Bpool%5D&format=%5B%22Mirrodin+Block%22%5D&type=+%5B%22Creature%22%5D&subtype=+%5B%22Myr%22%5D&cmc=+%3d%5B2%5D)—except, of course, we didn't. Design needs to justify their existence by creating new cards, not by blindly reprinting entire cycles.

I proposed a cycle of Mocks (pronounced like "Mox")—simple two-mana artifacts that tap for a specific color of mana. These quickly became important glue holding our set together. Everybody was excited about the awesome game play this cycle enabled, until someone just had to ask: Why weren't we just using the Myr?

![](https://i.ormos.uk/7c/0e/7c0e022e68cc3fb79bfffb7e390b299841ba0be4db31135a082959fd044d54f1.jpg)

Obviously, they satisfied the same needs as the Mocks—which, of course, happens to be the same useful purpose the Myr served in the previous *Mirrodin* block, making them flavorful, relevant, and exceedingly cute. They're also still good at picking up an axe and hitting your opponent in the face.

### Still Haven't Found What We're Looking For

By now, the Mirran mechanical identity had been mostly hammered out—at the time, it was a Rosewaterian dreamscape of counter manipulation, zone changes, sacrifice-matters, and grinding resource conversion, but it was something development could work with. What was missing was a new keyword to lead the Mirran mechanical identity into battle.

**Fused:** This mechanic linked an artifact to a revealed card. You might wonder how this differs from imprint. It didn't. We decided we would repeat imprint, but that still left us needing something new.

**Rebel:** I don't remember what this keyword did; it came from an attempt to focus on war-like mechanics, rather than artifacts. We didn't know it at the time, but this was flavorfully anachronistic. In *Scars of Mirrodin*, the Mirrans aren't actually at war with Phyrexia yet! We deleted this mechanic with prophetic prejudice.

**Chain:** This mechanic was fun, interesting, and balanced, and will probably see print at some point. Unfortunately, it went on colored cards, and didn't interact with artifacts. Oops.

**Flurry, Fuelback, Multiply:** By now, we had decided that the important concept to aim for was "artifacts matter." We went through several keywords that triggered on every artifact, or had an effect that multiplied for every artifact you controlled or had played this turn. Most of them had the same flaw—they would have to be costed assuming your deck was mostly artifacts. While we wanted to reward you for playing artifacts, we didn't want players to feel they had to play a deck consisting solely of artifacts to reap reasonable rewards.

**Affinity:** Although we had initially spurned affinity, at this point we were running out of ideas. We decided that even this menace deserved a second chance. The team (and R&D) was pretty harshly divided over affinity. Some people felt affinity had a lot of interesting space to explore, and if done properly would be fun and exciting. However, many other members of R&D felt that affinity was far too risky—cost reduction is an inherently dangerous mechanic, and its PR firm hadn't done it any favors (one of the most lauded decks of all time was named after affinity) But what harm could come from repeating past mistakes?

I took affinity and walked through half a dozen iterations we could try; we picked to simple versions—"affinity for artifacts" (déjà vu!) and "affinity for creatures"—and sprinkled them throughout the set. It played well, but it didn't feel very "new." Having two variations was confusing; conversely, just having "affinity for creatures" wouldn't suit our needs. After iteration and deliberation, we determined that we would be unable to find a good balance between "new," "fun," "feels Mirran," and "doesn't break Standard in half," so we moved on.

![](https://i.ormos.uk/20/1e/201ee1c0739430727c71ac696fe5b93c3896266270e2130fb9ef3048d6cced49.jpg)

**Presence:** I've only mentioned half a dozen keywords so far, but dozens more populated our emails and design meetings. The cycle repeated itself over and over—review our design goals, brainstorm mechanics, select one or two to try, playtest, find out the mechanic was relatively fun, and then discover some reason to euthanize our latest experiment and try again. We were only a month or so away from handing the set off to development, and we still needed a new Mirran mechanic. Having ditched affinity like last season's fashion, we set out to brainstorm some more.

![](https://i.ormos.uk/53/2c/532c09eb35fd2475ce895cffe6570471ce9fc03bce5bc6a971b27d5e5bb88f9f.jpg)

With limited time to work, we immediately slotted in a standby mechanic that Mark Globus just had sitting around called "presence." Originally designed to count permanents, it was tweaked to care about artifacts, and design started creating theme decks.

> ASIDE: When you have a new mechanic you want to test, don't sticker up cards and play sealed or draft. Instead, build theme decks around the mechanic. Make up cards showcasing the mechanic as you go, and fill the deck out appropriately with cards from the latest set(s) or cards from the set you are designing. As you play, feel free to change cards on the fly as needed—not just for power level, but to make them more fun, more interesting, or try out a new variation of the mechanic. This method really distills a mechanic down to its core with only a couple hours of work; as a bonus, you often have a bunch of cards already designed when you decide to keep the mechanic.

Luckily for us, this story has a happy ending: metalcraft turned out to be easy to understand, tons of fun, and made artifacts matter the way we wanted. The eleventh-hour mechanic that required the least amount of deliberation turned out to be exactly what we needed.

![](https://i.ormos.uk/27/6b/276ba677db6d6e5448337827399a5ac85ac887b2431ea04a245f949b2ce120f8.jpg)

### Stars of Mirrodin

Mechanical identity was important, but we also had to make tons of awesome artifacts to showcase Mirrodin. In some ways, making individual cards should be easier than designing the mechanics and structure that supports your entire set; somehow, it never feels that way.

![](https://i.ormos.uk/f0/b4/f0b4d0e89dddc5f37d4d5f7230193c8b31d888330734900e88ad0bf74cae3337.jpg)

Although *Mirrodin*, being an artifact set, was allowed to have some number of quirky and awesome artifacts at uncommon, the majority of the marquee cards would end up at rare—so I'm going to spill some dirty secrets about rare design.

At first, a typical set doesn't actually have any rares in it. Since we start by working on the core mechanical identity of a set, and we want that identity to show up in Limited, we naturally start by designing commons and uncommons. Rares languish in the back, patiently waiting their turn, while we hammer away at themes and keywords. Over time, uncommons that are interesting but unfit for uncommon move up to rare; designers also slot in rares that come to mind as they brainstorm commons and uncommons.

Eventually, the set has a full complement of rares that are rarely fit to print. Two problems permeate the rare slots at this stage. These rares all tend to link into the mechanical identity of the set that we are so busy molding. This is fine for some rares—but we also want rares that are just awesome cards, distinct from the themes weaving their way through common and uncommon. More importantly, however, is how most of the rares at this point were generated from people thinking about commons and uncommons. These rares, frankly, tend to suck at being rare.

![](https://i.ormos.uk/42/6d/426dc804bea0f10d0bcd9dd5eb51217a2bd4d4e3f09cfde0b483321317aee552.jpg)

What typically happens at this point is the design team meets and reviews all the rares. By the end of this meeting, the file is usually decimated; we're lucky if half of the rares survive the bloodbath. This is followed by a round of hole filling—where team members specifically brainstorm rares and then discuss which cards to add to the file. A design file can go through three or four of these iterations before the rares begin to feel less like awkward designer gimmicks and more like something you'd be excited to find in your booster pack.

Given that this is before development even touches the file, getting a rare to go from design to print unscathed is a rare event. I'm proud to say *Scars of Mirrodin* may contain one of my favorite "brain-to-print" cards ever.

![](https://magic.wizards.com/sites/all/themes/wiz_mtg/img/interface/video-place-holder.png)

####  

[.](https://www.youtube.com/watch?v=feature112_wurm.swf)

 

### Phyrexia

Mirrodin is artifacts—that part was easy. (Clearly my definition of "easy" includes "infinite iterations" and "squeaking in under a deadline.")

But what is Phyrexia? To quote an email from Mark Rosewater—Phyrexia is toxic, viral, unrelenting, and adapting. We just needed to capture that flavor mechanically. No problem!

![](https://i.ormos.uk/2a/98/2a98d88aaf90f5f462999cb373f95848088599ff1ab3b66e5d536e9be2a054b3.jpg)

We knew going in that we would use poison, so our initial designs focused on that. I won't bore you with another twenty paragraphs iterating all the mechanical variations involving poison we tried—partly because many of the unused variations show up later in the block, and partly because Mark waited fourteen years for his thunder and I'm not about to steal it from him.

![Wurmcoil Engine](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Wurmcoil+Engine)

 

I don't remember which came first—infect or proliferate—but I do remember Mark dancing a little jig when he found two core mechanics for Phyrexia that interacted so well. Proliferate also interacting with charge counters? I think there were tears of joy.

Don't let my relative brevity trick you into thinking this process was any easier than finding metalcraft. We went through salvage, link, convert, delicious, \[CENSORED\], and \[CENSORED\], among others, before deciding that maybe infect and proliferate filled enough space for one set.

### Circling Back

I know it sounds like there's a lot of effort and awesome ideas that go to waste—such is the life of a **Magic** designer. For every ten cards you design, you're lucky if one sees print—and even luckier if it's still recognizable after development finesses it. For every keyword that sees print, dozens more are brainstormed, debated, and tested. As designers, it is our job to sift through all of this rubble, and find the gems worth printing. Ultimately, it is this endless iteration that lets us ensure every set, mechanic, keyword, and card is something you can be excited to find in your next **Magic** booster pack.