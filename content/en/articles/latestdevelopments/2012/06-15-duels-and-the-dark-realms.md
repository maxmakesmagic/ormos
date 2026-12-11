---
id: 68egd0eh
kind: article
lang: en
path: /en/articles/latestdevelopments/2012/06-15-duels-and-the-dark-realms
title: Duels and the Dark Realms
published: '2012-06-15'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: zac-hill-263da3f4
  name: Zac Hill
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    lang_detected: en
    capture_id: 721238
    url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    captured_at: '2022-06-28 21:03:31+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    lang_detected: en
    capture_id: 721238
    url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    captured_at: '2022-06-28 21:03:31+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    lang_detected: en
    capture_id: 721238
    url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    captured_at: '2022-06-28 21:03:31+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    lang_detected: en
    capture_id: 721238
    url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
    captured_at: '2022-06-28 21:03:31+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - q6wmqh26
  - wr9y1bxw
sources:
- document_id: 68egd0eh
  url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
  page_key: magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
  lang: en
  template: drupal
  captured_at: '2022-06-28 21:03:31+00'
  capture_id: 721238
  wayback_url: https://web.archive.org/web/20220628210331id_/https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
- document_id: q6wmqh26
  url: http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/199
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/199
  lang: en
  template: aspx
  captured_at: '2014-01-07 10:35:18+00'
  capture_id: 618522
  wayback_url: https://web.archive.org/web/20140107103518id_/http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/199
- document_id: wr9y1bxw
  url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-15
  page_key: magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-15
  lang: en
  template: drupal
  captured_at: '2022-10-06 17:19:44+00'
  capture_id: 721242
  wayback_url: https://web.archive.org/web/20221006171944id_/https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-15
- document_id: 62f2x1v4
  url: https://magic.wizards.com/en/articles/archive/duels-and-dark-realms-2014-02-13
  page_key: magic.wizards.com/en/articles/archive/duels-and-dark-realms-2014-02-13
  lang: en
  template: drupal
  captured_at: '2022-06-30 10:34:09+00'
  capture_id: 302707
  wayback_url: https://web.archive.org/web/20220630103409id_/https://magic.wizards.com/en/articles/archive/duels-and-dark-realms-2014-02-13
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: 68egd0eh
  capture_id: 721238
  url: https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
  wayback_url: https://web.archive.org/web/20220628210331id_/https://magic.wizards.com/en/articles/archive/latest-developments/duels-and-dark-realms-2012-06-12
  captured_at: '2022-06-28 21:03:31+00'
  template: drupal
  sha256: a6122730503121bbdb15b8beb8f7320b3331eb96355591fc36919d4503e9d6fc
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
What it is, y'all.

  

This article is something of a two-parter for a two-parter. Today, I want to talk about (a) the **Magic** card Liliana of the Dark Realms and (b) the Liliana deck for **Duels of the Planeswalkers 2013**. Next week, I want to talk more broadly about **Duels of the Planeswalkers 2013**, **Duels** in general, and how we develop both **Duels** and the sets (like ***Magic** 2013—*my first lead!) that tie in with it.

That's a lot of chatter.

First, though, I should probably talk about what on Earth **Duels of the Planeswalkers** is in the first place.

Get Over Here and Play a Video Game

