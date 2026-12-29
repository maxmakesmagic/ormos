---
id: a6zx63e4
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/07-29-the-m-files-eldritch-moon-part-2
title: 'The M-Files: Eldritch Moon, Part 2'
published: '2016-07-29'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    lang_detected: en
    capture_id: 726963
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    captured_at: '2016-08-20 11:43:17+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    lang_detected: en
    capture_id: 726963
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    captured_at: '2016-08-20 11:43:17+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    lang_detected: en
    capture_id: 726963
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    captured_at: '2016-08-20 11:43:17+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    lang_detected: en
    capture_id: 726963
    url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
    captured_at: '2016-08-20 11:43:17+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: a6zx63e4
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
  page_key: magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
  lang: en
  template: drupal
  captured_at: '2016-08-20 11:43:17+00'
  capture_id: 726963
  wayback_url: https://web.archive.org/web/20160820114317id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: a6zx63e4
  capture_id: 726963
  url: http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
  wayback_url: https://web.archive.org/web/20160820114317id_/http://magic.wizards.com/en/articles/archive/latest-developments/m-files-eldritch-moon-part-2-2016-07-29
  captured_at: '2016-08-20 11:43:17+00'
  template: drupal
  sha256: 8b0dc5157ee2e5a7e5e1a0e6a699154d8c710e1991f22af7359b3fc876ceda70
