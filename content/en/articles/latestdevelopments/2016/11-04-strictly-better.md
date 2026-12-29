---
id: wqrw0nmn
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/11-04-strictly-better
title: Strictly Better
published: '2016-11-04'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    lang_detected: en
    capture_id: 735167
    url: https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    captured_at: '2022-10-11 06:45:16+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    lang_detected: en
    capture_id: 735167
    url: https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    captured_at: '2022-10-11 06:45:16+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    lang_detected: en
    capture_id: 735167
    url: https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    captured_at: '2022-10-11 06:45:16+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    lang_detected: en
    capture_id: 735167
    url: https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
    captured_at: '2022-10-11 06:45:16+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: wqrw0nmn
  url: https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
  page_key: magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
  lang: en
  template: drupal
  captured_at: '2022-10-11 06:45:16+00'
  capture_id: 735167
  wayback_url: https://web.archive.org/web/20221011064516id_/https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: wqrw0nmn
  capture_id: 735167
  url: https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
  wayback_url: https://web.archive.org/web/20221011064516id_/https://magic.wizards.com/en/articles/archive/latest-developments/strictly-better-2016-11-04
  captured_at: '2022-10-11 06:45:16+00'
  template: drupal
  sha256: db112c155d3eda2386e32adebfadf07ffbd3704208dc59762e006c45466a1fe8
render_recovery: []
---
This is one of the things I read a lot about when I set comes out—comparing one card to another and using the phrase "strictly better" or "strictly worse" to evaluate cards. Strictly betters started early in *Magic*. I mean, like, *Limited Edition (Alpha)* early. And not just the [Boon cycle](https://web.archive.org/web/20161104000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?action=advanced&output=spoiler&method=visual&set=+%5b%22Limited%20Edition%20Alpha%22%5d&name=%7C%5b%22Healing%20Salve%22%5d%7C%5b%22Ancestral%20Recall%22%5d%7C%5b%22Dark%20Ritual%22%5d%7C%5b%22Lightning%20Bolt%22%5d%7C%5b%22Giant%20Growth%22%5d), which we can easily say is not so well balanced. [Gray Ogre](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gray+Ogre) was strictly worse than [Uthden Troll](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Uthden+Troll), which is generally weaker than [Granite Gargoyle](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Granite+Gargoyle). And we also have had [Sedge Troll](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sedge+Troll) running around just in case you have some [Badlands](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Badlands). Part of the point of a collectable card game is that some cards are stronger than others, and while we don't want all of the strongest cards to appear at the highest rarities, there is a definite limit to how strong we want to make commons. When commons are too strong, it makes for Limited environments that are very "same-y," since the cards that are impacting the game each time are literally the same cards—the commons. Allowing for stronger (as a whole) uncommons, rares, and mythic rares means that the most powerful things tend to change game to game.

One of the downsides to making sets like this is that when people are reading through the set, especially early on in a preview seasons when there isn't much to compare cards to, they are often disappointed when a new card is weaker than one that already exists. Lots of comments like "This is just a strictly worse such-and-such." There are points where this has some relevance, but it's not something we spend a ton of time talking about internally. We just accept that some amount of it will happen. We do try and limit how many times we do this—people are likely going to bounce off of a set where this is the prevailing theme—but we don't try to fix them all. On the other side of the coin, if someone is proposing a stronger version of a card that is already playable in Modern or Legacy, that's usually a big red flag, but that kind of thing would get caught when testing for power level anyway. We need to make a lot of cards each year, and we just can't make everyone unique and not better or worse than every other card in existence. There are only so many card designs that fall within the correct power curve as a whole, let alone for Standard or Limited when there are additional restrictions.

# The Right Tool for the Job

For many years we printed [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt), but realistically that card was about as strong of an effect as you could get for one red mana. We also printed [Chain Lightning](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chain+Lightning) (which is very strong) in *Legends* as a variant, but then there really wasn't a lot of room left for one-mana burn spells, especially in a world where *Magic* wasn't rotating. When *Ice Age* came out, we got [Incinerate](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incinerate), which lived in Standard with [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt) for quite a time. Now, it's possible to look at [Incinerate](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incinerate) and say "Well, this isn't *strictly* worse than [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt)," but let's be honest—it is a weaker card. Sure, in a very small number of games the anti-regeneration clause will come up, but it would be hard to ever include your first [Incinerate](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incinerate) before you had already hit four [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt)s. *Magic* would be less fun if everyone got to play eight [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt)s. A few years later, we created [Shock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shock), which is strictly worse than [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt) but strong enough for most Standard environments. The nice thing about [Shock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shock) is that (unlike [Lightning Bolt](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt)) you would be not well suited to make a deck with 45 [Shock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shock)s and 15 Mountains. It gives us a lot of room to put extra riders of text on [Shock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shock) that can help out a Constructed environment.

But, those cards were made a long time ago. This probably isn't much of a revelation. Let's focus instead on a card that is much more recent and easier to talk about with regard to power level.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=386698)](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=386698)

