---
id: 88mwkj65
kind: article
lang: en
path: /en/articles/play-design/2018/05-11-the-m-files-dominaria-edition-red-gold-and-artifacts
title: 'The M-Files: Dominaria Edition – Red, Gold, and Artifacts'
published: '2018-05-11'
column_slug: play-design
column: Play Design
authors:
- slug: dan-musser-bfe6f90f
  name: Dan Musser
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    lang_detected: en
    capture_id: 1133993
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    captured_at: '2020-11-09 02:46:26+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    lang_detected: en
    capture_id: 1133993
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    captured_at: '2020-11-09 02:46:26+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    lang_detected: en
    capture_id: 1133993
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    captured_at: '2020-11-09 02:46:26+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    lang_detected: en
    capture_id: 1133993
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
    captured_at: '2020-11-09 02:46:26+00'
    rule: url.article_section
sources:
- document_id: 88mwkj65
  url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
  page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
  lang: en
  template: drupal
  captured_at: '2020-11-09 02:46:26+00'
  capture_id: 1133993
  wayback_url: https://web.archive.org/web/20201109024626id_/https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 88mwkj65
  capture_id: 1133993
  url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
  wayback_url: https://web.archive.org/web/20201109024626id_/https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-red-gold-and-artifacts-2018-05-11
  captured_at: '2020-11-09 02:46:26+00'
  template: drupal
  sha256: cf045e96c5cb4f2ae242a3a73b6e16bf2d8ef49a8c832bf284b876076f3a9eaa
render_recovery:
- code: deck_widget_requires_review
  element: a
  reason: The archived deck widget has no visible card rows. The source capture may
    contain data to recover it.
  labels:
  - Decklist
  occurrences: 1