render_recovery: []
---
![](https://i.ormos.uk/ef/17/ef17efec5fbf95a45c35414ef2edfc41c3593416561ae17d7c8055e0318094b2.jpg)

Welcome back! Frequent readers of this column will know that Multiverse is our internal database, used to track *Magic* cards already printed, early in design, and everything in between. One of the duties of being a designer or developer is making occasional passes on the cards in Multiverse and leaving comments. Looking back on the file a year later provides insights on the design and development processes, as well as a few laughs. You'll find both here.

If you'd like to have a face to put with each name, click below to reveal our cast of commenters:

## Click to reveal

![](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg)

**SPS**—Sam Stoddard, that's-a-me! Also *EMN* lead developer

![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)**KEN**—Ken Nagle, *EMN* design lead

![](https://i.ormos.uk/e0/0c/e00c2900e4532fed44efdbc0223f486ee1518c0cf594bb289867319eeda0f043.jpg)**KD**—Kelly Digges, story

![](https://i.ormos.uk/51/7b/517be19a8552863cf92ccec022dfcd5b721bdbf48d4c1c122218c7280e59d32a.jpg)**JL**—Jackie Lee, designer

![](https://i.ormos.uk/79/aa/79aa3f6b0ec8239d064b1235bef8d373790b129748e7bd8799b2a49b5c5581d8.jpg)**TJA**—Tim Aten, editor

![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg)**BrH**—Bryan Hawley, developer

![](https://i.ormos.uk/35/43/35438afe971b374c1becc398c36ffbc0f53d897202a99416ae4bdb18ebb4f244.jpg)**JDR**—Jules Robins, designer

![](https://i.ormos.uk/4d/dc/4ddc1a5610e25bdea670cea138b2b38fc61dbeefc03c0bcaea1898697863b95a.jpg)**YS**—Yoni Skolnik, developer

![](https://i.ormos.uk/19/49/1949645a01d310c86c6b0ac3edcf907cff356780740f155304fc31430b5cc543.jpg)**MDT**—Melissa DeTora, development intern

![](https://i.ormos.uk/af/ad/afad134c39a8069844fd333432659cc60d7d6b9581524321fb4ae35e443bbc9e.jpg)**AM**—Alli Medwin, digital editor

![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg)**MJG**—Mark Globus, product architect

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**EVL**—Erik Lauer, head developer

![](https://i.ormos.uk/35/bc/35bc055f7ac594ea120804b3520e30f14bd19b8cbebe751081d884fb96835d8a.jpg)**SM**—Shawn Main, designer

![](https://i.ormos.uk/c0/a9/c0a94240f34bb8dddfba6ac5e334cbf89cb606c22e021336d1e084422d82ffe9.jpg)**AP**—Adam Prosak, developer

![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)**ID**—Ian Duke, developer

![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg)**DH**—David Humpherys, development manager

![](https://i.ormos.uk/83/86/8386d3a0352f0f9c64abd141f66759ae4107f3d1b9d039051babb58d6b05c5b3.jpg)**Mago**—Mark Gottlieb, design manager

![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)**MJJ**—Mons Johnson, Duel Masters developer and FFL playtester

![](https://i.ormos.uk/89/be/89be87cd13e85cdfa6301f157dc41afff82903d838483860ee14e4361d9d5e30.jpg)**GSV**—Gavin Verhey, designer

![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)**Tabak**—Matt Tabak, rules manager

![](https://i.ormos.uk/7f/82/7f82c12d21888d98f4b1bacce004711c832de13227d4c1fa72a03be980e9664f.jpg)**JS**—James Sooy, digital designer

And with that, we continue with the second half of *Eldritch Moon*'s Multiverse comments.

**Falkenrath Reaver**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Falkenrath+Reaver)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Falkenrath+Reaver)

SPS: The mythical vanilla red bear.  
 AP: Seems like a poor mythic rare. Feels common to me. :P

This was actually a big point of contention—we'd gone so long without making a creature of this size and mana cost. The stronger the average creature got in Limited, the more red was hurting. It just couldn't get enough good two-drops, since it didn't have access to powerful evasion like flying (menace is good, but not as strong on a 2-power creature), and its decks are less likely to actually want 1/3s. Adding a 2/2 to the arsenal should help out a lot for balancing red in Limited.

* * *

**Prophetic Ravings**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Prophetic+Ravings)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prophetic+Ravings)

SPS: Now [Epiphany Storm](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Epiphany+Storm).  
 SPS: New stats.  
 SPS: Down to R to cast.  
 SPS: Grants hate now.  
 MDT: So sad. It grants hate.

*Sigh*. So, I am well known for my typos in Multiverse. If I didn't have an editor, you'd see them here too, but they catch most of them. Thanks, editors!

* * *

**Galvanic Bombardment**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Galvanic+Bombardment)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Galvanic+Bombardment)

KEN: R -> 1R. I want green's fight cards to be better than red fight cards.  
 SPS: No longer fights. Now a [New World Order](/en/articles/makingmagic/2011/12-01-new-world-order) [Kindle](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kindle).  
 SPS: Up to 3 damage.  
 SPS: Back to 2 damage.  
 SPS: Now 2R deal 3+X damage.  
 SPS: Now R [Kindle](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kindle) to only creatures.

This card started off as a red one-sided fight card, which is more interesting in Limited than most damage spells, but has the problem that it messes up the color pie. We know green doesn't have a lot of room for different removal spells in Limited, and putting one-sided fight into red means that green will have a very hard time having its cards even come close to measuring up. Leaving one-sided fight in green (at least at efficient costs) should help to keep the colors feeling different, and give green more chances at having strong removal.

* * *

**Furyblade Vampire**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Furyblade+Vampire)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Furyblade+Vampire)

*Note: This card originally got +X/+0, where X was the converted mana cost of the discarded card*

AP: I don't want to die on turn three.  
 AM: Is this meaningfully different from [Blazing Shoal](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blazing+Shoal)?  
 SPS: Well, I can't use it on an infect creature.  
 SPS: Now gets +3/+0 not based on converted mana cost.  
 SPS: Now at beginning of combat.

The original version of this card got a bonus based on what you discarded, encouraging people to discard their expensive madness spells and to cast them for cheap. For instance, the [Twins of Maurer Estate](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Twins+of+Maurer+Estate) are a lot scarier when they are giving your trample creature +5/0. But this made the card less fun when working toward delirium, and was really not fun in combination with Emrakul for gigantic turn-three attacks. We ultimately decided to both make it a set +3/+0 and also do it at the beginning of combat as a trigger (instead of an attack trigger) so you could use your [Incorrigible Youths](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incorrigible+Youths) with it.

* * *

**Incendiary Flow**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Incendiary+Flow)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incendiary+Flow)

SPS: Now [Pillar of Flame](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pillar+of+Flame) for FFL.  
 SPS: Now [Volcanic Hammer](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Volcanic+Hammer) with exile.  
 DH: Hope we don't use this name. Will be confusing with [Pillar of Flame](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pillar+of+Flame).  
 SPS: This was my name. I am sure we won't.

This started out as [Pillar of Flame](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pillar+of+Flame), since *Shadows over Innistrad* had [Fiery Temper](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fiery+Temper). But we found that red needed another generic 3-damage spell for two mana to be competitive. Ultimately, this may not be the most exciting card in the set, but it is the exact thing that red needed to be competitive.

* * *

**Impetuous Devils**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Impetuous+Devils)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Impetuous+Devils)

SPS: New card.  
 ID: Glad we found you a home, buddy!  
 BrH: This card is great. I'm glad it made it in the set.

Fun fact: this card was originally in *Oath of the Gatewatch*, but was cut for space. I played a bit of it in FFL, and was a huge fan of "trample block," so I decided to put it into *Eldritch Moon*. For this exact reason, many designers and developers like to keep a file of their cards they liked but that were cut from sets.

* * *

**Harmless Offering**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Harmless+Offering)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Harmless+Offering)

