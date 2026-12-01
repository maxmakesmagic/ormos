---
id: eap36v7e
kind: article
lang: en
path: /en/articles/feature/2006/11-15-sealed-deck-solution
title: Sealed Deck Solution
published: '2006-11-15'
column_slug: feature
column: Feature
authors:
- slug: frankkarsten
  name: Frank Karsten
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    lang_detected: en
    capture_id: 666675
    url: https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    captured_at: '2022-10-07 07:01:57+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    lang_detected: en
    capture_id: 666675
    url: https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    captured_at: '2022-10-07 07:01:57+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    lang_detected: en
    capture_id: 666675
    url: https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    captured_at: '2022-10-07 07:01:57+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    lang_detected: en
    capture_id: 666675
    url: https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
    captured_at: '2022-10-07 07:01:57+00'
    rule: url.article_section
    registry_match: registry.explicit
sources:
- document_id: eap36v7e
  url: https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
  page_key: magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
  lang: en
  template: drupal
  captured_at: '2022-10-07 07:01:57+00'
  capture_id: 666675
  wayback_url: https://web.archive.org/web/20221007070157id_/https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: eap36v7e
  capture_id: 666675
  url: https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
  wayback_url: https://web.archive.org/web/20221007070157id_/https://magic.wizards.com/en/articles/archive/feature/sealed-deck-solution-2006-11-15
  captured_at: '2022-10-07 07:01:57+00'
  template: drupal
  sha256: 126ced496af5a7d3ddb16caf460fa2d0a5e167dc8ba37f5d0f0ebebdd27367b7
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 1
---
[Last week](/en/articles/onlinetech/2006/11-08-tips-and-tricks-momir-basic-and-leagues) I left you with a league Sealed Deck pool, and I promised I would show my build today, and my thought process behind making it. The first thing I did was to remove the unplayable cards such as [Clockspinning](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Clockspinning). Then I sorted the cards by color and put the multicolor cards in between their respective colors, in order to get a good overview:

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-sealed-step-1.jpg)

I eliminated white quickly. White contained no bomb rares to attract me to that color, and it wasn't very deep either. It merely offered eight average filler cards, which did not compare well to the power level of the other colors. That was the easy part. But which of the remaining color combinations is the best one?

Before I start looking into that question, let's deal with another issue first: splash a third color or no? I know splashing is very tempting, and there is a good reason for this of course. A three-color deck contains more powerful cards than a two-color deck. Where a two-color deck plays a filler card like [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid), the three-color deck includes [Rift Bolt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rift+Bolt) instead. If I decide to splash something, I want my splash cards to have very powerful effects; an excellent creature removal card such as [Lightning Axe](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Axe) would classify. As a rule of thumb, I tend to play at least two cards of a splash color (because I don't like to destroy my manabase for just one splash card) with about three mana sources for that color. Make sure you do not splash early drops (for example, [Looter il-Kor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Looter+il-Kor)), because you cannot expect to be able to consistently cast them on turn two with only a few [Island](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Island)s in your deck. Furthermore, you should not splash cards with a double casting cost (for example, [Sudden Death](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sudden+Death)), because the game is usually already over by the time you find your second [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp).

Even though splashing a color can improve the overall card quality in your deck, there is a catch that is in my experience often overlooked: a three-color deck has a less consistent mana base, since it needs to draw more land types to function properly. The probability of getting bad color mixes of mana and spell is elevated in a three-color deck. For example, you might occasionally hold your splashed [Rift Bolt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rift+Bolt) all game long and lose without drawing a red source. In that case, you would have been better off by playing a two-color deck with a filler card such as [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid) instead of [Rift Bolt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rift+Bolt); at least you would've been able to cast that one. Or imagine you have two [Mountain](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mountain)s and one [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) in play and stare at your [Tendrils of Corruption](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendrils+of+Corruption) and [Sudden Death](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sudden+Death) in your hand, wondering why you decided to weaken your mana base by splashing red. Don't get me wrong, I'm not trying to say you should never splash. I am just pointing out its major downside. Games can definitely be decided on color screw.

