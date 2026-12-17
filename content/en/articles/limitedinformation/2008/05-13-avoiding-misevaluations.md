---
id: a06tvknb
kind: article
lang: en
path: /en/articles/limitedinformation/2008/05-13-avoiding-misevaluations
title: Avoiding Misevaluations
published: '2008-05-13'
column_slug: limitedinformation
column: Limited Information
authors:
- slug: stevesadin
  name: Steve Sadin
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    lang_detected: en
    capture_id: 746196
    url: https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    captured_at: '2022-01-29 08:17:10+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    lang_detected: en
    capture_id: 746196
    url: https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    captured_at: '2022-01-29 08:17:10+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    lang_detected: en
    capture_id: 746196
    url: https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    captured_at: '2022-01-29 08:17:10+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    lang_detected: en
    capture_id: 746196
    url: https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
    captured_at: '2022-01-29 08:17:10+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
  duplicate_sources:
  - dgk72hcy
  - me1cqnfm
sources:
- document_id: a06tvknb
  url: https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
  page_key: magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
  lang: en
  template: drupal
  captured_at: '2022-01-29 08:17:10+00'
  capture_id: 746196
  wayback_url: https://web.archive.org/web/20220129081710id_/https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
- document_id: dgk72hcy
  url: http://www.wizards.com/default.asp?x=mtgcom/daily/ss6&=RSS-MTGCOM
  page_key: wizards.com/default.asp?=RSS-MTGCOM&x=mtgcom/daily/ss6
  lang: en
  template: classic_asp
  captured_at: '2008-05-16 10:14:44+00'
  capture_id: 1261827
  wayback_url: https://web.archive.org/web/20080516101444id_/http://www.wizards.com/default.asp?x=mtgcom/daily/ss6&=RSS-MTGCOM
- document_id: me1cqnfm
  url: http://www.wizards.com/default.asp?x=mtgcom/daily/ss6,0
  page_key: wizards.com/default.asp?x=mtgcom/daily/ss6
  lang: en
  template: classic_asp
  captured_at: '2008-05-17 06:59:50+00'
  capture_id: 1999488
  wayback_url: https://web.archive.org/web/20080517065950id_/http://www.wizards.com/default.asp?x=mtgcom/daily/ss6,0
- document_id: me1cqnfm
  url: https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/daily/ss6&print=true
  page_key: wizards.com/magic/magazine/article.aspx?x=mtgcom/daily/ss6
  lang: en
  template: aspx
  captured_at: '2009-06-03 20:11:12+00'
  capture_id: 257078
  wayback_url: https://web.archive.org/web/20090603201112id_/https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/daily/ss6&print=true
source_selection: Kept this article's selected capture and recorded the matching captures.
archive_source:
  document_id: a06tvknb
  capture_id: 746196
  url: https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
  wayback_url: https://web.archive.org/web/20220129081710id_/https://magic.wizards.com/en/articles/archive/limited-information/avoiding-misevaluations-2008-05-13
  captured_at: '2022-01-29 08:17:10+00'
  template: drupal
  sha256: c91d5dc17c471a9f63e7670b10b06138a9748367ad09694a13266c99108339ef
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 8
---
One of the most important parts of Limited **Magic** is navigating your way around the combat phase. There are a lot of nuances that can come up during a combat, most of which either take place during attack and blocking or in anticipation of attacking and blocking. Persist and wither shake up normal attacking and blocking calculations considerably, but it shouldn't be too hard to take these changes into account as long as you frame them properly.

I'm not going to get too deep into general attacking and blocking theory in this article, though you should expect to hear more from me on the topic as I think it is one of the most interesting and important parts of **Magic**. For those of you who are interested in learning more about blocking and trading, I would strongly recommend that you check out [this excellent article](https://web.archive.org/web/20080513000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/academy/5) by Ted Knutson. 

### Rock-Paper-Scissors

There is a bit of a Rock-Paper-Scissors dynamic that takes place between creatures that don't have persist or wither, creatures with wither, and creatures with persist.