Now, this is not exactly a strong spell. It's not a Cube all-star, it's not going to go into any Constructed decks. It exists for one reason: to be the right power level in Limited. At no point were we trying to make the best removal spell ever at five mana; we wanted one that was the right strength for the format, given all the other cards surrounding it. We already had [Debilitating Injury](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Debilitating+Injury) as the strong black removal spell, and [Rite of the Serpent](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rite+of+the+Serpent) killed anything. So we needed something in the middle that was a bit mediocre, but had some value in being an instant.

Six months later, in *Dragons of Tarkir* we printed this:

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=394571)](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=394571)

This was 2BB for a long time to try and separate it from [Throttle](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Throttle), but we pulled back late in development for Limited balance reasons. We just needed a stronger removal spell with a lot of the powerful Dragons running around.

Some people noticed this and called us out on it, but again, we knew this. Not everyone always likes when this happens, but we need to make the right cards for the right environment, and while we could have made a couple other changes to have a similar effect, it's better to make fewer changes late in development if possible.

That wasn't the end of the story, though. A year later, we reprinted this card in *Oath of the Gatewatch*:

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=407595)](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=407595)

Boy, that second black mana does a lot of work here. Two basically identical cards, but one costs three less mana, at the cost of having one black. [Grasp of Darkness](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grasp+of+Darkness) was somewhat there for Limited, but it was also there explicitly for Standard as an answer for [Archangel Avacyn](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Archangel+Avacyn), [Dragonlord Ojutai](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dragonlord+Ojutai), and [Kalitas, Traitor of Ghet](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kalitas%2C+Traitor+of+Ghet). There just isn't a way to get [Throttle](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Throttle) or [Flatten](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Flatten) to the point where people are casting it in Standard. We needed a card that was competitive in the decks we were playing in Standard, which meant cutting some mana off of what would be enough for Limited and reprinting a card from *Scars of Mirrodin*.

# A Part of the Big Picture

The thing about making *Magic* sets is that we aren't looking to make every individual card the best it can be; we are looking to make the game as a whole as fun as possible. That means modulating what the powerful things to do in Standard and Limited are. If the same things were strong year after year, it would get boring. We could spend a ton of time and words trying to get each new card to be unique and not strictly better than other cards. But then, when a new player comes in, there may not be the straightforward and simple cards running around new *Magic* sets that much, because we need to have all the cards have wonky text for the illusion of power balance over 25 years. It's important that we have the ability to make cards that have straightforward or useful text in one set and not worry about what that means for every set for the rest of time.

![Make Obsolete](https://i.ormos.uk/95/e1/95e11502392c51e39712508249e2f47f12f97e89c067dbb664079dc45fb8dc2c.jpg)

[Make Obsolete](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Make+Obsolete) | Art by [Darek Zabrocki](https://web.archive.org/web/20161104000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=+%5b%22Darek+Zabrocki%22%5d)

For Limited, we tend to have several removal spells at common per color, which means we need to do a lot of different designs. We tend to do one as the "big" removal spell (like [Sip of Hemlock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sip+of+Hemlock) or [Explosive Impact](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Explosive+Impact)) and one as the "small" removal like [Shock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shock) or [Dead Weight](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dead+Weight). We don't try to make these equal power each time; sometimes the small one is the more powerful one, and sometimes it's the larger one. A lot of that depends on what we are trying to incentivize in a format, and why we have chosen the particular spell. For example, [Sip of Hemlock](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sip+of+Hemlock) was pretty weak in *Theros* because we didn't want a super-powerful common removal spell that could kill anything being the best black common. That would've made it a bad idea to do the Voltron stuff the set was asking you do. We needed something that was strong enough that people could answer that strategy, but the card in total needed to be weak enough that it would get to the player who needed answers. At the same time, we often look to space out our removal spells between black and red so they hit different numbers. Generally, red is better at killing really small things, and black is better at large things, but sometimes the "good" red removal spell does 4 damage, which leaves black open to have the most efficient way of killing a small creature.

So, when you look at a card like [Throttle](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Throttle), know that it's not that we don't know just how strong or weak it is or that somehow [Flatten](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Flatten) is too strong of a card for us to use. It's more that we have chosen the suite of removal spells we felt made for the best Limited environment. We also like using some number of simple cards like this rather than junking them up with a bunch of text. Sure, [Throttle](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Throttle) plus scry 1 is a fine card, but we don't need that extra text there by default. We can always find, during testing, that black is a little weak and a card like [Throttle](https://web.archive.org/web/20161104000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Throttle) needs less of a boost than cutting off a whole mana.

That's it for this week. Next week, I'll be back talking about vanilla creatures.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod))