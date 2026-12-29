---
id: s75gzxnj
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/04-08-the-m-files-shadows-over-innistrad-part-1
title: 'The M-Files: Shadows over Innistrad, Part 1'
published: '2016-04-08'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    lang_detected: en
    capture_id: 727200
    url: https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    captured_at: '2022-09-29 23:51:44+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    lang_detected: en
    capture_id: 727200
    url: https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    captured_at: '2022-09-29 23:51:44+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    lang_detected: en
    capture_id: 727200
    url: https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    captured_at: '2022-09-29 23:51:44+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    lang_detected: en
    capture_id: 727200
    url: https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
    captured_at: '2022-09-29 23:51:44+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: s75gzxnj
  url: https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
  page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
  lang: en
  template: drupal
  captured_at: '2022-09-29 23:51:44+00'
  capture_id: 727200
  wayback_url: https://web.archive.org/web/20220929235144id_/https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: s75gzxnj
  capture_id: 727200
  url: https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
  wayback_url: https://web.archive.org/web/20220929235144id_/https://magic.wizards.com/en/articles/archive/latest-developments/m-files-shadows-over-innistrad-part-1-2016-04-08
  captured_at: '2022-09-29 23:51:44+00'
  template: drupal
  sha256: 1ee89b18b74a53c6659ba2aa2b10ce88c14624b2610b4845757093bae93aee08
render_recovery: []
---
It's time once again to return to the M-Files! Frequent readers of this column will know that Multiverse is our internal database, used to track *Magic* cards already printed, early in design, and everything in between. One of the duties of being a designer or developer is making occasional passes on the cards in Multiverse and leaving comments. Looking back on the file a year later provides insights on the design and development processes, as well as a few laughs. You'll find both here.

If you'd like to have a face to put with each name, click below to review our cast of commenters:

## Click to reveal

![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg)**DH**—David Humpherys, *Shadows* lead developer

![](https://i.ormos.uk/83/86/8386d3a0352f0f9c64abd141f66759ae4107f3d1b9d039051babb58d6b05c5b3.jpg)**Mago**—Mark Gottlieb, *Shadows* lead designer

![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg)**TJA**—Tim Aten, *Shadows* lead editor

![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg)**AF**—Aaron Forsythe, the big boss man

![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg)

**SPS**—Sam Stoddard, that's-a me!

![](https://i.ormos.uk/39/49/3949c350f34b7a828d48a053045a7bc1cd1619c5e23b3276653cb8b0dea83f04.jpg)**EEF—**Ethan Fleisher, designer

![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg)**BrH**—Bryan Hawley, developer

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**EVL**—Erik Lauer, head developer

![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg)**AP**—Adam Prosak, developer

![](https://i.ormos.uk/4d/dc/4ddc1a5610e25bdea670cea138b2b38fc61dbeefc03c0bcaea1898697863b95a.jpg)**YS**—Yoni Skolnik, developer

![](https://i.ormos.uk/95/14/951499aa2166025f23f1dadec10c5b834d7d69f4f919392cdf310c9250e80713.jpg)**DOH**—Dan Helland, administrator

![](https://i.ormos.uk/a3/b8/a3b88e7d7f0d7e9bc111f4e1149c808d9a8720ad945e30ef48046e924f760e83.jpg)**DB**—Doug Beyer, story

![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg)**MJG**—Mark Globus, Product Architect

![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)**ID**—Ian Duke, developer

![](https://i.ormos.uk/a9/0c/a90c93246e1c543ad1616b44e6648d77c13eeeea6364f3d3e7fbe09ed759b875.jpg)**DEL**—Del Laugel, editor

![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)**KEN**—Ken Nagle, designer

**Devilthorn Fox**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Devilthorn+Fox)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Devilthorn+Fox)

DH 1/9: New Vanilla.

SPS 6/24: Tentative flavor text: "[Ring-ding-ding-ding-dingeringeding](https://www.youtube.com/watch?v=jofNR_WkoCE)!"

TJA 7/31: ^ Please don't put that in your M-Files column. :/

Don't tell me what I can't do!

**Unruly Mob**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Unruly+Mob)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Unruly+Mob)

DH 5/22: New to file. reprint ISD. stolen from Fears.

SPS 6/24: Too angry for just one set.

This happens from time to time. When working on *Eldritch Moon*, I was looking for ways to riff on the white-black token theme in *Shadows*, and I found that [Unruly Mob](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Unruly+Mob) worked really well with all the sacrifice in *Shadows*. Dave, who was also on the team, was impressed enough that he stole the card. C'est la vie.

**Vessel of Ephemera**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Vessel+of+Ephemera)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Vessel+of+Ephemera)