Often you have to make a trade-off between a more consistent two-color deck and a more powerful three-color deck, and it's not a clear-cut decision. Rather, it is influenced by a lot of factors, so let's take a look at the things you have to take into account. First, splashing is more attractive when you can splash for amazing game-winners. For example, I would not go out of my way to splash a mere [Rift Bolt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rift+Bolt), but I would do everything in my might to include [Disintegrate](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Disintegrate) in my deck. Splash cards have to be top-notch and have to fill holes in your deck.

The second thing you have to remember is that splashing becomes more viable when you have mana fixers such as [Prismatic Lens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prismatic+Lens) and when the cards in your main colors do not have hefty color requirements. I'll illustrate that last (vital) point with an example. Imagine you have a red-black deck and are considering a blue splash. If all spells in your main colors cost a single black or red mana, then all you need to draw is one land of each of your basic land types and you are set. However, if many of your black and red cards require double colored mana (for instance, [Dauthi Slayer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dauthi+Slayer) and [Orcish Cannonade](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orcish+Cannonade)), then splashing becomes less appealing. You might draw opening hands such as [Dauthi Slayer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dauthi+Slayer), [Orcish Cannonade](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orcish+Cannonade), [Gorgon Recluse](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gorgon+Recluse), 2 [Island](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Island), [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp), [Mountain](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mountain), which is pretty awkward. Lastly, if playing just two colors would imply running chaff cards such as [Sage of Epityr](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sage+of+Epityr) (thumbs down!), then splashing becomes better, since it will significantly improve the power of your deck. On the other hand, if you have to cut perfectly reasonable cards such as [Tolarian Sentinel](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tolarian+Sentinel) for your splash cards, the increase in power does not measure up well against the relative decrease in consistency.

Now let's apply my "rules" to the sealed pool at hand, to see if there is a viable splash color. First, let's see what the colors would offer as splashes. Red only offers [Rift Bolt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rift+Bolt) ([Conflagrate](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Conflagrate) is mediocre and [Orcish Cannonade](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orcish+Cannonade) is double red). I don't like to destroy my mana base with a single-card splash (unless it is [Demonfire](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Demonfire) or [Firemaw Kavu](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firemaw+Kavu)), so red is out of the question. Black offers [Assassinate](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Assassinate), which is not as good as it seems because you cannot remove potential blockers, and that's it again ([Tendrils of Corruption](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendrils+of+Corruption) and [Sudden Death](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sudden+Death) require a lot of [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s in the deck, which is unfeasible for a splash color). Definitely not good enough. Blue is a reasonable splash option, as you get [Errant Ephemeron](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Errant+Ephemeron) and [Fledgling Mawcor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fledgling+Mawcor)([Ancestral Vision](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ancestral+Vision)s is not a good splash card, because it is good in the early game, not when you topdeck your [Island](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Island) on turn eight). White is still bad in this pool; splashing a mere Amrou [Seeker](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seeker)s isn't worth it. Green is a semi-viable splash option, as it offers [Wurmcalling](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wurmcalling) and maybe [Havenwood Wurm](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Havenwood+Wurm). So blue and green are valid options, although they do not offer truly exceptional bomb-tastic cards.

Now, let's check the mana fixers. We only have 1 [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star), 1 [Prismatic Lens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prismatic+Lens), and 2 white storage lands that we're not going to play as the white cards are bad. I don't like to rely on [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star) for my splash cards, since I usually tend to sacrifice it on turn three in order to dig deeper in my deck. Sure, [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star) still helps, but you can't count it as a full source. That just leaves [Prismatic Lens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prismatic+Lens). In other words, far from an overabundance of mana fixers. Furthermore, with cards like [Dauthi Slayer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dauthi+Slayer), [Orcish Cannonade](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orcish+Cannonade), [Fathom Seer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fathom+Seer), etc. in the pool, you want to run as many lands of your main colors as you can, which further invalidates splashing. Moreover, you will have enough playables in all non-white two-color combinations, so splashing is not a necessity. All things considered, I prefer to stick to two colors and keep a consistent mana base.

Wow. I'm actually baffled at myself for managing to write five full paragraphs on the topic of splashing colors, but I think it is an important topic that doesn't get a lot of press. Many people who posted their build of this deck in the forums dipped into a third color, and I do not think that is a wise decision for this particular sealed deck. Some pools want to play two colors, whereas others need three. I highlighted some of the issues that influence that decision, and based on those I dare to state that you should make a consistent two-color deck out of this pool. So, let's look at all the non-white color combinations and select the best one.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-BU.jpg)

The deck has fine removal and card advantage, but there are some problems. On the one hand, the deck is slow, sporting cards like [Mystical Teachings](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mystical+Teachings). On the other hand, it tries to play a contradictory fast game with tempo cards such as [Temporal Eddy](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Temporal+Eddy). Another problem of the deck is its horrible creature base, which is stocked with weak creatures such as [Voidmage Husher](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Voidmage+Husher) and an off-color [Fortune Thief](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fortune+Thief) (which is basically in there to keep the opponent guessing). Blue-black is not the worst, but I'm not thrilled yet.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-GB.jpg)

This deck looks okay, although still not terribly exciting. You have some removal and a bunch of decent fatties. Furthermore, the deck sports a minor Saproling token theme with [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid) and [Savage Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Savage+Thallid), which have good synergy with [Pendelhaven Elder](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pendelhaven+Elder) and [Herd Gnarr](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Herd+Gnarr). Unfortunately, the deck has to run two off-color morphs in order to keep a smooth curve, plus half of the green cards are quite mediocre.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-GU.jpg)

