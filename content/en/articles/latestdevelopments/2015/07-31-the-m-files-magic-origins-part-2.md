---
id: wz8mbb8z
kind: article
lang: en
path: /en/articles/latestdevelopments/2015/07-31-the-m-files-magic-origins-part-2
title: 'The M Files: Magic Origins, Part 2'
published: '2015-07-31'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    lang_detected: en
    capture_id: 727112
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    captured_at: '2016-04-25 23:13:49+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    lang_detected: en
    capture_id: 727112
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    captured_at: '2016-04-25 23:13:49+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    lang_detected: en
    capture_id: 727112
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    captured_at: '2016-04-25 23:13:49+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    lang_detected: en
    capture_id: 727112
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
    captured_at: '2016-04-25 23:13:49+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: wz8mbb8z
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
  page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
  lang: en
  template: drupal
  captured_at: '2016-04-25 23:13:49+00'
  capture_id: 727112
  wayback_url: https://web.archive.org/web/20160425231349id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: wz8mbb8z
  capture_id: 727112
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
  wayback_url: https://web.archive.org/web/20160425231349id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-magic-origins-part-2-2015-07-31
  captured_at: '2016-04-25 23:13:49+00'
  template: drupal
  sha256: 70fb3f704ccebf805f7a8f5e57add49faa4605895b58758a31ba6099dfd68064
render_recovery:
- code: unsupported_link
  element: a
  target: file:///E:/WotC%20Work%20Files/!%20WIP/magic.wizards.com/content/magic-duels
  reason: The archived link uses a URL scheme outside HTTP and HTTPS. The preview
    kept its text.
  labels:
  - 'Magic Duels: Origins'
  occurrences: 1