<table><tbody><tr><td><div><div><img alt="Grizzly Bears" src="https://i.ormos.uk/41/c0/41c056cd9e3ef1f9f3f865e73520468c9546df0e1eab5fe8aae65a856a7b4d1b.jpg"></div></div></td><td><div><div><img alt="Sickle Ripper" src="http://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Sickle+Ripper"></div></div></td><td><div><div><img alt="Safehold Elite" src="http://gatherer.wizards.com/Handlers/Image.ashx?type=card&amp;name=Safehold+Elite"></div></div></td></tr></tbody></table>

If you have a [Grizzly Bears](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grizzly+Bears), and your opponent has a [Grizzly Bears](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grizzly+Bears), you will generally both feel completely fine about a trade. However, if you have a [Grizzly Bears](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grizzly+Bears) and your opponent has a [Sickle Ripper](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sickle+Ripper), you will get a little bit of an advantage if they trade. If you have a [Grizzly Bears](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grizzly+Bears) and your opponent has a [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite) and they trade, your opponent will get a sizable advantage out of the deal as they still have a card to show for the exchange. If you have a [Sickle Ripper](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sickle+Ripper) and your opponent has a [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite), you will generally be very happy with that exchange, as the [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite)'s persist trigger won't go off because it died with -1/-1 counters on it.

### Persistence Pays Off

Persist is actually fairly easy to take into account when evaluating potential plays. If a creature with persist dies, its controller gets something very tangible back. While we haven't dealt with persist before *Shadowmoor*, we have dealt with plenty of creatures that have game-altering "leaves play" effects.

Cards like [Mogg War Marshal](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mogg+War+Marshal), [Mudbutton Torchrunner](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mudbutton+Torchrunner), [Dripping-Tongue Zubera](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dripping-Tongue+Zubera), [Scuttling Death](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scuttling+Death), etc. all had the potential to have very significant game altering leave play effects. These creatures had game-altering affects not so much in the sense of being overly powerful, but in the sense that they would force players to adjust their normal play and valuations of creatures considerably in order to properly take into account their "leaves play" effects. 