The major strike against this deck is that it contains no removal. In a bomb-laden sealed deck environment, you really have to be able to deal with opposing utility creatures. The deck has a solid mana curve, decent-sized creatures, and some card advantage, but without access to removal cards I don't think you will win a lot of matches. By the way, note the place where I put [Drifter il-Dal](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Drifter+il-Dal), the suspend cards, and [Wurmcalling](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wurmcalling) in the mana curve; that is the turn where you usually play them.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-RB.jpg)

This deck holds all the good removal cards in the available pool, and that's of course a very good thing. The creature base is average, but you usually can't expect much out of red/black creature-wise. This deck includes [Empty the Warrens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Empty+the+Warrens) for its synergy with the suspend cards and [Coal Stoker](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Coal+Stoker). I also incorporated a minor Sliver theme with [Bonesplitter Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bonesplitter+Sliver), [Basal Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Basal+Sliver), [Ghostflame Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ghostflame+Sliver), and [Fury Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fury+Sliver). I must say, this deck looks quite solid, certainly the best option so far.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-RG.jpg)

I had to include two off-colors morphs in order to get to enough playables and to get a smooth mana curve, but it's not that bad as you can get lucky with [Prismatic Lens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prismatic+Lens) or [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star). Hardcasting [Fledgling Mawcor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fledgling+Mawcor) in a non-blue deck has got to be fun. The deck has minor synergies, for instance between [Pendelhaven Elder](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pendelhaven+Elder), [Herd Gnarr](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Herd+Gnarr), and [Empty the Warrens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Empty+the+Warrens). Furthermore, the deck holds a fine mana curve and some removal, but for some reason it just doesn't feel very powerful.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/mtgcom/fcpics/features/fk14-RU.jpg)

A recurring problem with the blue decks seems to be that you have to play a lot of mediocre cards. This is because blue has a couple top-notch cards ([Looter il-Kor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Looter+il-Kor), [Errant Ephemeron](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Errant+Ephemeron), [Fathom Seer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fathom+Seer), [Fledgling Mawcor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fledgling+Mawcor)), but after that the quality quickly deteriorates. Blue is not deep. Nevertheless, this deck still looks fine. You have card advantage, removal, and a mana curve with okay creatures.