---
![](https://i.ormos.uk/f3/01/f3018baa62f83fc23b4e59a6effc51f0b187d6cbb4a479da437621d08afa8e79.jpg)

Welcome back, denizens of Dominaria! I hope you are ready for the riveting conclusion of this installment of the M-Files (if you missed the first half, [check it out](/en/articles/play-design/2018/05-04-the-m-files-dominaria-edition-white-blue-and-black)). Here we look back at the design and development files from a year ago and share some of the more interesting, insightful, and hilarious excerpts with you all.

Making *Magic: The Gathering* cards is an extraordinarily collaborative process. All members of R&D are encouraged to make regular file passes and comment on cards. Today, those members are going to be your commentators! Click below to meet them.

## Click to Reveal

![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg) **DGH** – Dave Humphries, lead set designer

**![](https://i.ormos.uk/39/05/390500c79b7d105f628af96a891a7c678b36989106ae611cc43d5be0897a4fec.jpg) MH** – Mark Heggen, product architect\
**![](https://i.ormos.uk/5c/bf/5cbfaea6502ae9342b6d573f9edd9b8ccac53be3a0cd16066f3c4780e4e7397c.jpg) GJ** – Glenn Jones, set designer and editor\
**![](https://i.ormos.uk/19/49/1949645a01d310c86c6b0ac3edcf907cff356780740f155304fc31430b5cc543.jpg) MDT** – Melissa DeTora, play designer\
**![](https://i.ormos.uk/dd/5b/dd5b36ed5c5c918218371bda13c7064cf292be614b36fc53d9679ecd6b71588e.jpg) ELI**– Eli Shiffrin, set designer and rules manager\
**![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg) MJG** – Mark Globus, product architect\
**![](https://i.ormos.uk/a3/b8/a3b88e7d7f0d7e9bc111f4e1149c808d9a8720ad945e30ef48046e924f760e83.jpg) DOUGB** – Doug Beyer, creative lead\
**![](https://i.ormos.uk/af/ad/afad134c39a8069844fd333432659cc60d7d6b9581524321fb4ae35e443bbc9e.jpg) ALLI** – Alli Medwin, *Magic Online* editor\
**![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg) AP** – Adam Prosak, play designer  
**![](https://i.ormos.uk/e0/0c/e00c2900e4532fed44efdbc0223f486ee1518c0cf594bb289867319eeda0f043.jpg) KD** – Kelly Digges, lead writer  
**![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg) KEN** – Ken Nagle, set designer\
**![](https://i.ormos.uk/ae/44/ae44f5efd1b347b79dac49271ca1bb3fe5f3043d0369f06e99b86aa894d36fc6.jpg) ABRO** – Andrew Brown, play designer\
**![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg) EVL** – Erik Lauer, co-lead set designer\
**![](https://i.ormos.uk/4d/dc/4ddc1a5610e25bdea670cea138b2b38fc61dbeefc03c0bcaea1898697863b95a.jpg) YS** – Yoni Skolnik, set designer\
**![](https://i.ormos.uk/35/43/35438afe971b374c1becc398c36ffbc0f53d897202a99416ae4bdb18ebb4f244.jpg) JDR** – Jules Robins, designer\
**![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg) ID** – Ian Duke, Play Design lead\
**![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg) BRYAN** – Bryan Hawley, play designer\
**![](https://i.ormos.uk/39/49/3949c350f34b7a828d48a053045a7bc1cd1619c5e23b3276653cb8b0dea83f04.jpg) EEF** – Ethan Fleischer, lead exploratory designer\
**![](https://i.ormos.uk/a9/0c/a90c93246e1c543ad1616b44e6648d77c13eeeea6364f3d3e7fbe09ed759b875.jpg) DEL** – Del Laugel, editor\
**![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg) GSV** – Gavin Verhey, designer\
**![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg) MJJ** – Mons Johnson, *Duel Masters* lead developer

* * *

**Wizard's Lightning**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Wizard%27s+Lightning)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wizard%27s+Lightning)

DGH: New from KEN.

MH: Love this.

GJ: Also really enjoy this elegant card.

MDT: Great card!

ELI: Wizard Bolt and Wizard [Counterspell](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Counterspell) speak loudly to the olden days without looking strange or out of place in modern design.

*Dominaria* brought with it the exciting challenge of reimagining some of *Magic*'s most iconic cards. Ken came up with a design where you could have the original *Limited Edition (Alpha)* spell if you paid homage by controlling a Wizard. This lent the set a very classic fantasy feel while also allowing Wizard's Lighting to be a Standard-power-level callback to [Lightning Bolt](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lightning+Bolt). Genius!

* * *

**Goblin Barrage**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Goblin+Barrage)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Barrage)

DGH: Sacrifice artifact or Goblin?

DGH: Sure, let's see.

MJG: You made me laugh.

ELI: The art makes me laugh.

Here, Dave wondered if it was creatively possible to design a card that would sacrifice an artifact or a . . . Goblin?! I wonder if he was originally asking fellow designers if they preferred a card that sacrificed a Goblin *or* a card that sacrificed an artifact. When no one responded, Dave thought he would try and get away with both. As if Goblins and artifacts are functionally no different! Turns out most things are, in fact, possible.

* * *

**Fight with Fire**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Fight+with+Fire)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fight+with+Fire)

DGH: Kelly expressed a desire for a card like this, Jaya doing-damage spell that can be divided.

MJG: I like this, but I would have expected it to be uncommon.

ELI: Also feels super uncommon to me.

DGH: Moved to uncommon. Cut a mana off initial cost.

DGH: Added players to kicked part.

DGH: Increased number to push for Timmy/Tammy.

DOUGB: Timmy likes.

DGH: Changing the last to any targets.

[Fight with Fire](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fight+with+Fire) is an example of a card that was designed at the request of the Creative team. They wanted a moment to showcase Jaya and her mastery of fire spells. The reason this is so interesting is that normally the Creative team takes the card designs from the Set Design team and then finds innovative ways for them to make sense in terms of the story. This is a rare case where things actually happened in reverse.

* * *

**Valduk, Keeper of the Flame**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Valduk%2C+Keeper+of+the+Flame)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Valduk%2C+Keeper+of+the+Flame)

DGH: Added Aura onto this.

DGH: Changed upkeep to combat trigger.

ALLI: Very appealing for Commander.

DGH: Not sure this needs to scale per attachment, but people have been enjoying it.

GJ: I found the scale particularly alluring, especially for Commander.

Eli: I wouldn't look at this twice for Commander or as a build-around in general if it didn't scale.

DGH: 3/1 -> 3/2

Valduk appeared for a moment to be at risk of losing some of his coolness. Resident Commander format enthusiasts saved the day and convinced Dave to keep the scaling text. The result is a dreamy build-around for Standard *and* an appealing commander. Win-win.

* * *

**Jaya Ballard**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Jaya+Ballard)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jaya+Ballard)

DGH: New design.

ALLI: This seems so close to Chandra that if we change just the name and subtype I wouldn't blink.

AP: What's the difference between Chandra and Jaya?

KD: I'd like to see Jaya double down on either spells or red spells, differentiating her from most Chandras.

DGH: Changed based on Constructed mini team suggestions.

DGH: +2 loyalty.

Chandra has been hogging the mono-red planeswalker spotlight for so long, there was some difficulty in making [Jaya Ballard](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jaya+Ballard) distinct. Thankfully, Kelly Digges illuminated the fact that Jaya cares a bit more about spells than Chandra. Mechanically, it is quite a challenge to find non-damage-based repeatable red effects that also provide fun gameplay patterns. [Stone Rain](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stone+Rain) you, [Stone Rain](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stone+Rain) you, [Stone Rain](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stone+Rain) you just doesn't cut it these days.

* * *

**Saproling Migration**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Saproling+Migration)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Saproling+Migration)

EVL: New card. Best Buds.

DGH: Now kicks for even more buds.

KEN: Combos with sac effects, go-wide effects, and kicker-matters.

AP: I liked the Best Buds name . . .

MDT: My Best Buds are gone, noooo!

ELI: They'll always be our Best Buds in our hearts. We should probably see a doctor about that.

ABRO: Riperoni pepperoni, best buds.

DGH: 5 -> 4 to kick.

All cards need names. A design lead will normally assign card names that convey the meaning of the card in as few words as possible. As you can likely tell, [Saproling Migration](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Saproling+Migration)'s original name was Best Buds. Creating two Saproling tokens, two plants who likely were once very good plant buds long, long ago. Best. Buds. While the name seemed charming, it failed at conveying a cohesive fantasy concept. Sad Salad.

* * *

**Adventurous Impulse**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Adventurous+Impulse)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Adventurous+Impulse)

YS: I like this a lot. Strong while not giving card advantage.

DGH: I've been enjoying where this is at.

DGH: Changed from reveal to look.

DGH: People have really been liking this name

ABRO: I do love going on adventures, impulsively.

On the other hand, [Adventurous Impulse](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Adventurous+Impulse) fit the bill in every way. It conveyed the mechanical meaning of the card's design while providing the Creative team with fantastic space to develop a concept. Very few cards get the privilege of making it through every aspect of design without changing names. Quite an adventure.

* * *

**Sporecrown Thallid**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sporecrown+Thallid)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sporecrown+Thallid)