![](https://i.ormos.uk/77/7c/777ca579f5e413118cb625228bafa8837b33f7b1990b7a4f0cb13b5c3770032b.jpg)

**Duels of the Planeswalkers** is a collaborative effort between Wizards of the Coast and the awesome folks at Stainless Games. It's basically our attempt at creating a kind of "arcade game" experience using **Magic** cards and decks. What does that mean? It's streamlined, fast-paced, sleek, and intuitive, and is easy to play in five-minute or five-hour bursts. You don't just have to take my word for it, though. The **Duels** series has been a perennial Top-10 product on XBox live, and *PCGamer* magazine recently declared it to be one of the "Top 100 Games of All Time" and ranked it #4 on its "15 best games for your laptop" list.

If I sound kind of gushy, that's 'cause I am. In general I don't play all that much "e-**Magic**"—one too many misclick rage-quits for this guy—but I've played through every second of **Duels**. I was on both Challenges and deck design teams for **Duels2010** and **Duels2012** and spent a lot of time working to integrate ***Magic** 2013* with **Duels2013** as a cohesive experience. So I more or less love this product, is what I am trying to say.

Anyway. The deal is it's sort of like a fighting game with **Magic** cards. You play through a campaign ladder battling your deck against a bunch of rival opponents, unlocking cards along the way. There are some mini-games and side quests you can opt into and eventually you can tackle massive boss fights and an über-difficult Revenge Mode.

![](https://i.ormos.uk/a1/60/a160b2f494dc604d24c86dbcd17d3e070ff17b54f5c3ad37f62cf3bc8a9f89c4.jpg)

*Screenshot of Duels of the Planeswalkers 2013 for Xbox 360*

This is just the PvE (player vs. environment) experience, of course. **Duels** also features robust PvP (player vs. player) game play, if you're into that sort of thing. You've got your standard one-on-one battle, naturally, where you can play and customize any of the decks from the ladder (now boasting an unprecedented number of unlocks) against your friends. But because multiplayer is, well, multiplayer, you can also loop your friends into Two-Headed Giant and Planechase, featuring all-new plane cards from *Planechase* (2012 Edition).

I am sure someone on a marketing team somewhere has put together a far more robust explanation, which you can check out [here](https://web.archive.org/web/20120615000000/http://archive.wizards.com/Magic/Digital/DuelsOfThePlaneswalkers.aspx) if you're into that sort of thing. It probably has sleek graphics and slick trailers and polished advertising copy. I'm just a dude who writes stuff and makes games. What I can tell you is that it's just an absolute steal. Forty hours of game play is a *really* conservative estimate, and you're not just grinding quests for gold to buy a hammer that entire time. You're playing **Magic**, the best game in the world.

A Villainess

So what does all this have to do with Liliana?

***Magic** 2013* features five Planeswalkers and five "generals," legendary creatures whose abilities lend themselves to certain themes. All of them get their own decks in **Duels2013**, making for ten playable decks at release. The idea is that the **Duels** decklists should reflect the abilities of each "general" and each Planeswalker card, tying the two together in a visceral, coherent way.

What that means is that even though the Planeswalker decks don't actually contain their respective Planeswalker cards—**Duels** unfortunately doesn't support this functionality yet—the cards should feel organically like they'd make perfect sense in their respective decks.

Okay. So this deck is something like a natural extension of Liliana—her *essential expression* in sixty-card form.

Let's take a look at Liliana, then.

![](https://i.ormos.uk/87/d6/87d619a5e606b1208bda2825ca0714d54a139af55bfa82a0c7b3258bfc9e89b8.jpg)  

When I [previewed my last Planeswalker](https://web.archive.org/web/20120615000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/190), [Tibalt, the Fiend-Blooded](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tibalt%2C+the+Fiend-Blooded), I took it piecemeal. For Liliana, I want to be a bit more big-picture:

Girl likes herself some [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s.

![](https://i.ormos.uk/77/b6/77b6daa73fa1b0bca1b8dfb6e19c66549269b57f16a99888d00298f023515f5f.jpg)

Liliana of the Dark Realms | Art by [D. Alexander Gregory](https://web.archive.org/web/20120615000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoileramp;method=visualamp;action=advancedamp;artist=+%5B%22D.+Alexander+Gregory%22%5D)

The ability to +1 and be up a card isn't shabby. In fact, the last time we saw that was on [Tezzeret, Agent of Bolas](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tezzeret%2C+Agent+of+Bolas)—and with him, you missed sometimes. Before that, the last four-mana 'walker who netted you a card was [*Jace*](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jace%2C+the+Mind+Sculptor).

Now, I'm not saying Land Granting for a [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) is Jace-level, because it's obviously not. What I will say is that if you are sitting there drawing an extra card every turn while fueling your big spells, it's going to be pretty hard to lose the game.

Your opponents, of course, aren't likely to twiddle their thumbs doing nothing while you gradually accumulate advantage. Fortunately, like Vanilla Ice, Lily here is perfectly willing to solve your problems. For the low, low cost of 3 loyalty, Ms. Vess is capable of killing almost any creature on the table. Don't get me wrong—if you want to do it immediately, she's not going to stick around real long. We can't all be winners all of the time. But if you can cast her into an empty board, maybe [using](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dismember)[cards](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Go+for+the+Throat)[like](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Black+Sun%27s+Zenith)[these](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Doom+Blade), she can take time out of her busy day to blunderbuss your opponents' biggest threats.

![](https://i.ormos.uk/04/4d/044dc23db78de36ca53ce5ed366dea712f01b998f70b57015ac498fdeb42880b.jpg)

[Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) | Art by [Mike Bierek](https://web.archive.org/web/20120615000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoileramp;method=visualamp;action=advancedamp;artist=+%5B%22Mike+Bierek%22%5D)

That's not even the whole story, though. At some point, you need to get around to actually ending the game. I know, I know, that's the boring part. But after you've fetched out a [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) or four and need to start doming your opponent 8 points at a time, Liliana here is ready and willing to help you out. And if that damage is Infect damage? So much the better!

But there are times when you need mana, and there are times when you need *mana*.

Sure, a few [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s will get you ahead. But what if you're not looking to cast, say, [Grave Titan](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grave+Titan)s. What if your plans aim a little... higher? [Eldrazi-level](https://web.archive.org/web/20120615000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoileramp;method=visualamp;action=advancedamp;subtype=+%5b%22Eldrazi%22%5d) higher. [Drain-Life-For-20+](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Drain+Life) higher. Yet-To-Be-Spoiled-Totally-Bananas-Expensive-Spell higher? Look, Liliana bargained with some demons, okay! She's got herself some *power*, and I don't mean power like low-level county clerks have power. I mean El Presidente, You-Can-Have-Whatever-You-Like style Go-Big-Or-Go-Home *power*. Every [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) taps for four? Lake of the Dead, no drawback? Break out the dice—you're going to need them.

Oh, and savvy readers will note that she doesn't just get *basic*[Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s.

Though I'm not sure how that could ever matter, really. There aren't any other kinds of [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) legal in Standard, and I can't see Snow coming back any time soon (it's currently pretty warm up here in lovely Renton, WA, and we're not exactly hankering to give ourselves the chills).

I'm just pointing that out for completeness' sake. Due diligence. Do it right or don't do it at all, etc., etc. I would be remiss if I didn't.

Paint It Black

So Liliana's deck, and her cards, should care a lot about [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s: getting them into play, using them effectively, and clearing out anything that might try to trump those plans.

Interesting, that.

Here's the list. I have no idea how many of these cards have been spoiled yet. So... if you know it, awesome! If you don't know it... speculate!

<section class="archive-deck" data-deck id="_zombie">
<h2>139310 Zombie</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (17)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBlister%5D+%5BBeetle%5D">Blister Beetle</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBloodhunter%5D+%5BBat%5D">Bloodhunter Bat</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFume%5D+%5BSpitter%5D">Fume Spitter</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLiliana%5D+%5BShade%5D">Liliana's Shade</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLiliana%5D+%5BSpecter%5D">Liliana's Specter</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRune-Scarred%5D+%5BDemon%5D">Rune-Scarred Demon</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVampire%5D+%5BNighthawk%5D">Vampire Nighthawk</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVeilborn%5D+%5BGhoul%5D">Veilborn Ghoul</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWarpath%5D+%5BGhoul%5D">Warpath Ghoul</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BXathrid%5D+%5BGorgon%5D">Xathrid Gorgon</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (6)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCorrupt%5D">Corrupt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInnocent%5D+%5BBlood%5D">Innocent Blood</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMire%5D+%5BToll%5D">Mire's Toll</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRise%5D+%5Bfrom%5D+%5Bthe%5D+%5BGrave%5D">Rise from the Grave</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSign%5D+%5Bin%5D+%5BBlood%5D">Sign in Blood</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (7)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLast%5D+%5BKiss%5D">Last Kiss</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMurder%5D">Murder</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPublic%5D+%5BExecution%5D">Public Execution</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTendrils%5D+%5Bof%5D+%5BCorruption%5D">Tendrils of Corruption</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJet%5D+%5BMedallion%5D">Jet Medallion</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCrippling%5D+%5BBlight%5D">Crippling Blight</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUnderworld%5D+%5BDreams%5D">Underworld Dreams</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (25)</h4>
<ul>
<li data-quantity="25"><span class="archive-deck-quantity">25</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Some of those numbers look off? See any glaring omissions? Well, that's because what I *haven't* spoiled are the *thirty* unlocks you can earn over the course of playing games. So it's fair to say the deck can get quite a bit more powerful. I'm looking at a few different Demons, six or seven ways to kill things dead, and a *really* sweet piece of [rk post](https://web.archive.org/web/20120615000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoileramp;method=visualamp;action=advancedamp;artist=+%5b%22rk+post%22%5d) artwork, just to name a few. But I'm not one to give away *all* my secrets, so as to exactly what all those unlocks are? I s'pose you'll have to find out...

Anyway, this is a mana-hungry, power-hungry, classically inclined mono-black midrange deck. The plan is simple: get about a billion [Swamp](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s in play and tap out to cast spells until your opponent dies. You've got a lot of ways to kill stuff, a fair amount of direct damage, some Fatty Boom Boom monsters, and some solid recursive card advantage. Were Lily herself a part of Duels, she'd fit right in (give my [Vampire Nighthawk](https://web.archive.org/web/20120615000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vampire+Nighthawk) +7/+7...).

As just a heads-up, you can expect something similar from the other Planeswalker decks in **Duels2013**. I'm going to talk more next week about how we go about designing these decks, but the idea is to create a fun, diverse play experience that captures the feel of **Magic**'s characters and color pie. The power level should be around that of an Intro Pack. We're not putting Delver and Wolf Run Ramp in here, because that's not the point. But we do want to capture the strategic definition that's a huge part of what makes **Magic** fun.

As to how we did that for **Duels2013** specifically?

Well, stay tuned for next week. :)

Zac ([@zdch](https://twitter.com/#!/zdch))

* * *

  

![](https://i.ormos.uk/d1/0e/d10ed9864085fe8c7a490a03738bb22ec464663708d1e5368fdc74be705e9755.jpg)[![](https://i.ormos.uk/d0/4f/d04f04e451637360d8afc1d5bcebbb90a71e40d5c78b31a3098a4cdbf65afab6.png)](http://store.steampowered.com/app/97330)