DH 1/30: Trying fonts

SPS 2/1: Love it.

DH 4/2: This an okay on the board trick?

SPS 4/10: With this cost, I think so

One of the struggles for getting delirium to work in Limited was providing you with enough cards of different types to actually get you to work on diversifying your counts. While the [Fonts in *Journey into Nyx*](https://web.archive.org/web/20160408000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&name=+%5bfont%5d&set=+%5b%22Journey+into+Nyx%22%5d) were not very strong, they had enough interactions in Limited to be interesting. Here, I think we found a spot where the interactions are stronger, so I think we will be seeing them as real staples of *Shadows* Limited.

**Cathar's Companion**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Cathar%27s+Companion)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cathar%27s+Companion)

DH 2/3: New design for RW deck.

TJA 4/20: This seems really swingy. When it works, it's a gigantic blowout, but most of the time, it's just an inferior CW09. The white common 3-drops feel more distinct than the 2s, but they seem relatively redundant in terms of game impact.

EEF 5/13/15: Board complexity red-flag. The pilot may have trouble remembering this trigger.

DH 5/19: Changed targeting condition to noncreature spell.

SPS 6/24: Wuf muffin!

While this card may have been a red flag for complexity (I will admit to having misunderstood the trigger on more than one occasion—you don't have to actually target it, it turns out), we do have some budget for complex cards at common if they are making the game more fun. So this stuck.

**Angelic Purge**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Angelic+Purge)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Angelic+Purge)

Mago 7/9: New.

DH 11/13: Guessing this slot is likely to be our top15 removal card. May be hard to get it there. Probably needs to cost less and/or be an instant. Or this could move to uncommon.

Mago 11/13: The sacrifice is important to the common. Sacrifice is how white gets cards into its graveyard. (U & B have mill, B & R have discard enablers.)

Mago 12/5: This card was the sorcery every white deck would play in Limited. Changing it to instant is why there's now an instant/sorcery imbalance in white common that I wasn't able to solve before handoff.

The strange case of "making a card weaker makes it stronger." Okay, not exactly, but being a sorcery that could put a land into your graveyard was a big deal for the white decks to get delirium. We did try it as an instant for a while, but it took a lot of the fun out of the card when you would sacrifice something in response to a kill spell. It also just felt less white.

**Pious Evangel**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Pious+Evangel)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pious+Evangel)[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Wayward+Disciple)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wayward+Disciple)

BrH 1/13: This might be my favorite story in the set. It's a little weird that I'm spending white mana on the activation given that it's the cost to turn the creature black. Would prefer colorless mana.

DH 1/20: Sure I can change activation if that improves story.

While many of the basic stories of the double-faced cards were made in design, they still needed a lot of iteration in development. Even little changes like this—changing from white mana to colorless as a flavor nod—went a long way to getting the final stories to work.

**Declaration in Stone**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Declaration+in+Stone)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Declaration+in+Stone)

DH 4/7: New design. This might be too much at least in WB decks with [Anguished Unmaking](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Anguished+Unmaking). We can weaken or perhaps take off the "all other creatures" part as needed but ideally stick close to this design.

EVL 4/10: I am not sure this is a proper card for mono-white.

DH 4/14: We have Rosewater buyoff on this. It can go to WW if we want it to be weaker, less-generic, etc. Rather not go to 3-mana or an enchantment due to Sorin's card in set and Blood enchantments.

DH 5/7: Trying to give you a clue for each nontoken it hits.

It's always important to get design team buyoff when making cards that look like they may violate the color pie. Maro, for instance, doesn't like [Path to Exile](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Path+to+Exile) effects where the cost isn't real. We ended up letting this go wide because we were having some issues with there being a lot of token generation. It was so strong that we went as far as to make it so that you only get Clues when your nontokens get hit, giving white a way to break through token stalls.

Speaking of which...

**Always Watching**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Always+Watching)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Always+Watching)

GSV 5/7: This feels like it is missing something. The previous line was weird, but a little extra juice like "Your opponent can't make you sacrifice creatures" would help this work at rare to me.

YS 6/22: That last comment of Gavin's makes me think this could be a place to casually put anti sacrifice text. "Whenever an opponent sacrifices a creature, put a 1/1 flying spirit creature token onto the battlefield."

TJA 7/17: Added "nontoken," 3W -> 1WW. Now an adorable counterpart to [Intangible Virtue](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Intangible+Virtue).

DH 7/27: A little weird in context of limited but I like this as far as constructed incentives.

