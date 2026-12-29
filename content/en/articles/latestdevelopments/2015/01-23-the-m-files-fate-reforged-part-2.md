---
id: v80vstwc
kind: article
lang: en
path: /en/articles/latestdevelopments/2015/01-23-the-m-files-fate-reforged-part-2
title: 'The M Files: Fate Reforged, Part 2'
published: '2015-01-23'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    lang_detected: en
    capture_id: 727013
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    captured_at: '2016-05-03 17:50:35+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    lang_detected: en
    capture_id: 727013
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    captured_at: '2016-05-03 17:50:35+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    lang_detected: en
    capture_id: 727013
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    captured_at: '2016-05-03 17:50:35+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    lang_detected: en
    capture_id: 727013
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
    captured_at: '2016-05-03 17:50:35+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: v80vstwc
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
  page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
  lang: en
  template: drupal
  captured_at: '2016-05-03 17:50:35+00'
  capture_id: 727013
  wayback_url: https://web.archive.org/web/20160503175035id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: v80vstwc
  capture_id: 727013
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
  wayback_url: https://web.archive.org/web/20160503175035id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-fate-reforged-part-2-2015-01-23
  captured_at: '2016-05-03 17:50:35+00'
  template: drupal
  sha256: d4dc584153d0c340ada6369f990b8f3938a6d74220679d2d7d98345cafe2956b