---
![](https://i.ormos.uk/92/5a/925a436a3c4ff3b9c0bcbbc9dd3e76efc6b8f3e59a02c65d1e6138b8c316ba86.jpg)

Welcome back to the M Files on *Magic Origins*! We left off last time in the section of black cards, so it's time to get to red.

But first, our cast of characters:

**![](http://media.wizards.com/2015/images/daily/) SM:** Shawn Main, *Magic Origins* lead designer

**![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg) SPS:** That's a me! *Magic Origins*'s lead developer

**![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg) MJG:** Mark Globus, game design architect

**![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg) AF:** Aaron Forsythe, the big boss man

**![](http://media.wizards.com/2015/images/daily/) EEF:** Ethan Fleisher, designer

**![](https://i.ormos.uk/fe/34/fe34bda5f19bc3c257197e6e13ef131ad3249ccc12e6e4a5d8ec4733970954fe.jpg) DE**: Dan Emmons, former designer

**![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg) AP**: Adam Prosak, developer

**![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg) TJA**: Tim Aten, editor

**![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg) BrH**: Bryan Hawley, developer

**![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg) KEN**: Ken Nagle, designer

**![](https://i.ormos.uk/95/14/951499aa2166025f23f1dadec10c5b834d7d69f4f919392cdf310c9250e80713.jpg) DOH**: Dan Helland, design coordinator

**![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg) ID**: Ian Duke, developer

**![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg) DH**: David Humpherys, development manager

**![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg) MJJ**: Mons Johnson, duel masters development manager

**![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg) GSV**: Gavin Verhey, Reconstructed columnist and designer

**![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg) Tabak**: Matt Tabak Rules manager and *Magic Origins* lead editor

**![](https://i.ormos.uk/a9/0c/a90c93246e1c543ad1616b44e6648d77c13eeeea6364f3d3e7fbe09ed759b875.jpg) DEL**: Del Laugel, lead editor and manager

**![](https://i.ormos.uk/bc/df/bcdf4b16b64014da6e91f4589e9d89fc4a883b0d88977709b0ce75e68e8ef0a3.jpg) TML**: Tom LaPille, former developer

**![](http://media.wizards.com/2015/images/daily/) GT**: Gerry Thompson, former development intern

**![](http://media.wizards.com/2015/images/daily/) NMD**: Nick Davidson, principal designer, digital R&D

**![](https://i.ormos.uk/36/f7/36f721b7d86cd6baa42e539d43b8e75e0b0213a5a1b8570f547b0e9cfc889867.jpg) MARO**: Mark Rosewater, head designer and the set's advisor

**![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg) EVL**: Erik Lauer, head developer

**![](https://i.ormos.uk/83/86/8386d3a0352f0f9c64abd141f66759ae4107f3d1b9d039051babb58d6b05c5b3.jpg) MaGo**: Mark Gottlieb, design manager

* * *

# Red

**Firefiend Elemental**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Firefiend+Elemental)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firefiend+Elemental)

SM 9/30/13: Was the adorable 4R 3/1 veteran 3 uncommon, becomes the less-swingy 4R 3/2 veteran 2 common.

NMD: 10/7/13: Well, he was originally 3R 1/1 veteran 4. But that's far too adorable.

SM 10/9/13: Yes, our brains would explode from the adorableness.

SPS 1/8: Trying numbers that are a little different.

SPS 1/24: Now a 2/3

SPS 2/3: Now a 3R

SPS 3/17: Back to a 2/2. Was too strong as a veteran.

SPS 3/27: Now a 3/2 RW Auras/veteran.

SPS 7/23: Now a 3/1.

SPS 9/19: Now 3/2 renown 1.

This card was hard to get right. It started off as "Man of Impeccable Timing" and the gag was that he was very weak, but if you could get in just once (perhaps with his impeccable timing), then he was great. The problem is that cards with that kind of delta are not very fun at common, and not very fun at all. We kept playing around with numbers that would make it work with renown 2, but found that the 3/2 haste version and renown 1 was just the more fun version.

> * * *

**Titan's Strength**

Del 7/14: Welcome to evergreen status, scry!

This was the first reprint with scry I put in the set. I had been toying with trying to find the right red combat trick, and this one worked perfectly.

> * * *

**Goblin Piledriver**

[![](https://i.ormos.uk/3d/d7/3dd7daa8697cceef7ad8cd53314e19817cc1c8a7c447665ab0f4d423740c45ff.jpg)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Piledriver)

SPS 2/24; Trying this out. May be the only protection card in the set, if it makes it to print. Could also reprint removing pro-blue. Probably does very good things for Modern, though.

ID 3/13: Might be worth having FFL sketch out what the Modern Goblins deck looks like, just to double check.

AP 3/27/14: There is an existing Modern Goblin deck that is not that strong. I'm fairly certain that reprinting this won't cause a serious issue. Shared Animosity is the current payoff.

Mago 4/7: Protection?

EVL 4/15: Maybe this is what Modern Goblins needs. :)

This card was tried in core sets before, but protection kept killing it. But, as protection from color looked to be on the outs, and with core sets going away, I made it my mission to get this to print! I hope you like it.

> * * *

**Scab-Clan Berserker**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Scab-Clan+Berserker)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Scab-Clan+Berserker)

SM 11/10/13: Needed a cheap red veteran.

SPS 2/24: Up to 3 mana and now has haste. Damage up to 2, but only counts non-creatures.

ID 6/12: Yum, yum, break out the library paste!

An earlier four-mana version was interesting, but not usually large enough to get by, and too late to do much. The three-mana version was less powerful against every deck, since they can still cast blockers, but better positioned against spell-heavy decks. Seemed right for a Gruul card.

> * * *

**Molten Vortex**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Molten+Vortex)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Molten+Vortex)

SM 12/9/13: Updated Seismic Assault.

ID 2/15: Excited to have a fixed version of this appealing effect, however the numbers end up.

SPS 4/3: Down to R to cast.

TML 4/28/2014: These numbers are appealing. I think this is in a good spot if it's workable here.

MJJ 6/18: This + Aggressive Mining seems like a thing.

ID 7/3/14: Or with the [TimTwister](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=TimTwister).

Seismic Assault is a great card, but RRR is a little too hard to cast, and its activation cost is a little cheaper than we wanted for Standard. The design handoff was a 2R enchantment that cost R to activate, but I bumped it down to R, which made the card feel like it was in a spot more comparable to Seismic Assault.

> * * *

**Enthralling Victor**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Enthralling+Victor)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Enthralling+Victor)

SPS 4/4: New card. Needed to replace Scorched Rusalka.

SPS 4/7: There was too much pinging. Now a guy who gains control of other creatures, but just small guys.

GT 4/17: Should this have the ability to give himself haste?

DH 7/3: This is cute.

TJA 8/20: Oh, Victor! I'm a married woman! \*blush\*

SPS 10/13: Changing to Human Warrior. Human Hunk not yet a supported creature type.

TJA 10/20: I hear he's being recruited for the Abzan clan.

Enthralling Victor was the playtest name, but when the art came back, he quickly picked up Victor as his actual name. We were amused enough by the idea that his name was Victor, not that he was a victor, that we left it on. Sometimes, things just work out.

> * * *

**Magmatic Insight**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Magmatic+Insight)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Magmatic+Insight)

SPS 4/1: New card.

DH 7/3: Greedy players can lose some games with this.

SPS 8/18: Moving to uncommon.

I began wanting Tormenting Voice in this slot, but the card was in KTK, and I couldn't use cards from that block, so it would need new art. Then the card was added to DTK, which really put it over the line. I looked for a new card to take up the slot. I knew R, discard a nonland to draw 2 would probably be way too crazy for eternal formats, so trying it out with land was the next step. Although I liked the effect, Dave was right that leaving it at a common was probably asking for too many players to take a risk in Limited games, and losing as a result.

> * * *

**Skyraker Giant**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Skyraker+Giant)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skyraker+Giant)