I have to say that this was a pretty difficult sealed deck pool. All the color combinations I just looked at looked are viable, and they were all very close together in power. It was definitely a tough call, but I went for red-black. Most of this was based on an inexplicable intuition, but I'll try to explain some of my reasons. All the blue decks contained too many weak cards for my liking ([Tolarian Sentinel](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tolarian+Sentinel), [Drifter il-Dal](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Drifter+il-Dal), [Think Twice](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Think+Twice), etc.) and looked a bit underpowered. Green offered some fine creatures, but no truly exceptional cards. Red and black contained a fine mana curve, solid cards, and a lot of creature removal. That made for a good combination in my opinion, so my final build was:

<section class="archive-deck" data-deck id="league_sealed__final_build">
<h2>League Sealed – Final Build</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (40)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Creature (14)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDauthi%5D+%5BSlayer%5D">Dauthi Slayer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWildfire%5D+%5BEmissary%5D">Wildfire Emissary</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBasal%5D+%5BSliver%5D">Basal Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBonesplitter%5D+%5BSliver%5D">Bonesplitter Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCoal%5D+%5BStoker%5D">Coal Stoker</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCorpulent%5D+%5BCorpse%5D">Corpulent Corpse</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDeathspore%5D+%5BThallid%5D">Deathspore Thallid</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFortune%5D+%5BThief%5D">Fortune Thief</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFury%5D+%5BSliver%5D">Fury Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhostflame%5D+%5BSliver%5D">Ghostflame Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKeldon%5D+%5BHalberdier%5D">Keldon Halberdier</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMana%5D+%5BSkimmer%5D">Mana Skimmer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThick-Skinned%5D+%5BGoblin%5D">Thick-Skinned Goblin</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BViscid%5D+%5BLemures%5D">Viscid Lemures</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Sorcery (4)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAssassinate%5D">Assassinate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BConflagrate%5D">Conflagrate</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BEmpty%5D+%5Bthe%5D+%5BWarrens%5D">Empty the Warrens</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BRift%5D+%5BBolt%5D">Rift Bolt</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Instant (3)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOrcish%5D+%5BCannonade%5D">Orcish Cannonade</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSudden%5D+%5BDeath%5D">Sudden Death</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTendrils%5D+%5Bof%5D+%5BCorruption%5D">Tendrils of Corruption</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Artifact (2)</h4>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChromatic%5D+%5BStar%5D">Chromatic Star</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPrismatic%5D+%5BLens%5D">Prismatic Lens</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (17)</h4>
<ul>
<li data-quantity="8"><span class="archive-deck-quantity">8</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMountain%5D">Mountain</a></li>
<li data-quantity="9"><span class="archive-deck-quantity">9</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSwamp%5D">Swamp</a></li>
</ul>
</div>
</div>
</div>
<div class="archive-deck-extra">
<div class="archive-deck-section">
<h3>Sideboard (52)</h3>
<ul>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCockatrice%5D">Cockatrice</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLord%5D+%5Bof%5D+%5BAtlantis%5D">Lord of Atlantis</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BZhalfirin%5D+%5BCommander%5D">Zhalfirin Commander</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAmrou%5D+%5BSeekers%5D">Amrou Seekers</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAncestral%5D+%5BVision%5D">Ancestral Vision</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAncient%5D+%5BGrudge%5D">Ancient Grudge</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAspect%5D+%5Bof%5D+%5BMongoose%5D">Aspect of Mongoose</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCalciform%5D+%5BPools%5D">Calciform Pools</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCall%5D+%5Bto%5D+%5Bthe%5D+%5BNetherworld%5D">Call to the Netherworld</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCancel%5D">Cancel</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BClockspinning%5D">Clockspinning</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCurse%5D+%5Bof%5D+%5Bthe%5D+%5BCabal%5D">Curse of the Cabal</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDementia%5D+%5BSliver%5D">Dementia Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDread%5D+%5BReturn%5D">Dread Return</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDrifter%5D+%5Bil-Dal%5D">Drifter il-Dal</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BDurkwood%5D+%5BBaloth%5D">Durkwood Baloth</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BD%27Avenant%5D+%5BHealer%5D">D'Avenant Healer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BErrant%5D+%5BDoomsayers%5D">Errant Doomsayers</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BErrant%5D+%5BEphemeron%5D">Errant Ephemeron</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFaceless%5D+%5BDevourer%5D">Faceless Devourer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFathom%5D+%5BSeer%5D">Fathom Seer</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFledgling%5D+%5BMawcor%5D">Fledgling Mawcor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFlickering%5D+%5BSpirit%5D">Flickering Spirit</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFortify%5D">Fortify</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGhitu%5D+%5BFirebreathing%5D">Ghitu Firebreathing</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGorgon%5D+%5BRecluse%5D">Gorgon Recluse</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHavenwood%5D+%5BWurm%5D">Havenwood Wurm</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BHerd%5D+%5BGnarr%5D">Herd Gnarr</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BJedit%5D+%5BDragoons%5D">Jedit's Dragoons</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BLooter%5D+%5Bil-Kor%5D">Looter il-Kor</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMwonvuli%5D+%5BAcid-Moss%5D">Mwonvuli Acid-Moss</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMystical%5D+%5BTeachings%5D">Mystical Teachings</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BOpaline%5D+%5BSliver%5D">Opaline Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPendelhaven%5D+%5BElder%5D">Pendelhaven Elder</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BPenumbra%5D+%5BSpider%5D">Penumbra Spider</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSaffi%5D+%5BEriksdotter%5D">Saffi Eriksdotter</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSage%5D+%5Bof%5D+%5BEpityr%5D">Sage of Epityr</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSaltcrusted%5D+%5BSteppe%5D">Saltcrusted Steppe</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSangrophage%5D">Sangrophage</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSavage%5D+%5BThallid%5D">Savage Thallid</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSidewinder%5D+%5BSliver%5D">Sidewinder Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpirit%5D+%5BLoop%5D">Spirit Loop</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTemporal%5D+%5BEddy%5D">Temporal Eddy</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThink%5D+%5BTwice%5D">Think Twice</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BThunder%5D+%5BTotem%5D">Thunder Totem</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTolarian%5D+%5BSentinel%5D">Tolarian Sentinel</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTruth%5D+%5Bor%5D+%5BTale%5D">Truth or Tale</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BTwo-Headed%5D+%5BSliver%5D">Two-Headed Sliver</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BVoidmage%5D+%5BHusher%5D">Voidmage Husher</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWormwood%5D+%5BDryad%5D">Wormwood Dryad</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWurmcalling%5D">Wurmcalling</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="https://gatherer.wizards.com/Pages/Search/Default.aspx?name=Aether+Web">Aether Web</a></li>
</ul>
</div>
</div>
</div>
</section>