render_recovery: []
---
![](https://i.ormos.uk/b5/69/b56930fc690389f4a31ddc6cc2f9f6adab6bb27f573708aea3383f83e7fa39fc.jpg)

Welcome back to the M Files! Frequent readers of this column will know that Multiverse is our internal database used to track *Magic* cards already printed, early in design, and everything in between. One of the duties of being a designer or developer is making occasional passes on the cards in Multiverse and leaving comments. Looking back on the file a year later provides insights to the design and development processes, and a few laughs. You'll find both here.

But first, our cast of characters.

**![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg)AF:** Aaron Forsythe—senior director of *Magic*

**![](https://i.ormos.uk/24/06/2406e2ec701d1bd5594d048381f2906d3921a5ff21cc2a17f605b56c8828a458.jpg)AL:** Adam Lee—*Magic* creative designer

**![](https://i.ormos.uk/6a/80/6a80d803ac55f825bfbbbe4c88c478598a330914ffc498d5341dfddc34f475ad.jpg)AM:** Allison Medwin—*Magic Online* editor

**![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg)AP:** Adam Prosak—*Magic* developer

**![](https://i.ormos.uk/fe/34/fe34bda5f19bc3c257197e6e13ef131ad3249ccc12e6e4a5d8ec4733970954fe.jpg)DE:** Dan Emmons—former *Magic* designer

**![](https://i.ormos.uk/a9/0c/a90c93246e1c543ad1616b44e6648d77c13eeeea6364f3d3e7fbe09ed759b875.jpg)Del:** Del Laugel—*Magic* editor

**![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg)DH:** David Humpherys—lead developer of *Fate Reforged*

**![](https://i.ormos.uk/71/7e/717ec8ea013fe26416594283aa203c8c086fe7db5bfeb02641f7c432994f20bb.jpg)EEF:** Ethan Fleisher—designer

**![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)EVL:** Erik Lauer—*Magic*'s head developer

**![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg)GSV:** Gavin Verhey—*Magic* experience designer; ReConstructed columnist

**![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)ID:** Ian Duke—*Magic* developer

**![](https://i.ormos.uk/7f/82/7f82c12d21888d98f4b1bacce004711c832de13227d4c1fa72a03be980e9664f.jpg)JS:** James Sooy—UI designer

**![](https://i.ormos.uk/e0/0c/e00c2900e4532fed44efdbc0223f486ee1518c0cf594bb289867319eeda0f043.jpg)KD:** Kelly Digges—*Magic* creative designer

**![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)KEN:** Ken Nagle—lead designer of *Fate Reforged*

**![](https://i.ormos.uk/83/86/8386d3a0352f0f9c64abd141f66759ae4107f3d1b9d039051babb58d6b05c5b3.jpg)Mago:** *Magic* designer—head designer of *Dragons of Tarkir*

**![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg)MJG:** Mark Globus—principle design for *Magic*

**![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)MJJ:** Mons Johnson—*Duel Masters* developer

**![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg)SPS:** Sam Stoddard—that's a-me!

**![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)Tabak:** Matt Tabak—editor and rules manager

**![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg)TJA:** Timothy Aten—*Magic* editor

**![](https://i.ormos.uk/bc/df/bcdf4b16b64014da6e91f4589e9d89fc4a883b0d88977709b0ce75e68e8ef0a3.jpg)TML:** Tom LaPille—former *Magic* developer; also the co-lead of *Dragons of Tarkir*

And now, we return to the M Files: *Fate Reforged*, Part 2. You can check out [Part 1 here](https://web.archive.org/web/20150123000000/http://magic.wizards.com/node/314678).

# Alesha, Who Smiles at Death

KEN 11/26/2013: Probably want CMC 2 here so it's not reanimating [Karmic Guide](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Karmic+Guide)s?

DH 12/2: Fine letting FFL tell me if this has to be CMC. This is harder than [Reveillark](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Reveillark). Had avoided CMC while it was intro pack card, but still might be worth avoiding.

TML 12/2/2013: I prefer CMC 2 if we aren't needing to sell intro packs with them.

AP 3/13/14: FFL Tested this and found it not to be an issue. Could prevent us from reprinting [Mulldrifter](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mulldrifter)s and [Siege-Gang Commander](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Siege-Gang+Commander) type cards in the future. [Hornet Queen](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Queen) is safe :)

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391787&type=card)

We normally use CMC to keep any real shenanigans from going on. We're letting players have some shenanigans with Alesha. I hope we don't regret this one in a year. \[Note: this quote flagged for possible "[Skeletons in R&D's Closet](/en/articles/latestdevelopments/2014/08-22-skeletons-in-r-ds-closet-part-3)" posterity.\]

# Humble Defector

EVL 11/12: In response, Grenade!

Mago 12/2: I like this card a lot, and I definitely think it's red.

SPS 2/22: This guy is adorable.

AP 3/13/14: My [Searing Blood](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Searing+Blood)s always work now!

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391856&type=card)

This guy was a lot of fun, in a totally top-down way. Adam Prosak points out his love for this card—and he's not kidding. When people were playing creatureless control decks in the FFL, he didn't move away from main-deck [Searing Blood](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Searing+Blood)s, he moved toward main-deck [Humble Defector](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Humble+Defector)s.

# Lightning Shrieker

KEN 8/2/2013: Used to be double strike trick. Now a Fancy [Lava Axe](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lava+Axe) design from Creative/Design meeting.

ID 8/28/13: Super fun card. It's the dream of the 4x [Lava Axe](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lava+Axe) deck in a single card :)

GSV 08/03/13: One of the few times where the shuffling on a common seems worth it for the fun game play.

DH 9/4: Love it. Well other than the shuffle part, but I can deal with it here.

DH 10/8: Would be neat if people manage to gate this in games.

DH 11/6: Would be amusing to Snicker-Snack. \[[Temur Battle Rage](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Temur+Battle+Rage)\]

AF 10/7: I like this card a lot.

EVL 11/12: I like it, but I didn't expect this common shuffler in a Dave set!

MJG 11/14/13: Awesome! It could go on bottom to cut down on shuffling.

DH 11/15: If it plays like [Lava Axe](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lava+Axe) I'm hoping you actually don't need to shuffle a lot and it won't see a ton of play. I like that you can hope to draw it again since that is also a good dream. The bottom is reasonable though. I'll think on it.

KEN 11/18/2013: This guy wins the Dragon saturation award—the only common Dragon in a small set while increasing chance of drawing a Dragon every turn.

TML 12/2/2013: I am going to slam first pick so many dragons! :)

Mago 2/17: I love this on many levels. Prefer to keep the shuffle.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391868&type=card)

David Humpherys is a man known for his dislike of shuffling, so you know this card has to be fun if he is letting it fly in one of his sets.

# Mardu Scout

KEN 10/3/2013: Added blitz since red needs two. Kind of like [Writ of Passage](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Writ+of+Passage).

DH 10/29: Making similar moving this effect to uncommon soon.

TML 10/30/2013: Wish these didn't seem like the "right" numbers. :/

DH 11/5: Added two toughness & can't block.

TML 11/5/2013: Normally we have red must attack and black can't block.

EVL 11/12: I think Tom is right, but I am not positive.

DH 11/13: fair, may need to rethink this.

DH 11/13: back to vanilla 2/1 blitz.

KEN 11/18/2013: Matching mana/blitz cost makes it ambiguous what you did, you can change your mind based on opponent's mannerisms.

DH 12/2: I've been trying to avoid it as a rule. These are the numbers we want currently though. Players need to communicate what they are doing.

DH 2/14: 1R 2/1 → RR 3/1

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391874&type=card)

[Mardu Scout](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mardu+Scout) is doing a lot of things in this set—showing off dash (called blitz in playtesting), as well as paying off some of the raid rewards in *Khans of Tarkir*.

# Temur Battle Rage

TML 10/30/2013: I hope this doesn't end up a C. Mechanic-bearing cards that end up rarely correct to play make me sad.

EVL 11/12: This card has big dreams. I think it is worth it.

DH 12/2: Believe this is a B not a C.

TML 12/2/2013: Then I am not sad. :)

KEN 2/12/2014: Just play tons of fatties and you're golden.

Mago 2/17: ^ I believe this appears in Latin on the Nagle family crest.

KEN 2/19/2014: "Fattius Castingus Plentium"

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391940&type=card)

I wish Ken Nagle led every set, if just because it would make getting great Multiverse comments easier.

# Frontier Siege

KEN 7/12/2013: New card.

KEN 7/22/2013: +1 mana.

KD 10/16: Another one that's probably too long.

KEN 7/31/2013: New design from EEF.

KEN 8/8/2013: More open-ended. Creature deals damage, creature spell cmc4+ → any source, any spell cmc4+.

DH 8/8: Neat.

KEN 8/20/2013: 3GG → 4G for more build around.

KEN 8/26/2013: This card has fans.

DH 10/9: 4G → 3G.

DH 10/16: Draw a card output becomes tokens.

DH 10/18: Might want different output to help tracking which is a concern from rare poll.

DH 10/25: Changed choice names

TML 10/30/2013: Love the reused tokens.

Tabak 11/5: Feels like the Clans ability wants more words. Is it supposed to trigger when I cast [Pyroclasm](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyroclasm)?

DH 11/18: Need to think on this some more.

Del 12/1: Confirm that [Pyroclasm](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyroclasm) + two creatures is supposed to trigger the last ability?

DH 12/2: Confirmed on [Pyroclasm](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pyroclasm) note. Added untargeted untap for a little more something on first power.

Mago 12/2: Untargeted untap feels weird; I'm not a fan.

DH 12/9: Changed first power to mana ramp since life gain felt particularly unsavage.

KEN 12/11/2013: Would like to see a bonus for 4+ damage that works in a deck with mono [Lava Axe](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lava+Axe)s (my [Rosheen Meanderer](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rosheen+Meanderer) deck).

DH 1/3: Trying a new 2nd power. Everyone gets [Chameleon Colossus](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chameleon+Colossus) activated text.

DH 1/22: Think the 2nd power is only one of these that doesn't stack. Are people liking the 2nd ability?

KEN 2/3/2014: I can use lots of 1st abilities to pay for the 2nd ability.

TJA 2/24: Removed "Choice—" from start of triggered abilities, added intervening ifs.

TJA 3/6: Adding back "ability words" for now, but keeping intervening ifs.

TJA 4/4: New template.

TJA 2/28: Changing "it fights" to "that creature fights" because of distance to antecedent.

DH 2/21: New more draconic 2nd ability. Not sure this and Dragon land are both supposed to fight but we thought it was okay at dev meeting. Assume this still fits on card. Sort of stacks now at least, not very well though.

ID 4/4: This is the least exciting of the wars IMO. Might be worth having another brainstorm on the abilities.

Del 4/21: Added "an opponent controls" to the last ability to be consistent with other fight cards. Let me know if you want to consider alternatives.

DH 4/30: Changed to fliers etbing as green rares were too good in Limited. More build around, more draconic, which I like. I removed the mana cost since that seems safe given how much more narrow this is. It still may need mana. Weird text on a green card though. Intentionally optional.

DH 5/5: Want to try first power with GG in each main phase.

Del 6/25: "an opponent controls" → "you don't control" to line up with other fight cards in the block.

KEN 6/26/2014: Secretly this is [Hornet Queen](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hornet+Queen)'s Siege.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391840&type=card)

Once again, proof about just how hard these Sieges were to develop.

# Shamanic Revelation

AF 10/7: There is a nobility to this card that [Sphinx's Revelation](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sphinx%27s+Revelation) lacks.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391918&type=card)

Aaron isn't wrong—while [Shamanic Revelation](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shamanic+Revelation) lets you draw a lot of cards, it feels like it does it in a more honest way that can be interacted with.

# Warden of the First Tree

ID 9/17/13: We don't often do permanent changes to creature (gaining keywords, etc.) without a way to mark them.

KEN 9/25/2013: Now mythic rare. Rotated the colors around. Memory issues but it plays well and team likes it.

DH 10/16: Cut a mana off all the abilities.

Tabak 11/4: I liked the aesthetics here until it was 7 mana to get eight counters. :)

DH 11/6: It used to be 8 mana. We'll see.

MJG 11/18/13: Cool card. How about 7 mana to get 7 counters?

DH 11/18: Intimidate becomes kithkin thing. Seven counters at top of pyramid now for aesthetics for some.

Del 12/1: Templated.

ID 12/17: Complicated card! Unlike [Figure of Destiny](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Figure+of+Destiny), the abilities don't get activated in order, not all change the p/t, and those that do, do so in different ways. I'd be interested in streamlining how this levels up.

DH 2/28: Ways to improve tracking?

DH 2/28: Trying something new (and old).

Del 12/1: First ability felt too weird when it was floating over the table. Switched to a spliced ability.

Del 12/1: Retemplated second ability to match C14 [Creeperhulk](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Creeperhulk).

TJA 2/18: How to phrase first ability? A simple "CARDNAME can't be blocked…" would match the third ability, but I feel like people would expect it to only last until end of turn.

Tabak 2/19: Agreed. Like spliced first ability.

TJA 2/18: Wording of P/T setting effect (since it's permanent)?

TJA 2/28: "CARDNAME's base power and toughness become 4/4"?

DH 3/6: Changed around powers again based on FFL feedback.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391954&type=card)

Earlier versions of this card didn't use the [Figure of Destiny](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Figure+of+Destiny)-ish text, and instead let you add the creature's various abilities in whatever order you wanted. We found that to be a real tracking nightmare. I mean, you couldn't just add counters because the abilities added counters. It was just never clear how large the creature was. Instead, we went with the more sensible version of the card, which is hopefully easier to play with and against.

# Whisperwood Elemental

DH 10/16: New design with lots of help from BH and AP.

DH 10/18: Currently second in the rare poll.

TML 10/30/2013: Reads like something I want to build a Commander deck around. Legendary?

DH 10/30: Sure. Doubt we want two of these in play anyhow. Hrmm nvm, that triggers his last ability when you draw your 2nd.

TML 11/8/2013: You don't have to turn the second one face up! Also, this was super miserable in Limited. Is it fun in Constructed? I'm guessing not super fun.

DH 11/13: Doesn't need to make recruits each upkeep or have these stats, but it was top 3 in rare poll. Hoping for at least a half a card here.

ID 11/13: Could be 2GG and recruit only on your upkeep? [Master of the Wild Hunt](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Master+of+the+Wild+Hunt) was a fun card.

DH 11/25: Removed the recruit on your turn. More like MotWH as requested.

DH 11/27: Only lets you flip green creatures now

TML 12/2/2013: I can't tell if this is stronger or weaker than [Master of the Wild Hunt](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Master+of+the+Wild+Hunt), but I like this direction a lot.

TML 12/16/2013: I now think that we shouldn't be turning an unbounded number of recruits over for free, even only green ones. I would prefer some kind of check on this card.

KEN 12/17/2013: Can it simply tap to recruit? Special turn face up rules can be done later when Recruit is revisited.

DH 1/14: 2GG → 3GG

DH 1/15: Slightly new design. Moving away from free big creatures. No can get back any big spells you want. Your upkeep now.

KEN 1/29/2014: Can he turn any lands face up?

KD 10/16: I have no idea what to do with "face-down creature cards." The intent seems to be that I can only turn actual creature cards face up, but I don't know how to say that.

KD 10/17: New text intended to let Gods turn face up whether they're currently creatures.

Del 12/17: What's the trigger condition that stops me from getting two creatures a turn in 2HG?

AM 1/3/14: "At the beginning of each upkeep, if it's not your turn," a la [Lighthouse Chronologist](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lighthouse+Chronologist)?

TJA 2/18: Changed to other recruit reminder text.

DH 3/6: New 2nd power to help with Crux of Fate (wrath).

DH 3/12: 4/4 → 5/5 FFL meeting.

KEN 3/13/2014: Now he goes in my Mayael Commander deck! 5/5 is kinda small there, so I'll sacrifice him to save bigger things.

DH 3/27: Changed back to opponent's upkeeps based on FFL feedback.

DH 4/2: 5/5 → 5/4

Del 4/16: In 2HG, that triggered ability triggers twice on your opponents' turn. Is that okay?

DH 4/22: Yes, fine with 2HG implications.

DH 4/23: FFL: only protects two other creatures. 5/4 → 4/4

DH 4/30: Changed sac ability again. Went with face up wording so we didn't have to splice text to avoid sac outlet loops.

Del 5/6: New ability to avoid infinite combo with [Abzan Ascendancy](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Abzan+Ascendancy) + sac outlet. Was "Sacrifice CARDNAME: Whenever a face-up creature you control dies this turn, manifest the top card of your library."

Del 5/20: Added "face-up" to the effect.

Del 7/2: "At the beginning of each opponent's upkeep," changed to "At the beginning of your end step" to prevent scaling in multiplayer.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391958&type=card)

Whisperwood was a hard card to get right. We always want to make sure to have some number of cards showing off the set's mechanics that will show up in Constructed decks, and we felt pretty confident in the Elemental, but we also didn't want it to just blow up Constructed either. As a note, we made a change pretty late to change the timing so that you would only get one token a turn, not four or more a turn in multiplayer games. Looking back on it, the card probably would've been pretty frustrating with that text.

# Wildcall

DH 10/22: Changed to X based on a MaGo suggestion. May need to kill other X spells and rethink the common green cards now.

TML 10/30/2013: Like.

KEN 11/4/2013: Mystery Hydra.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391960&type=card)

![MysteryHydra.jpg](https://i.ormos.uk/9a/8a/9a8a271aa4ffb269b3b53f3f59f079bdcf9c79e333f37a5d85ac7999f5bb0c55.jpg)

# Atarka, World Render

DH 12/9: Trying double strike for now. And 6/5 which might be too much for Limited?

TML 12/16/2013: This card failed to win me any games today. :)

DH 1/13: Gains trample to become more green. Loses a toughness so you can now maybe remove this monster.

AP 3/13/14: I've enjoyed this with Xenagos God in FFL. Pretty fun to have a splashy high mana cost combo.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391796&type=card)

Atarka and Xenagos—best friends forever. Of for at least eight months.

# Kolaghan, the Storm's Fury

DH 1/14: 5/4 → 4/5

KEN 3/17/2014: Do we like 5/5 here with "other creatures get +1/+0"? I always have to read this guy.

ID 3/28: KEN's suggestion is complicated by the fact that this triggers off of other dragons you control attacking. Which wouldn't get the bonus?

KEN 5/6/2014: Nmd, I like the card as is now.

Del 5/8: I wonder why this wording and not "attacking creatures get +1/+0 until end of turn."

Del 6/12: DH says no specific reason but leaving as is.

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391866&type=card)