SPS: New card from hole filling.  
 MJJ: Better than it appears, as it works with creatures that you can sacrifice, *Magic Origins* planeswalkers, etc.  
 YS: How is this not strictly worse than [Altar's Reap](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Altar%27s+Reap)?  
 SPS: Down to R.  
 Mago: Because [Altar's Reap](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Altar%27s+Reap) is black and this is red. "Strictly worse" does not apply (even before the converted mana cost change).  
 Mago: This card has sparked a color pie debate. For the record, I like and support this card in red.  
 TJA: Added "target" to the creature part, because if it only targets a player, you can just run it out on turn one.  
 SPS: Back to two mana. [Altar's Reap](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Altar%27s+Reap) out of the set.  
 YS: I still don't get why a strictly worse version of a Limited common is a rare.  
 AP: I'm with Yoni on this one. This card offends me. I still would not consider playing this if it drew three cards.  
 TJA: Yoni, I assume it's supposed to be a Johnny card as opposed to red card draw at a fair rate. The "[Donate](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Donate)" part is what makes it rare, though to be fair, we don't exactly make that many Lords of the Pit anymore.  
 SPS: Up to 2R for safety. I am fine with this being a "bad" card for Johnny players. Figure out something cute to do with it.  
 Tabak: Cast this, targeting my Eldrazi Scion, sac it to pay for the spell. Profit.  
 GSV: Sweet card! Will likely end up featuring this in my article at some point. Can this be two mana? I predict a lot of people trying to have fun with this casually and a cost of three proving unwieldly. (And yes, [Donate](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Donate) cost three, but this is far more limited.)  
 SPS: Now just color-shifted donate.  
 DH: Problematic this gets rid of unwanted enchantment ([Demonic Pact](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Demonic+Pact)) where [Bazaar Trader](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bazaar+Trader) did not?  
 BrH: If by problematic you mean awesome, then yes. It's felt like a cool thing to do for a few months. You definitely feel like you're getting away with something.  
 KEN: This lets you steal something forever with [Act of Treason](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Act+of+Treason) by targeting yourself with it. Should it start with "Target opponent"? I don't like the [Bazaar Trader](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bazaar+Trader) plus [Act of Treason](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Act+of+Treason) deck because it's more powerful than doing the intended purpose of Bazaar Trading.

The original version of this card was doing too much—it gave an opponent a creature you controlled, then you drew two cards. It was kind of bending color pie, kind of being cute, and kind of trying to let you do goofy stuff. In the end, I decided to go full steam ahead on letting you do goofy stuff, and the art ended up satisfying the cute part.

* * *

**Nahiri's Wrath**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Nahiri%27s+Wrath)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nahiri%27s+Wrath)

ID: Fun with [Boros Reckoner](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Boros+Reckoner).  
 SPS: Now up to X targets. Reckoner away.

If hitting *up to* X targets instead of forcing X lets cool things happen with [Boros Reckoner](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Boros+Reckoner), I am all the more for it. The cool part about [Nahiri's Wrath](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nahiri%27s+Wrath) (and what I believe makes it mythic rare) is just how much damage it does. The playtest name, "Nuke from Orbit," I think did a lot to sell this internally. While the final name isn't quite as cute, I hope the card itself is still exciting enough.

* * *

**Bloodbriar**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Bloodbriar)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bloodbriar)

SPS: Now a sacrifice reward.  
 SPS: Down to common. No longer base trample, now a 2G 2/3.  
 SPS: Now a 2/3 and you get the counter whenever you sacrifice something.  
 Design Team Meeting: Why can't this trigger off our Clues? We want crossover with *SOI* archetypes.  
 SPS: Now any permanent.

Getting the right amount of overlap for *SOI* and *EMN* was hard for green-blue, since Clues left, so having opportunities on cards like [Bloodbriar](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bloodbriar) to tie things together was important.

* * *

**Gnarlwood Dryad**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Gnarlwood+Dryad)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gnarlwood+Dryad)