I played 9 [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) and 8 [Mountain](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mountain), because [Dauthi Slayer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dauthi+Slayer) and [Tendrils of Corruption](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendrils+of+Corruption) wanted lots of [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp)s in the deck. To give you an idea of the last couple slots, the 22nd addition was Thick-Skinned Goblin and the 23rd card was [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid). I like a solid mana curve with two drops. The final cuts (the cards that I did not play) were:

*   **[Two-Headed Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Two-Headed+Sliver)**: Even though my deck features a Sliver theme, I don't think that my Sliver theme is strong enough to play this guy. Often, it'll be a useless 1/1 for two mana, which is awful.
*   **[Gorgon Recluse](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gorgon+Recluse)**: I don't have any discard outlets, and that severely weakens the card. If I had had just one discard outlet, I would have played it, but now it's just a sideboard card against green decks.
*   **[Faceless Devourer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Faceless+Devourer)**: It can backfire since I play [Dauthi Slayer](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dauthi+Slayer) myself, plus its low toughness makes it vulnerable. Great sideboard card against [Looter il-Kor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Looter+il-Kor) and the like, but I don't like it main.
*   **[Curse of the Cabal](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Curse+of+the+Cabal)**: Simply not a good card. It is slow and doesn't do much.
*   **[Fledgling Mawcor](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fledgling+Mawcor)**: With just one [Prismatic Lens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prismatic+Lens) and [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star), I didn't feel the odds of running it out face-up were high enough to play it over superior creatures. Still a good sideboard card against lots of 1-toughness creatures though.