Originally, this enchantment had delirium with an ETB trigger of giving your team indestructible. We ended up not liking that, but we liked a lot of the other things the card did. But, as I mentioned before, we had a lot of tokens running around in Standard, and wanted to give people a reason to play nontoken decks. We reward token decks in Standard probably a bit too much, as a whole. As a result, the nontoken clause on this was added to encourage things like a Human deck that relied on actual creature spells rather than simply flooding the board wide with massive token generation.

**Seagraf Skaab**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Seagraf+Skaab)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seagraf+Skaab)

DH 4/9: This is sad now that we did 1/3 prowess in red at common.

SPS 4/10: 1/4! Precedent...

No further comment required.

But seriously, I don't expect us to match up the sizes in *Battle for Zendikar* again soon. It did some weird color-pie bending on devoid cards that we are very happy to pull back on.

**Nagging Thoughts**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Nagging+Thoughts)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nagging+Thoughts)

DH 3/20: Changed to sorcery to help werewolves.

DH 5/28: Wordiest common in set now I believe.

Getting Werewolves to work in Limited is hard. You need a lot of ways to modulate how strong passing your turn is. One way to do that is to give the Werewolves more instants, but we also have to keep there from being too many instant cantrips.

Now, this was before Constructed playtesting, so we might have ended up changing it anyway due to Jace, but Jace never got to play with this as an instant.

**Just the Wind**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Just+the+Wind)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Just+the+Wind)

EEF 1/22/14: The Quest to Make Two-Mana [Unsummon](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Unsummon)s continues!

AF 6/15: This can't have madness U? Both blue commons having 1U costs AND madness costs feels excessive.

DH 6/22: We've been wanting to swing back some power onto blue madness. We can try here.

One of the things we think about in R&D is the shapes of cards, and how easy it is to identify cards quickly. The art goes a long way, but we don’t know how much of that is going to work at card size—so when we have two madness cards with the same mana costs and madness costs, the chances of them getting mixed up is much higher. Moving [Just the Wind](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Just+the+Wind) to U as a madness cost helped out blue madness (especially in Limited), and helped to reduce the chance of people mixing the cards up in Draft or in their hand.

**Erdwal Illuminator**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Erdwal+Illuminator)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Erdwal+Illuminator)

DH 4/30: Updated wording not to multiply. I'd want two of these in play to make one investigate go to 3 clues. Not sure what wording is correct.

DH 5/7: U 1/1 -> 1U 1/3

DH 5/28: Made new trigger due to the XUU card. This could look if you've "investigated'?

DH 5/28: Changed wording due to above card. Could say if you've investigated(?), but I slightly prefer this in case you copy a clue or etc.

DH 6/12: Changed again so it isn't a delayed trigger which seems annoying to remember. Not sure I have correct/best words.

TJA 6/12: May want to try something that says "investigate" rather than spelling out the clue entering the battlefield. Will discuss with editing team.

AF 6/15: The first time you investigate each turn, investigate again.

[Erdwal Illuminator](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Erdwal+Illuminator) is there to mostly be a clue reward for Limited, but when it was straight-up doubling the numbers, it got to looking powerful for Constructed. That didn't last long, though, not even long enough to break out the [Ghirapur Æther Grid](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ghirapur+%C3%86ther+Grid)s. Adding one Clue each time did the right stuff for all the formats.

**Rise from the Tides**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Rise+from+the+Tides)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rise+from+the+Tides)

DH 11/11: Is this a card we'd be happy doing stuff in standard? It is a strong reward for doing this that requires specific answers. Cost feels about right.

SPS 11/13: Feels a little like an uncommon to me.

EVL 11/13: It looks like a nice build around worth testing to me.

DH 11/25: Think this is worth moving to uncommon.

Mago 12/2: Moved to uncommon.

EVL 1/8: this did not feel uncommon to me.

DH 1/30: Changed this to Zombies.

The original version of this made 1/1 Spirits, which was not quite splashy enough to be rare, but more than powerful enough—since you often ended up with a very unstoppable clock. Moving it to Zombies helped on both fronts.

**Welcome to the Fold**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Welcome+to+the+Fold)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Welcome+to+the+Fold)

DH 1/19: Moved to control magic variant.

YS 4/29: This may be too powerful on too many levels with ORI Jace. It can shrink 5 power creatures to control them, or madness it. I wonder if the concept can support something else, like some sort of draw spell?

DH 4/30: Changed power check to toughness check to weaken it a little.

[Welcome to the Fold](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Welcome+to+the+Fold) was the best card with *and* against Jace. That was pretty frustrating for mirrors. A slight change went a long way, while keeping it at a very similar power level when Jace wasn't involved.