DGH: New simple lord.

ELI: Lords create some math challenges already, I'm concerned that non-square stats might add to that challenge.

DGH: 1/2 -> 2/2

DGH: Changed to pump Fungi too?! Not so simple anymore.

DOUGB: Cool! Amusingly, the "other" in the text makes it read like it's reminding you about the taxonomy of Saprolings. Not actually a problem, just cute.

ELI: Now I'm going to read this in a dry biology professor voice, thanks Doug.

First, some shorthand definitions:

*   A lord is a creature that grants a bonus to all creatures of a certain type.
*   Non-square stats mean a creature's power and toughness are not equal.

That being said, one of the rules we try to adhere to while designing cards is "Don't make people do advanced mathematics unless they really want to." Reducing unintentional battlefield complexity is generally seen as a net positive, and once [Sporecrown Thallid](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sporecrown+Thallid) gained the ability to pump a second creature type, the squaring of the stats helped immensely. To make the card more clear, it was worded such that it looked at Fungi and Saprolings separately. Doug decided this was for another reason, however.

* * *

**Multani, Yavimaya's Avatar**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Multani%2C+Yavimaya%27s+Avatar)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Multani%2C+Yavimaya%27s+Avatar)

YS: Fascinating. Tells a fun story. Will definitely try this in an *Amonkhet*-based self-mill deck.