SPS: Now a G 1/1 that gets +2/+2 and mills two.  
 Mago: A second card with a delirium toughness bonus. See CG05; watch out for accidental death.  
 SPS: Now starts off with deathtouch instead of milling.  
 YS: I liked the card better when it  
 ID: I mostly agree with YS except

I'm not the only one who can typo!

This card was a little stronger than I wanted when it milled two cards. Time will show how much that change impacts how well the delirium deck does in Standard.

* * *

**Noose Constrictor**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Noose+Constrictor)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Noose+Constrictor)

SPS: Now a [Wild Mongrel](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wild+Mongrel) variant.  
 TJA: I really hope the FFL doesn't break this.  
 SPS: Same. Jerks.

And they didn't. Huzzah! But on a more serious note, I am a big proponent of finding ways to add fun cards like [Wild Mongrel](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wild+Mongrel) that aren't in Modern to the format. Some, like that one, are difficult because they have weird text on them. So I took the opportunity to make a new version without that weird text, and with a different upside.

* * *

**Foul Emissary**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Foul+Emissary)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Foul+Emissary)

KEN: I'd prefer if he gave a bonus for saccing himself (and could not care about others) for a more toolbox-y deck flow.  
 SPS: Now a 3G 3/2.  
 SPS: now a 2G 2/4.  
 DH: Weird card. Somehow expect it to say, "Whenever you sacrifice \[another\] or CARDNAME..."  
 DH: Changed in FFL meeting. Check template please.  
 SPS: Now a 1/1 that only gives you a token if you sac it.  
 TJA: Now that it's just itself, the trigger condition feels bizarrely specific.  
 BrH: Actually, looking at this card it's just a super ugly text box. I'd prefer either losing the second ability or doubling down on it (two 3/2s?) while losing the first—but not having both.  
 KEN: Prefer making two 3/2s, losing the enters-the-battlefield effect. Already have [Traverse the Ulvenwald](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Traverse+the+Ulvenwald) and [From Beyond](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=From+Beyond) to find an emerge guy.  
 YS: This card actually worked to enable a Constructed linear emerge deck. I believe that being a combination of generic value plus linear reward is the only way for this to work in Constructed.  
 MDT: I'd love for the emerge deck to hit. I still think it will with this change. This was the guy you usually sacrificed first, anyway.