I played the deck in league #842027. This is how my matches went:

### Round 1: Gatyapyon

I get stomped in my inaugural league match. I lose one game to mana flood and another game to mana scew, although I will admit his big fat green creatures would've been quite a problem to deal with even if I had drawn a better distribution of lands and spells.

(Lose 1-2)

0-1

### Round 2: roger82

I win a very close damage race against [Urborg Syphon-Mage](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Urborg+Syphon-Mage) because I have [Sudden Death](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sudden+Death) at the right time, preventing him from draining me in response. Game 2, I am off to a bad start as my [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid) is ambushed by [Ashcoat Bear](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ashcoat+Bear). He quickly gets the upper hand with the amazing [Firemaw Kavu](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firemaw+Kavu), which basically is a 3-for-1, but I am still able to recover. My game plan is based on depleting his life total with the unblockable [Corpulent Corpse](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Corpulent+Corpse) while chump blocking his big fat green creatures, but an [Assassinate](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Assassinate) puts a stop to that plan, and I succumb to his [Durkwood Baloth](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Durkwood+Baloth) and friends. In game 3, his [Vhati il-Dal](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vhati+il-Dal) stalls the board for a while, but when I draw my third [Swamp](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Swamp) for [Tendrils of Corruption](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tendrils+of+Corruption), I can clear the way and smash through his defenses.

(Win 2-1)

1-1

### Round 3: Gammard

![Empty the Warrens](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Empty+the+Warrens)

In the early turns of the first game, we basically trade removal against each other's creatures. I net some card advantage with [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid) and [Orcish Cannonade](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Orcish+Cannonade), and when the dust settles I still have a [Keldon Halberdier](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Keldon+Halberdier) left, which soon puts the game away. On to Game 2. I look at my opening hand - which includes [Keldon Halberdier](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Keldon+Halberdier), [Empty the Warrens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Empty+the+Warrens), and [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star) and know right away that I am in for a fun one. I suspend the [Halberdier](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Halberdier) on turn one, then draw into a [Rift Bolt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rift+Bolt) and suspend it on turn four. In the upkeep of my fifth turn, I unsuspend both red cards, then proceed to follow them up with [Chromatic Star](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chromatic+Star) and a nice [Empty the Warrens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Empty+the+Warrens) for 8 tokens. Yeah, I won that one.

(Win 2-0)

2-1

### Round 4: Manwe

Game 1, I have some early pressure, and I'm setting up a huge turn with double suspend in my upkeep, planning to follow it up with [Coal Stoker](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Coal+Stoker) and a huge [Empty the Warrens](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Empty+the+Warrens), but I don't actually need those Goblins. My opponent is mana screwed and can't deal with my fast creatures. Game 2, he ambushes a well-sized creature of mine with [Viashino Bladescout](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Viashino+Bladescout), which is pumped by [Primal Forcemage](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Primal+Forcemage). Quite a neat trick indeed! He then proceeds to smash my board with [Sulfurous Blast](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sulfurous+Blast) and buybacks [Wurmcalling](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wurmcalling) a couple times for the win. Game 3 is decided in an unfortunate manner on turn four. He does not have a lot of ***Magic** Online* experience and makes an interface mistake. When he gets to paying echo on his [Basalt Gargoyle](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Basalt+Gargoyle), he taps three mana and then clicked on the card. The problem is that the game interprets clicking on the card as, "Ah; you want to activate the +0/+1 ability." That leaves him with just two mana available, so he can't pay the echo and mana burns for 2 to make it sting even more.