![Scuttling Death](https://i.ormos.uk/c3/1b/c31b35a4e11885c2cd8037e9e778ad147fe16deb23cbd26798dc7240ad76d8ad.jpg)

Playing against soulshift back in Kamigawa block was actually considerably more difficult than playing against persist. Sure, it's normally awesome to trade your 2/2 with a 4/2, but if that 4/2 is a [Scuttling Death](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scuttling+Death) that is going to [Raise Dead](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Raise+Dead) a significant Spirit creature on its way out, that trade suddenly might become a lot less appealing, especially if that Spirit has soulshift too! When calculating how to deal with soulshift, you wanted to time your trades in such a way that your opponent would get their creatures back either at a time when their mana was particularly tight, or once the returned creature would have a minimal impact on the board.

That is not to say that persist is boring in any way, or easy to play with or around. In fact, minimizing the effectiveness of persist is one of the more important skills necessary for success in *Shadowmoor* Limited.

If you have a persist creature without any -1-1 counters on it, you are probably going to be looking to trade it for another non-wither creature as quickly as possible, as you won't be giving up much board position to do so.

By the same token, but from the other side, one of the keys to dealing with persist is figuring out when to be patient. Now, I know this might sound a bit obvious, but the answer to when you can be patient is "whenever you can afford to be." 

For example, if you have a number of 2/1s (without wither) in your deck, and a 2/2 in play, you should be very hesitant to trade your 2/2 with a [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite). 

### Wither? I Hardly Even Know Her!

While persist presents a lot questions that we have pretty reasonable points of reference to consider, wither presents some new, completely unexplored questions. By their very nature, wither creatures allow for more semi-bluffs than I can even begin to imagine.

![Sootwalkers](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sootwalkers)

Normally, if a player attacks with a 2/1 into your 3/3 it would make sense to block so long as you don't believe that there is some sort of devastating trick, such as a [Hunting Triad](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hunting+Triad) to reinforce their attacker, waiting in the wings. However, if there is a [Sickle Ripper](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sickle+Ripper) attacking you and you have only a [Sootwalkers](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sootwalkers) on defense, you are probably going to want to think twice before blocking. If your opponent is making this attack then you have to consider why he or she is doing it.

In this situation, just as in any similar situation, they are making their attack either because they want you to block, or because they don't expect you to block. Normally you would either decide to call their bluff or not (or if you have mana open and a trick of your own you might be able to call and still get them even if they think they have you).

However, when someone is attacking into a larger creature with a wither creature, they have the benefit that even if they get blocked and they don't have a trick to win the combat outright, they are still getting a pretty good deal out of the exchange.

I've outlined a couple of very basic examples of how you might want to adjust your thought process when dealing with wither or persist creatures. I'm not trying to suggest that it there is some universally correct calculation that tells you when and with what you want to block in these situations, only that there are situations that favor a player slightly more than they normally would. This suggests that it would be worthwhile to at least try to think of a better use for your creatures even if you discover that you can't find a better deal.

There are of course obvious exceptions to this. For example, if you have a 4/2 and a 5/2 in your hand, you are probably going to be itching to turn your opponent's [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite) into a 1/1 even if you have to give up a creature in the process.

And, even though you are going to want to think twice before blocking a [Sickle Ripper](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sickle+Ripper) with your 3/3, there is one card that will make that block an excellent play pretty much every time...

### Fate Transfer? I Hardly Even Know Her!

Every time a new set comes around, there are a handful cards that are completely misunderstood and either over- or undervalued as a result of that. One of the cards that jumps out at me as being cripplingly misunderstood is [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer).

![Fate Transfer](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Fate+Transfer)

I'm fairly certain that [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) is one of the hidden gems of the format. When it is good it tends to be great. However, this doesn't mean that [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) is always good. In fact, it is pretty frequently almost unplayable as a maindeck card. You see, in order to utilize [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) at all, you need to feel confident that there are going to be, on average, at least six cards between your deck and your opponent's decks that work well with [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer), including at least two cards that work very well with [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer). 

If your opponent has creatures with persist, then your [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer)s will be slightly better than normal, but opponent's creatures with persist don't actually make [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) any easier to use properly.

To give you a sense of how many -1/-1 counter cards players typically run in a draft deck, I took a peek at [the Top 8 decks](/en/articles/event-coverage/2008/05-04-top-8-decklist) from [GP–Brussels](https://web.archive.org/web/20080513000000/https://magic.wizards.com/en/events/coverage/cornelissen-claims-victory-brussels). 

(Please note that I am talking about each of the below cards in terms of how useful they are for your [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) if they are in your opponent's deck, so if I say that a card is good I mean that it is the type of card that is good for you if your opponent has it and you have [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer).)

<section class="archive-deck" data-deck id="antoine_ruel">
<h2>Antoine Ruel</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (12)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPuresight%5D+%5BMerrow%5D">Puresight Merrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThistledown%5D+%5BDuo%5D">Thistledown Duo</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBriarberry%5D+%5BCohort%5D">Briarberry Cohort</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKinscaer%5D+%5BHarpoonist%5D">Kinscaer Harpoonist</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMerrow%5D+%5BWavebreakers%5D">Merrow Wavebreakers</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPrismwake%5D+%5BMerrow%5D">Prismwake Merrow</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWanderbrine%5D+%5BRootcutters%5D">Wanderbrine Rootcutters</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCultbrand%5D+%5BCinder%5D">Cultbrand Cinder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPainter%5D+%5BServant%5D">Painter's Servant</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMorselhoarder%5D">Morselhoarder</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBurn%5D+%5BTrail%5D">Burn Trail</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIncremental%5D+%5BBlight%5D">Incremental Blight</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFirespout%5D">Firespout</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPuncture%5D+%5BBolt%5D">Puncture Bolt</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BManamorphose%5D">Manamorphose</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BElsewhere%5D+%5BFlask%5D">Elsewhere Flask</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCurse%5D+%5Bof%5D+%5BChains%5D">Curse of Chains</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTorpor%5D+%5BDust%5D">Torpor Dust</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPower%5D+%5Bof%5D+%5BFire%5D">Power of Fire</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (16)</h4>
<ul>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Antoine Ruel's blue-red splash black deck has a [Cultbrand Cinder](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cultbrand+Cinder), a [Puncture Bolt](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Puncture+Bolt), and two [Incremental Blight](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incremental+Blight)s. Evaluating how good these cards are if they are in your opponent's deck and you have [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer), the [Puncture Bolt](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Puncture+Bolt) is OK, the [Cultbrand Cinder](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cultbrand+Cinder) is good, and the two [Incremental Blight](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incremental+Blight)s are very good.

1 OK  
 1 Good  
 2 Very good

<section class="archive-deck" data-deck id="holger_lange">
<h2>Holger Lange</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (16)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRune-Cervin%5D+%5BRider%5D">Rune-Cervin Rider</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafehold%5D+%5BSentry%5D">Safehold Sentry</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWindbrisk%5D+%5BRaptor%5D">Windbrisk Raptor</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWildslayer%5D+%5BElves%5D">Wildslayer Elves</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCrabapple%5D+%5BCohort%5D">Crabapple Cohort</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRaven%5D+%5BRun%5D+%5BDragoon%5D">Raven's Run Dragoon</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafehold%5D+%5BDuo%5D">Safehold Duo</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafehold%5D+%5BElite%5D">Safehold Elite</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSeedcradle%5D+%5BWitch%5D">Seedcradle Witch</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThornwatch%5D+%5BScarecrow%5D">Thornwatch Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatchwing%5D+%5BScarecrow%5D">Watchwing Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWicker%5D+%5BWarcrawler%5D">Wicker Warcrawler</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafewright%5D+%5BQuest%5D">Safewright Quest</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BViridescent%5D+%5BWisps%5D">Viridescent Wisps</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMirrorweave%5D">Mirrorweave</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BManamorphose%5D">Manamorphose</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIlluminated%5D+%5BFolio%5D">Illuminated Folio</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShield%5D+%5Bof%5D+%5Bthe%5D+%5BOversoul%5D">Shield of the Oversoul</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPresence%5D+%5Bof%5D+%5BGond%5D">Presence of Gond</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="8"><span class="archive-deck-quantity">8</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Holger Lange's green-white deck has two [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite)s, which raises the value of [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) slightly, [Thornwatch Scarecrow](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Thornwatch+Scarecrow), which probably isn't relevant unless you have some very good [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) effects, two [Wildslayer Elves](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wildslayer+Elves), which could be either OK or very good for you depending on how many 4-toughness creatures and/or [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) effects your deck has, and [Wicker Warcrawler](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wicker+Warcrawler), which can sometimes be good, but has very conditional usefulness.

2 Persist  
 4 OK or very good depending on how much toughness and/or [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) effects your deck has.

<section class="archive-deck" data-deck id="rogier_kleij">
<h2>Rogier Kleij</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (14)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrim%5D+%5BPoppet%5D">Grim Poppet</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWingrattle%5D+%5BScarecrow%5D">Wingrattle Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRattleblaze%5D+%5BScarecrow%5D">Rattleblaze Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGravelgill%5D+%5BDuo%5D">Gravelgill Duo</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAshenmoor%5D+%5BGouger%5D">Ashenmoor Gouger</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCultbrand%5D+%5BCinder%5D">Cultbrand Cinder</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSootstoke%5D+%5BKindler%5D">Sootstoke Kindler</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSootwalkers%5D">Sootwalkers</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBlistering%5D+%5BDieflyn%5D">Blistering Dieflyn</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCragganwick%5D+%5BCremator%5D">Cragganwick Cremator</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInkfathom%5D+%5BInfiltrator%5D">Inkfathom Infiltrator</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBurn%5D+%5BTrail%5D">Burn Trail</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBeseech%5D+%5Bthe%5D+%5BQueen%5D">Beseech the Queen</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCorrupt%5D">Corrupt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGloomlance%5D">Gloomlance</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScar%5D">Scar</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAphotic%5D+%5BWisps%5D">Aphotic Wisps</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BElsewhere%5D+%5BFlask%5D">Elsewhere Flask</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BUmbral%5D+%5BMantle%5D">Umbral Mantle</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTorture%5D">Torture</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="5"><span class="archive-deck-quantity">5</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="12"><span class="archive-deck-quantity">12</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Rojier Kleji's black-red deck has a [Rattleblaze Scarecrow](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rattleblaze+Scarecrow) and a [Wingrattle Scarecrow](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wingrattle+Scarecrow) to make things slightly better, a [Scar](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scar), which is OK, 2 [Cultbrand Cinder](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cultbrand+Cinder)s, and a [Torture](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Torture) all of which are good and a [Grim Poppet](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grim+Poppet) which is very good.

2 Persist  
 1 OK  
 3 Good  
 1 Very good

<section class="archive-deck" data-deck id="gabriel_nassif">
<h2>Gabriel Nassif</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (15)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTatterkite%5D">Tatterkite</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCrabapple%5D+%5BCohort%5D">Crabapple Cohort</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDevoted%5D+%5BDruid%5D">Devoted Druid</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHungry%5D+%5BSpriggan%5D">Hungry Spriggan</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNurturer%5D+%5BInitiate%5D">Nurturer Initiate</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKulrath%5D+%5BKnight%5D">Kulrath Knight</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBoggart%5D+%5BRam-Gang%5D">Boggart Ram-Gang</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMudbrawler%5D+%5BRaiders%5D">Mudbrawler Raiders</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRosheen%5D+%5BMeanderer%5D">Rosheen Meanderer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTattermunge%5D+%5BDuo%5D">Tattermunge Duo</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFarhaven%5D+%5BElf%5D">Farhaven Elf</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFirespout%5D">Firespout</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGleeful%5D+%5BSabotage%5D">Gleeful Sabotage</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBarkshell%5D+%5BBlessing%5D">Barkshell Blessing</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMercy%5D+%5BKilling%5D">Mercy Killing</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPuncture%5D+%5BBolt%5D">Puncture Bolt</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIlluminated%5D+%5BFolio%5D">Illuminated Folio</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGnarled%5D+%5BEffigy%5D">Gnarled Effigy</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="10"><span class="archive-deck-quantity">10</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BForest%5D">Forest</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Gabriel Nassif's green-red deck has a [Puncture Bolt](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Puncture+Bolt) which is OK, 2 [Kulrath Knight](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kulrath+Knight)s and a [Boggart Ram-Gang](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Boggart+Ram-Gang), which are OK or very good depending on your deck,and [Gnarled Effigy](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gnarled+Effigy), which is always good.

1 OK  
 3 OK or very good depending on how much toughness and/or [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) effects your deck has.  
 1 Good

<section class="archive-deck" data-deck id="alexandre_peset">
<h2>Alexandre Peset</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (14)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLurebound%5D+%5BScarecrow%5D">Lurebound Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatchwing%5D+%5BScarecrow%5D">Watchwing Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBallynock%5D+%5BCohort%5D">Ballynock Cohort</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKithkin%5D+%5BShielddare%5D">Kithkin Shielddare</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BResplendent%5D+%5BMentor%5D">Resplendent Mentor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafehold%5D+%5BSentry%5D">Safehold Sentry</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlumeveil%5D">Plumeveil</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSilkbind%5D+%5BFaerie%5D">Silkbind Faerie</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGravelgill%5D+%5BAxeshark%5D">Gravelgill Axeshark</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOona,%5D+%5BQueen%5D+%5Bof%5D+%5Bthe%5D+%5BFae%5D">Oona, Queen of the Fae</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BElvish%5D+%5BHexhunter%5D">Elvish Hexhunter</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafehold%5D+%5BElite%5D">Safehold Elite</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScrapbasket%5D">Scrapbasket</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpectral%5D+%5BProcession%5D">Spectral Procession</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTurn%5D+%5Bto%5D+%5BMist%5D">Turn to Mist</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLast%5D+%5BBreath%5D">Last Breath</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInquisitor%5D+%5BSnare%5D">Inquisitor's Snare</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BShield%5D+%5Bof%5D+%5Bthe%5D+%5BOversoul%5D">Shield of the Oversoul</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSteel%5D+%5Bof%5D+%5Bthe%5D+%5BGodhead%5D">Steel of the Godhead</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCurse%5D+%5Bof%5D+%5BChains%5D">Curse of Chains</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPuca%5D+%5BMischief%5D">Puca's Mischief</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (18)</h4>
<ul>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Alexandre Peset's white-blue deck has a [Gravelgill Axeshark](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gravelgill+Axeshark) and a [Safehold Elite](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Safehold+Elite), which make things slightly better, but no cards that generate -1-1 counters on their own.

2 Persist

<section class="archive-deck" data-deck id="kamiel_cornelissen">
<h2>Kamiel Cornelissen</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (17)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLockjaw%5D+%5BSnapper%5D">Lockjaw Snapper</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScuttlemutt%5D">Scuttlemutt</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsleback%5D+%5BSpawn%5D">Isleback Spawn</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCinderbones%5D">Cinderbones</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaerie%5D+%5BMacabre%5D">Faerie Macabre</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLoch%5D+%5BKorrigan%5D">Loch Korrigan</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLeech%5D+%5BBonder%5D">Leech Bonder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSilkbind%5D+%5BFaerie%5D">Silkbind Faerie</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCemetery%5D+%5BPuca%5D">Cemetery Puca</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhastlord%5D+%5Bof%5D+%5BFugue%5D">Ghastlord of Fugue</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGravelgill%5D+%5BAxeshark%5D">Gravelgill Axeshark</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInkfathom%5D+%5BWitch%5D">Inkfathom Witch</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSygg,%5D+%5BRiver%5D+%5BCutthroat%5D">Sygg, River Cutthroat</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCultbrand%5D+%5BCinder%5D">Cultbrand Cinder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrief%5D+%5BTyrant%5D">Grief Tyrant</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSootwalkers%5D">Sootwalkers</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScar%5D">Scar</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAphotic%5D+%5BWisps%5D">Aphotic Wisps</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BConsign%5D+%5Bto%5D+%5BDream%5D">Consign to Dream</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHelm%5D+%5Bof%5D+%5Bthe%5D+%5BGhastlord%5D">Helm of the Ghastlord</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTorture%5D">Torture</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSunken%5D+%5BRuins%5D">Sunken Ruins</a></li>
<li data-quantity="7"><span class="archive-deck-quantity">7</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Kamiel Cornelissen's winning blue-black deck has a [Gravelgill Axeshark](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gravelgill+Axeshark) to make things slightly better, a [Scar](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scar) and a [Grief Tyrant](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grief+Tyrant) which are OK, a [Torture](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Torture) and a [Cultbrand Cinder](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cultbrand+Cinder) which are good and a [Leech Bonder](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Leech+Bonder) and a [Lockjaw Snapper](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lockjaw+Snapper) which are very good.

1 Persist  
 2 OK  
 2 Good  
 2 Very good

<section class="archive-deck" data-deck id="gaetan_lefebvre">
<h2>Gaetan Lefebvre</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (14)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWatchwing%5D+%5BScarecrow%5D">Watchwing Scarecrow</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaerie%5D+%5BSwarm%5D">Faerie Swarm</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKinscaer%5D+%5BHarpoonist%5D">Kinscaer Harpoonist</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKnacksaw%5D+%5BClique%5D">Knacksaw Clique</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLeech%5D+%5BBonder%5D">Leech Bonder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWhimwader%5D">Whimwader</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMidnight%5D+%5BBanshee%5D">Midnight Banshee</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaerie%5D+%5BMacabre%5D">Faerie Macabre</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwans%5D+%5Bof%5D+%5BBryn%5D+%5BArgoll%5D">Swans of Bryn Argoll</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSickle%5D+%5BRipper%5D">Sickle Ripper</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAshenmoor%5D+%5BGouger%5D">Ashenmoor Gouger</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BManaforge%5D+%5BCinder%5D">Manaforge Cinder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMurderous%5D+%5BRedcap%5D">Murderous Redcap</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScarscale%5D+%5BRitual%5D">Scarscale Ritual</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGloomlance%5D">Gloomlance</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhastly%5D+%5BDiscovery%5D">Ghastly Discovery</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAphotic%5D+%5BWisps%5D">Aphotic Wisps</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BConsign%5D+%5Bto%5D+%5BDream%5D">Consign to Dream</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCerulean%5D+%5BWisps%5D">Cerulean Wisps</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="8"><span class="archive-deck-quantity">8</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Other (2)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=Aethertow">Aethertow</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Gaetan Lefebvre's blue-black deck has a [Murderous Redcap](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Murderous+Redcap) to make things better, 2 [Scarscale Ritual](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scarscale+Ritual), and a [Sickle Ripper](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sickle+Ripper), which are good, and a [Midnight Banshee](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Midnight+Banshee) and a [Leech Bonder](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Leech+Bonder), which are very good.

1 Persist  
 3 Good  
 2 Very good

<section class="archive-deck" data-deck id="raphael_levy">
<h2>Raphael Levy</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (13)</h4>
<ul>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBallynock%5D+%5BCohort%5D">Ballynock Cohort</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBriarberry%5D+%5BCohort%5D">Briarberry Cohort</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDeepchannel%5D+%5BMentor%5D">Deepchannel Mentor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSafehold%5D+%5BSentry%5D">Safehold Sentry</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBarrenton%5D+%5BCragtreads%5D">Barrenton Cragtreads</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMistmeadow%5D+%5BWitch%5D">Mistmeadow Witch</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSomnomancer%5D">Somnomancer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThistledown%5D+%5BDuo%5D">Thistledown Duo</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BZealous%5D+%5BGuardian%5D">Zealous Guardian</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGlen%5D+%5BElendra%5D+%5BLiege%5D">Glen Elendra Liege</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (1)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpectral%5D+%5BProcession%5D">Spectral Procession</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (6)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMercy%5D+%5BKilling%5D">Mercy Killing</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTurn%5D+%5Bto%5D+%5BMist%5D">Turn to Mist</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCerulean%5D+%5BWisps%5D">Cerulean Wisps</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInquisitor%5D+%5BSnare%5D">Inquisitor's Snare</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BNiveous%5D+%5BWisps%5D">Niveous Wisps</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Enchantment (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTorpor%5D+%5BDust%5D">Torpor Dust</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSteel%5D+%5Bof%5D+%5Bthe%5D+%5BGodhead%5D">Steel of the Godhead</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCurse%5D+%5Bof%5D+%5BChains%5D">Curse of Chains</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMystic%5D+%5BGate%5D">Mystic Gate</a></li>
<li data-quantity="8"><span class="archive-deck-quantity">8</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPlains%5D">Plains</a></li>
<li data-quantity="8"><span class="archive-deck-quantity">8</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BIsland%5D">Island</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

  

Raphael Levy's white-blue deck has no cards that aid [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer).

### What Does It Take for Me to Play [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer)?

![Barkshell Blessing](https://i.ormos.uk/96/d9/96d977c19c37a78b8e9b320c2878ed6dfe40ab8b969ea3f1b8dea1928835e90a.jpg)

Without having any cards to aid [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) on my own I would want to have [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) against Gaeten Lefebvre's deck, Kamiel Cornellissen's deck, and Rojier Kleji's deck all the time, and Gabriel Nassif's deck and Holger Lange's if I had a lot of [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth)s or 4+ toughness creatures.

In light of the anecdotal evidence that I found by looking at the Top 8 of GP–Brussels, I would feel comfortable playing [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) in my main deck if I had as little as 1 [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) effect (for the big green wither creatures), three cards that are OK with [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer), such as creatures with persist, and one card that is very good with [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer), such as [Chainbreaker](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chainbreaker). 

Interestingly enough, having [Giant Growth](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Giant+Growth) effects raises the value of [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer) considerably, as they make your [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer)s way better against high-power green creatures with wither.

Hopefully you'll excuse me for spending so much time talking about [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer), but I think it is one of the most interesting and difficult to evaluate cards in the format. Sure, sometimes it will fit into your deck like a glove, but a lot of times I think that it would be a good inclusion in decks that it might not look that impressive in.

### Misunderstandings

I've told you how I feel about [Fate Transfer](https://web.archive.org/web/20080513000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fate+Transfer), but I want to know: which *Shadowmoor* cards do you think are misunderstood and either undervalued, overvalued or both as a result?