DGH: Was exiling from the graveyard to animate a land for one turn. Now just returns for more action.

DGH: Cut a mana. Changed return condition.

DGH: Cut another mana.

DGH: Added trample per Constructed mini team.

ID: 5GG -> 4GG, per the Future Future League.

DGH: Return three lands becomes return two lands, 2G to 1G in ability.

Multani is a great example of how you can increase the power level on a stat-based creature when you have certain removal spells defining a format. The Standard environment Multani will be a part of contains [Vraska's Contempt](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vraska%27s+Contempt), [Seal Away](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seal+Away), [Settle the Wreckage](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Settle+the+Wreckage), [Cast Out](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cast+Out), and [Teferi, Hero of Dominaria](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Teferi%2C+Hero+of+Dominaria). Because these would be among the most popular answers to any particular threat, we were increasingly generous with the costs, stats, and keywords that eventually coalesced into this final package.

* * *

**Shanna, Sisay's Legacy**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Shanna%2C+Sisay%27s+Legacy)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shanna%2C+Sisay%27s+Legacy)

DGH: Changed to \*/\* per creature. Not sure we can do this at two mana? Might need to be three mana with additional text.

DGH: Added some text.

DGH: Changing situational trample, vigilance to [Soul Warden](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Soul+Warden) text, which also feels good here.

KD: Vigilance/trample text and life-gain text push this concept in very different directions—martial leader versus cleric/druid type.

DGH: Cutting extra text.

DGH: Added hexproof from Wizards.

BRYAN: That text is very narrow and could be confusing.

DEL: Could consider "can't be the target of abilities of permanents your opponents control" for clarity, though this is functionally stronger.

JDR: [Nameless Inversion](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nameless+Inversion) claims another victim.

At some point in Shanna's storied past, she was being developed with various assortments of keywords. Since Dave was trying out a bunch of different options, Kelly astutely pointed out that each of the abilities would take Shanna down disparate creative paths. With Kelly's guidance, Dave was able to choose a direction that eventually led to the protective ability you see today. Interestingly, Shanna now avoids awkward interactions with fellow resident of Dominaria [Merfolk Trickster](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Merfolk+Trickster).

* * *

**Jodah, Archmage Eternal**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Jodah%2C+Archmage+Eternal)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jodah%2C+Archmage+Eternal)

DGH: New from Sam.

ELI: Oh, I like this for Commander!

EEF: This is sweet! I love it!

DGH: Cut a mana. Lets you try to curve into the dream.

ABRO: Noting that we have the *Amonkhet* land that is 5, T: add 5 of any combination.

GJ: I like the curve dream a lot more than him being WUBRG to cast.

DGH: From 3/3 to 4/3.

Jodah is the ultimate definition of "curving into the dream." Once you untap with Jodah, literally anything is possible. That is, if you can produce all five colors of mana . . . While Jodah might not be the strongest card in terms of Standard power level, *Magic* cards need to appeal to a wide variety of players. The dream of casting any spell in the game for five mana certainly is appealing.

* * *

**Howling Golem**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Howling+Golem)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Howling+Golem)

EEF: New card by Richard Garfield.

YS: Love it!

GSV: Changed from draw step trigger to attack/block trigger at playtester feedback.

YS: Still love it!

AF: "Karn's Pet."

KEN: It's the beatdown [Temple Bell](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Temple+Bell) more so than [Howling Mine](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Howling+Mine).

DGH: Down to uncommon.

YS: This does not stop me from still loving it!

DOUGB: Seems really fun.

KEN: I, too, still like this card.

A design from the master himself. Richard Garfield, creator of *Magic: The Gathering*, took one of his original designs from *Alpha* and reimagined it for us! Just like when a musical artist remixes their own song. [Howling Mine](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Howling+Mine) 2018 by DJ Garfield. And yes, I know I am ignoring [Kami of the Crescent Moon](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kami+of+the+Crescent+Moon) . . . Also, we learn here that Yoni really, really likes [Howling Mine](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Howling+Mine).