"The correct way to handle echo is to wait until the ability resolves, then tap the mana and click 'OK.'" The correct way to handle echo is to wait until the ability resolves, then tap three mana and click "OK." You do not have to click on the card at all. I guess we all learn by mistakes. No one knows all the ins and outs of the interface right away, and I am putting up this play in the hope that new players will read this and won't make the same mistake in their games. Now, you might think that mistakes like these can only happen on ***Magic** Online*, but I clearly remember a real life example. In the finals of the Dutch National Championships 2000 (yes, a long time ago), Roel Dols played his Stompy deck against Jesse Cornelissen. In the decisive game, Roel played [Albino Troll](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Albino+Troll) on turn 2, and on his next upkeep he tapped 2 mana and said "I'll regenerate my Troll." After Roel drew his card, Jesse was kind enough to point out that he had forgotten to pay the echo, so the Troll went to the graveyard. That play has been a classic in the Netherlands ever since, and it's a real life example of a "misclick."

(Win 2-1)

3-1

### Round 5: rakux

He has a Sliver deck, including hits such as [Two-Headed Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Two-Headed+Sliver) and [Sidewinder Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sidewinder+Sliver). He has good Slivers like [Psionic Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Psionic+Sliver) and [Telekinetic Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Telekinetic+Sliver) to beef them up, but the problem with the Sliver strategy is that if your good Slivers are destroyed, you are left with a bunch of random vanilla 1/1s, which will not win you the game. My deck has a lot of removal, so you can guess what I did. For game 2, I board out my [Bonesplitter Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bonesplitter+Sliver) and [Fury Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fury+Sliver), since I do not want my opponent's Slivers to improve. I keep in [Ghostflame Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ghostflame+Sliver) and [Basal Sliver](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Basal+Sliver) to leach on his Slivers, and win relatively easily.

In hindsight, I was happy with my red-black choice. Maybe playing [Gorgon Recluse](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gorgon+Recluse) instead of [Deathspore Thallid](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deathspore+Thallid) maindeck would've been better, since I lost a match to big fat green creatures, but apart from that I believe I built my deck well. I also asked Pro Tour Prague Top 8 competitors Rasmus Sibast and Quentin Martin for their opinion, as well as Hall of Famer Raphael Levy and the stealthy Jelger Wiegersma. They all agreed that red-black was the best color combination and made versions that only differed 1-2 cards from mine, which hopefully lends credit to this build.

(Win 2-0)

4-1

### Any Standard decks?

You might be wondering why I spent an entire article on Sealed Deck construction, without covering cool new Standard decks. It's almost like this was a misplaced Noah Weil's [Limited Information](https://web.archive.org/web/20061115000000/http://archive.wizards.com/default.asp?x=mtgcom/columnarchive&column=LimitedInformation) article! The reason for this is that last week there were no Constructed Premier Events on ***Magic** Online*, due to the *Time Spiral* release events. I simply had no decks to report on yet. And since MTGO was all about *Time Spiral* sealed last week, I figured this week was a good time for an in-depth sealed deck article.

![](https://media.magic.wizards.com/image_legacy_migration/magic/images/tournamentcenter/ChampsLogo06_250.jpg) However, if you want a head start on the Standard Premier Events, I can direct you to my new [deck-o-pedia thread](https://web.archive.org/web/20061115000000/http://boards1.wizards.com/showthread.php?t=732688) (down right now for maintenance, but check back soon), where you can find an overview of the Standard metagame with *Time Spiral*. Every archetype has a decklist that I personally selected out of the [State Championships Top 8 lists](/en/articles/event-coverage/2006/10-31-2006-champs-standard-map), because it is either a representative version or a particularly good-looking version. Speaking of Champs, did you know that the [top 5 most played "timeshifted" *Time Spiral* cards](https://web.archive.org/web/20061115000000/http://archive.wizards.com/default.asp?x=mtgcom/arcana/1200) were [Akroma, Angel of Wrath](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Akroma%2C+Angel+of+Wrath), [Call of the Herd](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Call+of+the+Herd), [Tormod's Crypt](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tormod%27s+Crypt), [Gemstone Mine](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gemstone+Mine), and [Disenchant](https://web.archive.org/web/20061115000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Disenchant)? If you hadn't dusted off your old versions of those cards yet, you'd better dig them up again soon.

Since this week will hold the first *Time Spiral* Constructed Premiers on ***Magic** Online*, I leave you today with a promise that next week's article will hold an abundance of cool, innovative, and interesting Standard decklist. I'm already looking forward to seeing what the online players will come up with.