SPS 6/9: New card. Didn't want the spider.

BrH 7/22: It's super weird to me that we have both 3G 4/3 and 3R 4/3 reach.

SPS 7/28: Down to 4/2. Also, the 3G 4/3 is deaaaad.

SPS 8/21: Now to 4/3.

Del 11/5: How did reach get on a red card in the core set? \*link to R&D wiki entry for color pie\*

SPS 11/6: Development is interested in putting reach in Red's color pie. This is testing the waters.

When we were discussing the addition of prowess and menace to the keyword lists, one thing that came up was that red might want the ability to have some reach, so it can have more points of interaction than just removal. I started off with Needlepeak Spider, but as creative pointed out, putting reach in red seemed fine, but it made less sense to move the Spider creature type as well. I liked the idea of red reach differing from green in that it has a higher power than toughness, so it works differently.

Will this stick? Who knows, but I (for one) hope so.

* * *

# Green

**The Great Aurora**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=The+Great+Aurora)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=The+Great+Aurora)

SPS 3/20: New card from hole filling.

MR 4/02/14: Very red effect, but flavor's so awesome we can probably stretch it. Having the land effect helps.

SPS 7/3: Removing the life gain. Hopefully the game actually ends.

SM 7/20: Cool.

Flavor can go a long way to justifying a card's text. Having a card for such a pivotal event in the *Lorwyn* storyline was great, and this design just felt right.

> * * *

**Gaea's Revenge**

\[Gaea's Revenge\]

BrH 8/11: Sam, you're a kind and benevolent soul, giving us peons such a champion against our UB overlords.

In our FFL, blue-black control decks were very strong, and Gaea's Revenge gave a lot of other decks that were struggling the tools to fight it—which is how the card worked from the beginning.

> * * *

**Wild Instincts**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Wild+Instincts)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wild+Instincts)

SPS 2/14: Instant Prey Upon instead of old Prey Upon.

KEN 3/12/2014: For *Magic Duels: Origins*, this would be nice if Nissa could cast it. Prey Upon feels very Garruk. Garruk has black spells now for killing things.

SPS 3/25: Now a sorcery but adds +2/+2.

Elves was a challenging archetype for *Origins* because green's fight cards don't work well with them. It meant that this card was really, really good in some of the green decks, and really, really bad in others. That's usually good for removal, but when green really only gets one piece, it kind of needs to be more general. Giving a bonus of +2/+2 was enough to ensure that all green decks could play it, and that every green deck in Limited had enough removal to work with.

> * * *

**Undercity Troll**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Undercity+Troll)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Undercity+Troll)