**Sanitarium Skeleton**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sanitarium+Skeleton)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sanitarium+Skeleton)

DB 3/13/2015: I thought we weren't doing regeneration anymore?

DH 3/18: We are until we get a new regeneration effect we can use in black as far as I know. We did in Blood block.

DH 5/26: Spelling out a version of regen for now.

DH 5/27: Changing to indestructible based on some discussion. More words on this card than I'd like.

DH 5/28: Cutting delirium here. Don't think it is worth the words.

AF 6/15: Someone needs to explain to me again why "we" aren't doing regeneration anymore.

DH 6/16: In short, because it encompasses more things than we'd ideally want (tap, removes from combat, remove damage, sets up a shield), not nearly as egregious as Protection but similar in that way.

DH 6/17: Adding in tap to cost per AF and some cardcrafting considerations.

DH 6/22: Changing to get a bad-[Squee](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=370461) into the set for discard outlets. I assume this is okay at common, if not I can make rate worse?

Regeneration has been on the chopping block for a while. It's a great name for some ability—just not the one it is on now. After having several meetings about it, design said they were intending to kill the keyword, and would replace it with something. As *Shadows* went down the line, we didn't get a satisfying keyword replacement, but we did end up finding a good spot for this card.

**Stromkirk Mentor**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Stromkirk+Mentor)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stromkirk+Mentor)

DH 2/2: We were still missing the vampire reward common.

TJA 4/20: I'm not thrilled about playing this even in a Vampire deck; this doesn't really make me want to prioritize Vampires any higher.

DH 4/21: Seems comparable to other common rewards unless they are all too weak or you really don't like 4/2. Curving 3/2 into this has felt worth pursuing to me.

If you look at original *Innistrad*, the tribal rewards at common aren't all that strong. The goal of these isn't to be *Lorwyn*-esque in power, but instead to be the tipping point that either gets someone to draft a tribe or rewards someone who has already decided to do so. You shouldn't be forced into it the way you often were in *Lorwyn*, but it should add a lot of depth to the Draft environment as a whole.

**Sinister Concoction**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Sinister+Concoction)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sinister+Concoction)

DH 9/16: Five different costs on a common? Is that part of the appeal the "ritual" trope I assume?

Mago 9/26: Yes, that's the card's story. I need a newt, and a bat wing, and a drop of blood, and this ancient book...

MJG 10/23: Seems like the trope works fine at another rarity.

EEF 11/13/14: I like this a lot better at uncommon.

Mago 12/2: It's uncommon.

DH 1/29: Sounds like this might not work great with all of these costs and ordering costs. Any ways to keep flavor and change costs here to help out?

This was one of those cards that I really didn't like through most of design, but I am happy it is in the final file. While it is a bit silly, I think we need some number of cards like this in our sets to add texture. Things for people to really grab onto that are just fun. I'm always happy when designers fight for these kinds of cards, and when they end up making it through the whole process. As a dev lead, it can be frustrating to deal with these, since you are often trying to get things right for Limited and Constructed, and cards like this often need a very specific list of things to stay close to the trope. Hard work, but worth it.

**Triskaidekaphobia**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Triskaidekaphobia)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Triskaidekaphobia)

DH 4/29: Cutting a mana because I assume I can with no regrets.

Famous last words. (Now I hope this inclusion doesn't come back to bite me!)

**Mindwrack Demon**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Mindwrack+Demon)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindwrack+Demon)

KEN 9/23/2014: Love it, but I designed it. Also, I'm happy Demons can backfire.

DH 2/20: Changed to mill 4 instead of 5.

DH 5/22: Added trample.

A pretty early delirium card design, it did a great job of selling many of the fun things the mechanic could do. As a Constructed card, it went a long way to making something that could act as both an enabler and a reward.

**Behold the Beyond**

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Behold+the+Beyond)](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Behold+the+Beyond)

BrH 1/14: Part of me wants this to cost 3BBB and be actually 3 [Demonic Tutor](https://web.archive.org/web/20160408000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Demonic+Tutor)s stapled together.

EEF 1/22/14: I don't understand how this card increases fun in *Magic*.

DOH 3/6/15: Top down evil. It's not supposed to be fun.

Del 5/21: ^ makes me smile every time I read through the set

What else really needs to be said? If you aren't going to do top-down evil in Innistrad, where can you do it?

* * *

Well, I hope you enjoyed this trip down memory lane. I'll be back next week with red, green, gold, and colorless cards from *Shadows over Innistrad*.

Until next week,

Sam ([@samstod](http://twitter.com/@samstod))