* * *

**Weatherlight**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Weatherlight)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Weatherlight)

GSV: Now finds any legendary card!

MJG: Love the thematic ties.

DOUGB: Sweet design.

MJJ: Can this be a 4/5, beat up on [Heart of Kiran](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Heart+of+Kiran)?

KD: I would love for this to stack up against other Vehicles in Standard.

DGH: Now 4/5

DGH: Look at five cards and now finds any historic card.

The word "crew" takes on a whole new meaning when talking about the legendary *Weatherlight*. Jhoira is leading the charge this time around with friends Raff, Arvad, Tiana, Shanna, and Slimefoot. Mechanically, I find it very pleasing that each member of the *Weatherlight* crew can activate it (though some may take more work than others). The ship flying around and finding historic things to carry is another thematic home run. Functionally, [Weatherlight](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Weatherlight) and [Board the Weatherlight](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Board+the+Weatherlight) line up very well, though it took some iteration during set design for them to end up that way. Finally, rare is the moment when a card name and a set name can be one.

* * *

**Sparring Construct**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sparring+Construct)](https://web.archive.org/web/20180511000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sparring+Construct)

DGH: New from Sam.

DGH: FFL wants this to be a Construct.

ABRO: Perfect for my KARNstructed deck now!

I think Andrew suggested I include this card in the article just so he could show you the following decklist. For real, though, as far as processes are concerned, early on in development creature types are in flux and generally open to change if they can serve some goal. Andrew saw a use for this little fighting robot and asked for a type change. His wish was granted, and the rest is history.

<section class="archive-deck" data-deck id="abros_karnstruct_aggro">
<h2>Abro's KARNstruct Aggro</h2>
<div class="archive-deck-lists">
<div class="archive-deck-main" data-deck-main>
<h3>Main deck (60)</h3>
<div class="archive-deck-groups">
<div class="archive-deck-group">
<h4>Planeswalker (4)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BKarn,%5D+%5BScion%5D+%5Bof%5D+%5BUrza%5D">Karn, Scion of Urza</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Creature (33)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSparring%5D+%5BConstruct%5D">Sparring Construct</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BFoundry%5D+%5BInspector%5D">Foundry Inspector</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BChief%5D+%5Bof%5D+%5Bthe%5D+%5BFoundry%5D">Chief of the Foundry</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMerchant%5D+%5BDockhand%5D">Merchant's Dockhand</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BBomat%5D+%5BCourier%5D">Bomat Courier</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BMetallic%5D+%5BMimic%5D">Metallic Mimic</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScrapheap%5D+%5BScrounger%5D">Scrapheap Scrounger</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BScrap%5D+%5BTrawler%5D">Scrap Trawler</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BWalking%5D+%5BBallista%5D">Walking Ballista</a></li>
</ul>
</div>
<div class="archive-deck-group">
<h4>Land (23)</h4>
<ul>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSunscorched%5D+%5BDesert%5D">Sunscorched Desert</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BCrypt%5D+%5Bof%5D+%5Bthe%5D+%5BEternals%5D">Crypt of the Eternals</a></li>
<li data-quantity="2"><span class="archive-deck-quantity">2</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BGrasping%5D+%5BDunes%5D">Grasping Dunes</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BAether%5D+%5BHub%5D">Aether Hub</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BZhalfirin%5D+%5BVoid%5D">Zhalfirin Void</a></li>
<li data-quantity="4"><span class="archive-deck-quantity">4</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BSpire%5D+%5Bof%5D+%5BIndustry%5D">Spire of Industry</a></li>
<li data-quantity="1"><span class="archive-deck-quantity">1</span> <a class="archive-deck-card-name" href="http://gatherer.wizards.com/Pages/Search/Default.aspx?name=+%5BInventors%27%5D+%5BFair%5D">Inventors' Fair</a></li>
</ul>
</div>
</div>
</div>
</div>
</section>

Until next time,

Dan  
[@Daniis7](http://www.twitter.com/Daniis7)