We knew some of the emerge cards would work well by themselves, but thought it would also be fun to have a deck that could be based around emerge, rather than the cards just being one-offs. [Foul Emissary](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Foul+Emissary) (as well as [Matter Reshaper](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Matter+Reshaper) in *OGW*) were strong three-drops that would let people easily curve into emerge creatures with an emerge cost of seven. Beyond that, the Emissary also went a long way toward ensuring you actually had the emerge card to cast.

* * *

**Spirit of the Hunt**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Spirit+of+the+Hunt)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spirit+of+the+Hunt)

SPS: New text. Now 1GG and grants indestructible.  
 TJA: Avacyn died and became a Wolf ghost?  
 DH: This does feel a bit weird in a block with [Archangel Avacyn](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Archangel+Avacyn).  
 KEN: This wins lots of games in the Werewolf deck against everything except [Languish](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Languish).  
 DH: From the FFL meeting, can this give your team +0/+3? That would separate it from Avacyn and give a different angle vs. [Languish](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Languish).  
 TJA: Made this change.

Sure enough, this card did look too much like Avacyn. It was serving a similar goal, but in different colors. The hope was that if [Languish](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Languish) decks were everywhere, [Spirit of the Hunt](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spirit+of+the+Hunt) would offer some reasons to play Werewolves over some of the other beatdown decks in the format.

* * *

**Splendid Reclamation**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Splendid+Reclamation)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Splendid+Reclamation)

SPS: New card from MDT's team.  
 Mago: This card was in the *Shadows over Innistrad* design file for a long time.  
 SPS: Down to 3G.  
 JS: Looks like a fun puzzle for Modern Landfall.  
 KEN: If I open this, I'll try drafting all the [Dreadwaters](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dreadwaters) with it.

Maybe not exactly Modern Landfall, but this card is a pretty interesting puzzle that I can't wait to see what people do with. It's always great when we can find pretty simple lines of text that can go onto a rare that "feels" rare and also be something we haven't done before. This hit both!

* * *

**Ishkanah, Grafwidow**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ishkanah%2C+Grafwidow)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ishkanah%2C+Grafwidow)

SPS: New card from BrH.  
 KEN: Could be 0/1 with +1/+1 per Spider, or it should say "power equal to number of Spiders, toughness equal to Spiders plus 1."  
 SPS: Trying as a 3GG 2/4.  
 SM: Cute.  
 SPS: Now delirium for four.  
 SPS: Now a 3GG 4/5.  
 SPS: Now 5/5 and mythic.  
 BrH: We need a value four-drop more than a value five-drop. 2GG 3/4?  
 SPS: Trying that.  
 KEN: Why is this legendary if there's no tribal Spider reward for Commander? There are plenty of Spiders to play, just not many "Spiders have deathtouch"-like rewards for doing so.  
 TJA: "Other Spiders you control get +1/+2."  
 SPS: Now a 3GG 3/5.  
 GSV: People have been asking for a Spider lord for their Commander decks, but many will be sad if they can't play [Spider Spawning](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spider+Spawning) in it. (And perhaps [Graverobber Spider](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Graverobber+Spider) and [Nyx Weaver](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nyx+Weaver) as well.) Is there any way to get a black activation on this?  
 AM: Agree with Gavin. In addition to the three black-green Spider cards, there are also four red or red-green Spider cards and two green-white Spiders.  
 KEN: "3BB: Attacking Spiders gain deathtouch until end of turn."?  
 TJA: Now can spawn a Spider for 4B.  
 TJA: Makes three Spiders rather than four. Last ability no longer makes spider for 4B, instead causes life loss for 6B.