SPS 1/24: Wolfir Avenger was a little stronger than I was happy with.

SPS 3/27: Now up to 3 to regen.

KEN 4/14/2014: Should we just make regen be "2G: CARDNAME gains indestructible until end of turn."?

SPS 8/24: Down to 1G to regen.

SPS 9/5: 2G to regen, but 1G to cast.

Regeneration is something that we talk a lot about as an evergreen keyword. It is weird, because the flavor doesn't totally make sense to new players. The thing isn't regenerating from the dead, it's not dying at all. We already have a keyword for that—indestructible. We talk every once and a while about killing it, but the fact that the flavor of the name regenerate on a Troll or a Skeleton makes more sense than indestructible, as well as the game play interactions, have kept it alive for this long.

> * * *

**Dwynen's Elite**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Dwynen%27s+Elite)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dwynen%27s+Elite)

SPS 4/15: New card.

SPS 9/5: Now G to get an Elf.

SPS 10/8: Trying as a new thing. Now a 2/2 that makes a 1/1 if you have another Elf.

The original version said 'whenever CARDNAME or another non-token Elf enters the battlefield under your control, you may pay 1G. If you do, get a 1/1 Elf." It wasn't doing much, so we moved it down to G, and it was suddenly really busted. Cute, but we didn't exactly need to make the Legacy/Modern Elf decks that easy. The new version is better in the Standard beatdown versions, and might even hold a place in the Eternal formats.

> * * *

**Conclave Naturalists**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Conclave+Naturalists)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Conclave+Naturalists)

SPS 4/3: New version of Stomphowler, since that card has a bad trigger.

I am a huge fan of Indrik Stomphowler, but the trigger it had both wasn't a "may" and could target your own stuff, which was not what we wanted. So, instead, we made up this new version that is just an all-upside version of Indrik Stomphowler. Hooray for progress.

* * *

# Artifacts

**Alhammarret's Archive**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Alhammarret%27s+Archive)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Alhammarret%27s+Archive)

SPS 4/28: Hole-filling result.

Tabak 4/28: Is this supposed to not affect costs, draw step on purpose? I assume yes, but the template to do that is awful. See also: Boon Reflection, Thought Reflection.

KEN 4/29/2014: We miss you, Sphinx's Revelation!

MJG 5/15/14: Fun!

SPS 6/19: Making legendary to start. Having two in play was SOME GOOD.

KEN 7/14/2014: This seems dangerous with something like looters, to find it and discard excess copies. Putting "pay X" makes it fair but takes it out of Constructed?

SPS 7/16: This has problems on *Magic Online* with the current wording. May need it to just skip the first draw on your turn à la Chains of Mephistopheles. I can't wait to read this line in a future M Files.

SM 7/20: How does this replacement effect interact with my opponent's Poisoned Cure?

SPS 8/7: Poorly.

Presented without comment.

> * * *

**War Horn**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=War+Horn)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=War+Horn)

TJA 11/13: ORI-flamme. :B

Also Presented without comment.

* * *

# Land

**Foundry of the Consuls**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Foundry+of+the+Consuls)](https://web.archive.org/web/20150731000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Foundry+of+the+Consuls)

SM 12/13: Replacing gizmo factory.

SPS 1/1: Updating to Thopters w/ highflying.

SPS 2/6: Thopters can now block ground guys.

KEN 2/12/2014: Do we want control decks playing no threats except this? I suppose that's better than winning with Elixir of Immortality.

Tabak 2/17: I'm now imagining decks whose win condition is animating Elixir of Immortality and beating you in the face with it.

SPS 2/27: Now sac, but you get two Thopters.

KEN 5/12/2014: Proud to serve "protect the Planeswalker" duty.

The original version was more to activate, made one Thopter, but didn't sacrifice. That both made the FFLers nervous because of how strong it looked, and the less power-level savvy people unhappy with how weak it looked. Not a great spot to be in. Instead, we moved it to a sacrifice, but gave you a bigger board presence—something that made both groups happier.

* * *

That's it for this week. Join me next week for more tales of *Magic*'s development.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod/))