Getting the *Fate Reforged* Dragons just right took a lot of work. As you might guess, we have a few Dragons in *Dragons of Tarkir*, and we needed for these Dragons to both be exciting but also to not step on the toes of those Dragons and keep them from seeing play. I think we ended up with pretty good designs, especially for the Dragon lords that fulfill all of those requirements.

# Hero's Blade

TML 10/30/2013: I'll play this with my [Honor-Worn Shaku](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Honor-Worn+Shaku)!

DH 12/11: +2/+2 → +3/+1

AL 2/7: This felt most like a Mardu ability, so I modeled it after Zurgo's blade design.

ID 3/24: Tried this in FFL and it was pretty fun. +3/+2 or some other small bonus might get it to be a fringe thing in Constructed.

AF 4/3: I'd love this to be good enough to incentivize a legend-filled Standard deck.

DH 4/4: +3/+1 → +3/+2

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391852&type=card)

It's always nice when we can print cards that incentivize people to care about something they aren't used to caring about—at least in Standard. [Hero's Blade](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hero%27s+Blade) is a really huge bonus for an Equipment, and I hope that it gives people the opportunity to play with some sweet [legendary creatures in Standard](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&type=+%5B%22Legendary%22%5D+%5B%22Creature%22%5D&format=+%5B%22Standard%22%5D).

# Crucible of the Spirit Dragon

DH 4/3: New version. Now better [Shimmering Grotto](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shimmering+Grotto). Added a mana to reusable fight from way back version.

DH 4/16: New version again. Aiming for at least half a card.

DH 4/21: Added a mana to the counter addition.

Del 4/22: New card fits.

KEN 6/9/2014: "or Ugin spells."?!

![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=391812&type=card)

Sorry, Ken—there is only so much text we can fit onto one card. This is attempting to be part of a cycle, showing off what was [Ugin's bones](https://web.archive.org/web/20150123000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=386700) in *Khans of Tarkir*, but a totally different land in *Fate Reforged*. What will this land look like in *Dragons of Tarkir*? Only time will tell.

Well, that's it for this week. Join me next week for Time Travel Week.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod/))