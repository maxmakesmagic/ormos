---
id: kn8xjpm7
kind: article
lang: en
path: /en/articles/theplaysthething/2005/11-23-mulligans-part-2-2
title: Mulligans, Part 2
published: '2005-11-23'
column_slug: theplaysthething
column: The Play's the Thing
authors:
- slug: zvimowshowitz
  name: Zvi Mowshowitz
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
    lang_detected: en
    capture_id: 1080164
    url: https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
    captured_at: '2022-08-11 02:00:40+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
    lang_detected: en
    capture_id: 1080164
    url: https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
    captured_at: '2022-08-11 02:00:40+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
    lang_detected: en
    capture_id: 1080164
    url: https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
    captured_at: '2022-08-11 02:00:40+00'
    rule: drupal.div_author
sources:
- document_id: kn8xjpm7
  url: https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
  page_key: magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
  lang: en
  template: drupal
  captured_at: '2022-08-11 02:00:40+00'
  capture_id: 1080164
  wayback_url: https://web.archive.org/web/20220811020040id_/https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: kn8xjpm7
  capture_id: 1080164
  url: https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
  wayback_url: https://web.archive.org/web/20220811020040id_/https://magic.wizards.com/en/articles/archive/mulligans-part-2-2005-11-23
  captured_at: '2022-08-11 02:00:40+00'
  template: drupal
  sha256: def088bfb580efc31f31ee0bc366f64f267933b22c4eba667dfb990e20545095
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 3
---
As many readers noted, [last week](https://web.archive.org/web/20051123000000/https://magic.wizards.com/en/articles/archive/mulligans-new-beginning-2005-11-16) I didn't exactly spell out the new changes for the column. The main reason for the delay (as many of you guessed) was that we wanted to start making some of the changes and be able to get your reaction before we explained the big picture plan. What Scott and I have decided to do is to expand the column's scope to include anything and everything that you deal with when you sit down to play a game of **Magic**. That means I'll be able to more specifically cover a much wider variety of topics, such as fundamentals and theory, in addition to the scenario-based articles I've done earlier in this series. Often examples and reveal text will be an integral part of my approach but the format will loosen to allow me to adjust and choose the right approach for each week's topic.

For last week's article in particular I felt that it was worthwhile to take a week to establish the foundations of the mulligan decision and explain the terminology I use when dealing with mulligans before going on to examples and to more advanced questions. I always intended to follow up last week's article with one that includes example hands. It also gives me a chance to show off [the sample hand generator](https://web.archive.org/web/20051123000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/294), a great new tool for getting a feel for decks you're not familiar with and for thinking about mulligans as well. (If you somehow haven't read Doug's article on the sample hand generator yet, [go do it](https://web.archive.org/web/20051123000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/294)!)

### The Hand Generator

Theory is great but the only way to get a good feel for a deck is to play it. The first step in getting that feel is to look at sample starting hands. Those hands will give you a good feel for what types of hands you can expect to draw if you play the deck. The sample hand generator lets you do that for any decklist on the entire **magicthegathering.com** website. One particularly fun deck to take sample draws from is Pikula's Legacy deck from [Grand Prix Philadelphia](https://web.archive.org/web/20051123000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgevent/gpphi05/welcome):

<section class="archive-deck" data-deck id="chris_pikula_-_rogue_deadguy_ale_a_homebrew">
<h2>Chris Pikula - Rogue Deadguy Ale: A Homebrew</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (11)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDark%5D+%5BConfidant%5D">Dark Confidant</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHypnotic%5D+%5BSpecter%5D">Hypnotic Specter</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNantuko%5D+%5BShade%5D">Nantuko Shade</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (18)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGerrard%5D+%5BVerdict%5D">Gerrard's Verdict</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDuress%5D">Duress</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHymn%5D+%5Bto%5D+%5BTourach%5D">Hymn to Tourach</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVindicate%5D">Vindicate</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSinkhole%5D">Sinkhole</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDark%5D+%5BRitual%5D">Dark Ritual</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCursed%5D+%5BScroll%5D">Cursed Scroll</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEngineered%5D+%5BPlague%5D">Engineered Plague</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (23)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWasteland%5D">Wasteland</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBloodstained%5D+%5BMire%5D">Bloodstained Mire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTainted%5D+%5BField%5D">Tainted Field</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScrubland%5D">Scrubland</a></li>
<li data-quantity="10"><span class="archive-deck-quantity">10</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (15)</h3>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEngineered%5D+%5BPlague%5D">Engineered Plague</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWithered%5D+%5BWretch%5D">Withered Wretch</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDarkblast%5D">Darkblast</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwords%5D+%5Bto%5D+%5BPlowshares%5D">Swords to Plowshares</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPithing%5D+%5BNeedle%5D">Pithing Needle</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPhyrexian%5D+%5BNegator%5D">Phyrexian Negator</a></li>
</ul>
</div>
</div>
</div>
</section>

![](https://i.ormos.uk/99/41/99414774641d7618e8d0f0343216523f89021c5d1a9ad48a46463bfa2cb2e58c.jpg)

Click on the icon in the upper right hand corner of the decklist to open the sample hand generator and click new hand a bunch of times to take some test draws. Right away it becomes evident that the deck has a lot of things to do in the first few turns and that many of them have a good chance of disrupting its opponent's draw. No cards in the deck cost more than three mana and almost all of them have an impact on the game right away. It is rare for a draw from this deck not to play a strong first few turns and even later in the game you still often get what I refer to as the 'good stuff' feeling. Black isn't played much in Legacy but this deck gets to combine all of black's strongest legal cards except for [Cabal Therapy](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cabal+Therapy).

Let's look at a few sample hands from this deck. One of the biggest advantages of using Pikula's deck here is that there is no complex plan involved. Your plan is to mix good removal, discard and creatures. It's not trivial to play correctly but all the cards speak for themselves, which makes it perfect for this kind of mulligan discussion. For now, assume you're playing against an unknown opponent:

![](https://i.ormos.uk/a9/de/a9de7e27554fa5b00c46e1aed876653964d3e1d46a6186910a7e826cbf4f5713.jpg)  
*[Nantuko Shade](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nantuko+Shade), [Nantuko Shade](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nantuko+Shade), [Dark Confidant](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Confidant), [Sinkhole](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sinkhole), [Tainted Field](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tainted+Field), [Scrubland](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scrubland), Swamp*

Would you keep this hand?

A good mix of land and spells, good things to do on turns two, three and four. This hand is a keeper.

![](https://i.ormos.uk/c1/1f/c11fad062e51548375053fef12b30410cd337fa797f109fdea4893f7753c35df.jpg)  
*[Engineered Plague](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Engineered+Plague), [Duress](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress), [Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual), [Hymn to Tourach](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hymn+to+Tourach), [Vindicate](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vindicate), [Wasteland](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wasteland), [Wasteland](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wasteland)*

Would you keep this hand?

If you had a Swamp you would have a strong hand but you won't be casting any spells if one doesn't show up. Even if playing [Wasteland](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wasteland)s will postpone the disaster, you can't take that risk. I would mulligan this one.

![](https://i.ormos.uk/e3/78/e37885808b1649fcbf670960d0c24caa8bcdfd7064d702e3924dc1b9234f5daa.jpg)  
*[Scrubland](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scrubland), [Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual), [Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual), [Dark Confidant](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Confidant), [Dark Confidant](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Confidant), [Nantuko Shade](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nantuko+Shade), [Duress](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress)*

How about this one?

You only have one land, but you have plenty of mana. Your plan is to open [Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual), [Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual), [Duress](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress), [Dark Confidant](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Confidant) and [Dark Confidant](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Confidant). That gives you three cards every turn and four points of pressure along with the disruption from [Duress](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress). Even without a second land this is an excellent hand. I would definitely keep it.

![](https://i.ormos.uk/22/ab/22abe1f233c332a2a03f4e0704bef9af8a0182c3b86d325a63495ba307136636.jpg)  
*Swamp, [Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual), [Hypnotic Specter](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hypnotic+Specter), [Hymn to Tourach](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hymn+to+Tourach), [Hymn to Tourach](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hymn+to+Tourach), [Cursed Scroll](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cursed+Scroll), [Gerrard's Verdict](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gerrard%27s+Verdict)*

Would you keep this hand?

![](https://i.ormos.uk/b4/c0/b4c068c298f1eb0fd33997a1326a6ca1a7b432c613efbdc769186157f3a69939.gif)*Bringing dread to opponents since 1993*[Dark Ritual](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dark+Ritual) and [Hypnotic Specter](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hypnotic+Specter) is the most famous turn one play in **Magic** that doesn't involve Vintage cards. You've put your opponent to the test: If they don't have a solution on the spot you're going to start taking cards out of their hand at random. You could take out their land drops or the removal spell they were planning to use to deal with the Specter – few things are more nerve wracking than having to prey that they don't nail your [Wrath of God](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wrath+of+God) or lands long enough to get four mana onto the table. Even if they do stabilize later, they're often down multiple cards. This is the first turn you want, and a second turn [Hymn to Tourach](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hymn+to+Tourach) is a great follow up. The problem with this hand is that you don't have a second land. If your opponent has one of the more common solutions to this problem like [Swords to Plowshares](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swords+to+Plowshares), [Lightning Bolt](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt) or [Force of Will](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Force+of+Will) then you're going to be deep in a hole without a quick second land. In my mind you still have to gamble. You can win games with first turn [Hypnotic Specter](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hypnotic+Specter) even if you have to wait for your second land and it's rather hard to lose with this hand if you draw a Swamp.

After writing that, I drew the top two cards with the 'Draw a Card' button: Two Swamps. The hand is now a monster, clearing the opponent's entire hand and then mopping up the ground with [Cursed Scroll](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cursed+Scroll). I feel good, because I know I made a good decision.

That's how a lot of people think about their mulligan decisions, especially when they throw the hand back. Looking at the top cards, they either smile and applaud their good sense or agonize that they should have kept. People differ on this, but my opinion is that when most people do this, they learn the wrong lessons. The decision to keep or not keep an opening hand is made without looking at the top of your library. You're making a decision based on probability. If you kept a hand with no lands in it and drew four off of the top that wouldn't make your decision right. If you kept a hand with four spells and never drew another spell for the rest of the game that wouldn't make your decision wrong. That's why I have a hard and fast rule I believe everyone should follow:

Never look.

If you decide to take a mulligan, resist the temptation to find out what would have happened. Shuffle the top of your library away and never look back. That lets you analyze and learn from your decision later without being distracted by what was on top of your library. I've known players who end up keeping or throwing away hands because of what was on top of their libraries after previous mulligans; some of them didn't realize that was why they were doing it, but even when it is unconscious it is hard not to let such things get to you. Almost no one looks when they throw back an automatic mulligan; when you throw back one that was a difficult decision resist the temptation. Do make a mental note of what your hand was, and do talk it over with your friends (and when he's friendly, your opponent) after the match. Analyzing your decisions objectively is the best way to get better.

Now how about this hand, from a *Ravnica* draft:

![](https://i.ormos.uk/f7/a1/f7a1bb95c49119eb1afb40574cab2ec7892fa233072e0bdc3ed899ebc55bbdb6.jpg)  
*Forest, Forest, [Civic Wayfinder](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Civic+Wayfinder), [Gaze of the Gorgon](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gaze+of+the+Gorgon), [Golgari Brownscale](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Golgari+Brownscale), [Golgari Rotwurm](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Golgari+Rotwurm), [Strands of Undeath](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Strands+of+Undeath)*

  

Here's how I go about thinking about a hand like this. This is a hand with one missing piece. If I draw any third land then I will be able to get the mana I need to cast [Civic Wayfinder](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Civic+Wayfinder) and go get a Swamp. That buys me two more turns in which to draw the fifth mana to cast [Golgari Rotwurm](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Golgari+Rotwurm). Even if you miss you still have four mana and both colors. The risk is that you miss that third land drop and as a result are unable to cast any spells at all, but the upside is a wonderful hand. This is when I ask myself the question: Am I playing first or drawing first?

### Playing First versus Drawing First

![](https://i.ormos.uk/c7/5a/c75af9c4fbfd6017608fc652112df4a107bc94d10ff5027ec2903d3e18b253dc.jpg)

On the first turn the player playing first does not draw a card. That makes his chance to draw any given card off the top of his library in time for a future turn much lower than if he was drawing first. Far too many people fail to take this difference into account when deciding whether to mulligan missing piece hands. It wouldn't be fair to say that a player drawing first has an extra third of a land but that statement is closer to the truth than most players realize when deciding whether to mulligan.

In this case, suppose your deck has seventeen lands out of forty cards. The chance of a player drawing first getting his third land on schedule is 1-(18/33)(17/32)(16/31) or 85%, which is a trivial risk compared to the dangers of going to six cards.[\*](#footnote) However, a player going first in this situation only has two cards to find a land: His chance of finding it is therefore 1-(18/33)(17/32) or 71%, with an 85% chance of having that land by turn four. There's a huge difference between 71% and 85%. While I would keep the hand in both cases, I would be far less nervous drawing first. Drawing first I could keep a far worse hand so long as I had two lands and a [Civic Wayfinder](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Civic+Wayfinder). If I was playing first my standards would go up considerably.

Most of the time players choose to play first because they think only about the rosy scenario where both players have a good mix of land and spells. In those situations you generally want to play first rather than draw first and the majority of games fall under that category. However, if either player runs into trouble then drawing first becomes an advantage. If you told me in advance that either player was going to mulligan I would draw first in every limited format, although there are constructed formats with decks that mulligan well enough that I would still play first.

An offshoot of this is the conclusion that you should strongly consider drawing first when one side or the other must get lucky to win, especially when that luck is unlikely to be based on raw speed. If you feel that many of your wins come from mana screw consider trying to amplify that effect; if you feel that many of your losses come from it, try to minimize the risk. I could continue on this topic but that will have to wait for another article. The important thing to remember is to consider how many cards you'll see before you need to find something on top of your deck rather than thinking about the number of turns.

To avoid requiring knowledge of any particular constructed deck (another article sometime) the remaining sample hands are all from limited decks. In all cases, the reveal text is what goes through my head.

You are playing Geoffrey Siron's deck from the top eight of [Pro Tour: London](/en/articles/event-coverage/undated/siron-sweeps-to-victory-2).

<section class="archive-deck" data-deck id="geoffrey_siron">
<h2>Geoffrey Siron</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (16)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrothers%5D+%5BYamazaki%5D">Brothers Yamazaki</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRonin%5D+%5BHoundmaster%5D">Ronin Houndmaster</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMoonlit%5D+%5BStrider%5D">Moonlit Strider</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhost-Lit%5D+%5BRaider%5D">Ghost-Lit Raider</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKami%5D+%5Bof%5D+%5BFire%5D+%5BRoar%5D">Kami of Fire's Roar</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBlademane%5D+%5BBaku%5D">Blademane Baku</a></li>
<li data-quantity="3"><span class="archive-deck-quantity">3</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFrostling%5D">Frostling</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCunning%5D+%5BBandit%5D">Cunning Bandit</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSokenzan%5D+%5BSpellblade%5D">Sokenzan Spellblade</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEmber-Fist%5D+%5BZubera%5D">Ember-Fist Zubera</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOgre%5D+%5BRecluse%5D">Ogre Recluse</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAkki%5D+%5BUnderling%5D">Akki Underling</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUndying%5D+%5BFlames%5D">Undying Flames</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BYamabushi%5D+%5BFlame%5D">Yamabushi's Flame</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBarrel%5D+%5BDown%5D+%5BSokenzan%5D">Barrel Down Sokenzan</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHonden%5D+%5Bof%5D+%5BCleansing%5D+%5BFire%5D">Honden of Cleansing Fire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHonden%5D+%5Bof%5D+%5BInfinite%5D+%5BRage%5D">Honden of Infinite Rage</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCaptive%5D+%5BFlame%5D">Captive Flame</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="13"><span class="archive-deck-quantity">13</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (22)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRagged%5D+%5BVeins%5D">Ragged Veins</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFrost%5D+%5BOgre%5D">Frost Ogre</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShinen%5D+%5Bof%5D+%5BFlight%5D+%5BWings%5D">Shinen of Flight's Wings</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOrochi%5D+%5BLeafcaller%5D">Orochi Leafcaller</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKami%5D+%5Bof%5D+%5BTattered%5D+%5BShoji%5D">Kami of Tattered Shoji</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlames%5D+%5Bof%5D+%5Bthe%5D+%5BBlood%5D+%5BHand%5D">Flames of the Blood Hand</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIre%5D+%5Bof%5D+%5BKaminari%5D">Ire of Kaminari</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPath%5D+%5Bof%5D+%5BAnger%5D+%5BFlame%5D">Path of Anger's Flame</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSowing%5D+%5BSalt%5D">Sowing Salt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMinamo%5D+%5BScrollkeeper%5D">Minamo Scrollkeeper</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShinka%5D+%5BGatekeeper%5D">Shinka Gatekeeper</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCallous%5D+%5BDeceiver%5D">Callous Deceiver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUncontrollable%5D+%5BAnger%5D">Uncontrollable Anger</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSokenzan%5D+%5BRenegade%5D">Sokenzan Renegade</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStream%5D+%5Bof%5D+%5BConsciousness%5D">Stream of Consciousness</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDescendant%5D+%5Bof%5D+%5BKiyomaro%5D">Descendant of Kiyomaro</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDescendant%5D+%5Bof%5D+%5BSoramaro%5D">Descendant of Soramaro</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInner%5D+%5BFire%5D">Inner Fire</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAkki%5D+%5BUnderminer%5D">Akki Underminer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUnearthly%5D+%5BBlizzard%5D">Unearthly Blizzard</a></li>
</ul>
</div>
</div>
</div>
</section>

 

![](https://i.ormos.uk/95/de/95deeb9dfbf712dd6e630a832d9da29918f5085d6036c3a7118b8730e561f10e.jpg)  
[Akki Underling](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Akki+Underling), [Frostling](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Frostling), [Sokenzan Spellblade](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sokenzan+Spellblade), [Undying Flames](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Undying+Flames), Plains, Plains, [Captive Flame](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Captive+Flame)

Would you keep this hand?

If I don't draw a Mountain quickly, I'm dead. Even if I do, the hand is nothing special. Going first, you've already missed out on playing the turn one [Frostling](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Frostling) and I only have a one in three shot at that. Even if I do peel the Mountain off the top I'm not that happy. I can't keep this hand.

Now let's move into the modern era: This is using Scott Wills' draft deck from [his last Limited Information column](/en/articles/limitedinformation/2005/11-15-attack-of-the-flying-wurms).

<section class="archive-deck" data-deck id="limited_information">
<h2>Limited Information</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (11)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BElves%5D+%5Bof%5D+%5BDeep%5D+%5BShadow%5D">Elves of Deep Shadow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRoofstalker%5D+%5BWight%5D">Roofstalker Wight</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTransluminant%5D">Transluminant</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStinkweed%5D+%5BImp%5D">Stinkweed Imp</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShambling%5D+%5BShell%5D">Shambling Shell</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCentaur%5D+%5BSafeguard%5D">Centaur Safeguard</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNullmage%5D+%5BShepherd%5D">Nullmage Shepherd</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGolgari%5D+%5BRotwurm%5D">Golgari Rotwurm</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGleancrawler%5D">Gleancrawler</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSiege%5D+%5BWurm%5D">Siege Wurm</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFarseek%5D">Farseek</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBrainspoil%5D">Brainspoil</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLast%5D+%5BGasp%5D">Last Gasp</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShred%5D+%5BMemory%5D">Shred Memory</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSeeds%5D+%5Bof%5D+%5BStrength%5D">Seeds of Strength</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGaze%5D+%5Bof%5D+%5Bthe%5D+%5BGorgon%5D">Gaze of the Gorgon</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTerrarion%5D">Terrarion</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSelesnya%5D+%5BSignet%5D">Selesnya Signet</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BClinging%5D+%5BDarkness%5D">Clinging Darkness</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BStrands%5D+%5Bof%5D+%5BUndeath%5D">Strands of Undeath</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPollenbright%5D+%5BWings%5D">Pollenbright Wings</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (16)</h4>
<ul>
<li data-quantity="5"><span class="archive-deck-quantity">5</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDimir%5D+%5BAqueduct%5D">Dimir Aqueduct</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGolgari%5D+%5BRot%5D+%5BFarm%5D">Golgari Rot Farm</a></li>
<li data-quantity="6"><span class="archive-deck-quantity">6</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSvogthos,%5D+%5Bthe%5D+%5BRestless%5D+%5BTomb%5D">Svogthos, the Restless Tomb</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

 

![](https://i.ormos.uk/0d/3d/0d3d279efd813fae533d4e33686a8cbd14623a59439c55d892fc61a71ffd9869.jpg)  
*Forest, Forest, Forest, [Selesnya Signet](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Selesnya+Signet), [Seeds of Strength](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seeds+of+Strength), [Gaze of the Gorgon](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gaze+of+the+Gorgon), [Golgari Rotwurm](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Golgari+Rotwurm)*

Would you keep this hand?

Four mana sources isn't bad, the problem is that this is two tricks and a creature I can't cast without drawing a black source. I have a decent number of those and if I draw any creature I can cast then the hand becomes good. This should work out fine, I can keep it.

![](https://i.ormos.uk/ec/9d/ec9d35b257ffac418c0a6c0c6cee87a728325803f318e8f27e8ba90e62039a8a.jpg)  
*[Siege Wurm](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Siege+Wurm), Swamp, [Golgari Signet](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Golgari+Signet), [Pollenbright Wings](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pollenbright+Wings), Forest, Plains, [Gaze of the Gorgon](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gaze+of+the+Gorgon)*

Would you keep this hand?

That's a great long term hand but its short term is non-existent aside from a second turn Signet. It's hard for the hand not to either let me cast [Siege Wurm](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Siege+Wurm) or give me other creatures worth casting and I have all three colors of mana. However, this is the second out of three test draws (the other one wasn't interesting) with this same problem. Is this deck creature light? Looking back at the article, it is clear that it is. Given that I'm running eleven creatures, two of which are [Elves of Deep Shadow](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Elves+of+Deep+Shadow) and two of which cost six and seven mana respectively I certainly can't be complaining about a draw like this one. It's an important point: the better you know your deck, the better you know what expectations are reasonable. For other decks this hand *might* be a mulligan, but for this deck it's going to be a pretty typical hand.

That expectation game is crucial. You need to know what you have a 'right to expect' out of your deck. If your expectations are too high, you'll end up throwing a ton of hands back. There are decks where aggressive mulligans are part of their strategy – for example, there was a deck based around [Hermit Druid](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hermit+Druid) that would throw away any hand that couldn't put one on the table by turn two. In the extreme, there was a deck I built during the brief time [Yawgmoth's Bargain](https://web.archive.org/web/20051123000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yawgmoth%27s+Bargain) was legal that would mulligan any hand that couldn't outright kill the opponent on turn one. Generally these decks don't care about a mulligan that much because they don't plan to be around long enough for the missing card to matter: They either do their thing or they don't. If they don't pull it off they lose, if they do pull it off they tend to win. Most decks don't work that way, and you'll need to adjust your mulligans accordingly. It's just one more reason that, even though many players take them for granted, how well you make your mulligan decisions will make a significant difference in your results.

### Real World Roundup

These hands were all generated using the random hand generator. In a future article I hope to do another set of examples but this time to draw those examples from real opening hands. Include all the information you consider relevant to the decision. For each I use I'll show what I would weigh in making the decision.

 \* There are thirty-three cards in the deck, fifteen of which are lands. Therefore your chance of drawing a nonland card next is eighteen cards out of thirty-three. Your chances of drawing a nonland card given your first card was also not a land is seventeen out of thirty-two and so on. Drawing a land is the same as failing to draw three nonlands. This is the way to calculate the chance of drawing any given type of card in a given number of card draws, although of course during games an approximation needs to be used.