The original version of this card was cute, in that it entered the battlefield and cast [Spider Spawning](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spider+Spawning), then had power and toughness equal to the number of Spiders. It was cute, but we couldn't find numbers that were very satisfying. When we gave it a set power and toughness, we ended up not liking how it was going into delirium decks but counting a different thing, and being unbounded. We still liked the general shape of the card, and moved it into basically what you see today, making it legendary because of how strong multiples in a row could be.  
  
 Once it was legendary, there were calls to put a black activation onto the card so it could work as a commander—a legendary Spider was a top request on Mark Rosewater's blog for quite a while. I fought back for a bit, but ended up deciding that it was well worth it to make the greatest number of people happy. After that, it was only a matter of getting it to the appropriate power level for Standard.

* * *

**Mercurial Geists**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Mercurial+Geists)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mercurial+Geists)

SPS: Now a [Wee Dragonauts](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Wee+Dragonauts) callback.  
 SPS: Now 1/3 with +3/0.

This card was originally a 2/3 that got +2/+0. We wanted to make it something that was stronger in the Blue-Red Spells deck, as opposed to being pretty good in generic decks. The goal of the uncommon gold cards here really was to direct people into building specific decks, so we pushed it in a way that would maximize that.

* * *

**Tamiyo, Field Researcher**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Tamiyo%2C+Field+Researcher)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tamiyo%2C+Field+Researcher)

SPS: Nonland and new ultimate.  
 ID: I still don't like this ultimate. By the time you activate it, you probably have enough mana to cast any of your spells, and it doesn't help if you're out of gas. Even just adding "Draw three cards..." to the front would help me a lot.  
 SPS: Added draw three.

I have seen a lot of people question why you would need the three cards with the ultimate, but what we found (at least in Standard) was that you often didn't want to ultimate because it just didn't do enough. Throwing three cards on top of it allows people to better live the dream with the card.

* * *

**Ulrich, Uncontested Alpha**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ulrich%2C+Uncontested+Alpha)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ulrich%2C+Uncontested+Alpha)

SPS: Now fights.  
 JDR: Huntmaster had the same "which one turns over first?" mini game. It requires deep rules knowledge and feels terrible the when you first run across it. I'd rather not repeat it.  
 SPS: No longer fights his own kind.  
 TJA: Oh sure, but it'll fight Wolves? How deep is this rabbit hole?

This kind of brings up the age-old question of whether a Werewolf is a more of a Human-Wolf or a Wolf-Human. In either case, Ulrich doesn't feel like getting into the argument.

* * *

**Terrarion**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Terrarion)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Terrarion)

DH: Stronger for delirium than I tried to aim in *Shadows over Innistrad*, for trivial stuff like [Evolving Wilds](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Evolving+Wilds).  
 BrH: I've thought of this as compensation for the weaker self-mill in this set.

Bryan is right here. Delirium needed some help, and there was only so much self-mill the block wanted and only so many good designs. This card went a long way toward making Constructed and Limited work, without having as much self-mill as *SOI*.

* * *

**Lupine Prototype**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Lupine+Prototype)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lupine+Prototype)

AP: I love this card. Incredibly fun in the Future Future League.  
 SPS: Overheard in the pit, "You can't be both a Zombie ­*and* a robot—TJA".

Apparently a dead Werewolf that gets put into a robot body and reanimated brings up a *lot* of questions when Zombies and Werewolves are both a thing.

* * *

**Nephalia Academy**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Nephalia+Academy)](https://web.archive.org/web/20160729000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nephalia+Academy)

SPS: Freed up this slot for a top-down university. This may not be a great design, but I want this to end up as something that feels about right.  
 Mago: Might be too confusing with madness in the set.  
 Mago: I like the flavor nod, but this is a weird ability to have in a madness set.  
 SPS: I agree, but I like this card a lot.  
 Tabak: Definitely too late for this comment, but Mark had it right three months ago. This card is so baffling with madness.

Sometimes cards go into sets because they fit everything perfectly, and sometimes they go into sets because the lead developer likes something. Just how it goes. This card had a lot of fans in Commander players, and some Modern players around the office, so that combined with the setting was enough for me to go to bat over it.

That's it for this week. Join me next week when I talk about developing cards for Spikes.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod))