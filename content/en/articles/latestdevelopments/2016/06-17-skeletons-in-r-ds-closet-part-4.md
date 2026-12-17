---
id: wztzc20p
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/06-17-skeletons-in-r-ds-closet-part-4
title: Skeletons in R&D's Closet, Part 4
published: '2016-06-17'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    lang_detected: en
    capture_id: 734674
    url: http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    captured_at: '2016-08-24 21:21:39+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    lang_detected: en
    capture_id: 734674
    url: http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    captured_at: '2016-08-24 21:21:39+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    lang_detected: en
    capture_id: 734674
    url: http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    captured_at: '2016-08-24 21:21:39+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    lang_detected: en
    capture_id: 734674
    url: http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
    captured_at: '2016-08-24 21:21:39+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: wztzc20p
  url: http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
  page_key: magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
  lang: en
  template: drupal
  captured_at: '2016-08-24 21:21:39+00'
  capture_id: 734674
  wayback_url: https://web.archive.org/web/20160824212139id_/http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
- document_id: wztzc20p
  url: http://magic.wizards.com/en/node/1030176
  page_key: magic.wizards.com/en/node/1030176
  lang: en
  template: drupal
  captured_at: '2016-06-22 05:02:46+00'
  capture_id: 2478270
  wayback_url: https://web.archive.org/web/20160622050246id_/http://magic.wizards.com/en/node/1030176
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: wztzc20p
  capture_id: 734674
  url: http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
  wayback_url: https://web.archive.org/web/20160824212139id_/http://magic.wizards.com/en/articles/archive/latest-developments/skeletons-rds-closet-part-4-2016-06-17
  captured_at: '2016-08-24 21:21:39+00'
  template: drupal
  sha256: c61557f4885dcd62f11f440e7e3c495ad671d122fbf236ea65efa295b32b5f06
render_recovery: []
---
Hello, and welcome to another edition of Skeletons in R&D's Closet. You can read the previous ones [here](/en/articles/latestdevelopments/2004/02-20-skeletons-in-r-ds-closet), [here](/en/articles/latestdevelopments/2011/03-25-skeletons-in-r-amp-ds-closet-part-2), and [here](/en/articles/latestdevelopments/2014/08-22-skeletons-in-r-ds-closet-part-3). This time, I wanted to do something a little different, and instead of just focusing on the broken cards that we missed, take a second to look at some of the weirder and wackier cards from *Magic*'s history. I want to try and give you a sense of what we were thinking when working on them. To find a start, I asked Twitter what cards they'd like to see.

The card I got the most questions about was [Goblin Game](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Game).

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Goblin+Game)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Game)

[Goblin Game](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Game)

D1: Could this have too many cheating and confusion issues?

D2: Call them counters instead of "objects" for clarity?

D3: Priced for casual play and I think it's fine.

D4: Shouldn't the first life loss be the number of objects he or she revealed?

D5: Shouldn't there be a cap on the number of objects? You don't want players bringing in 8,000 beads for some wacky life-gain combo deck with this card in it.

D5: Does a player lose life equal to the number he or she revealed, or equal to the total number revealed by all players? If all players, doesn't this card say, "Pay 5R. This game is a draw"?

I wish there could've been more here—but the big takeaway is that this is one of those cards that we knew as a fun casual card. We were willing to put up with the awkwardness that was involved with it, so long as it wasn't something happening at a very high rate.

Now, there were other cards we thought were casual, but kind of missed on.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Painter%27s+Servant)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Painter%27s+Servant)

[Painter's Servant](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Painter%27s+Servant)

D1: I'm not seeing the target audience for this card. Can this overwrite other colors, play up the hoser side?

D2: The target audience is [Nantuko Blightcutter](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nantuko+Blightcutter)! And [Reap](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Reap)!

D3: As long as it affects spells/other cards, I see lots of nifty (not necessarily Constructed-worthy) combo potential. If it changes to permanents only, then it's just [Shifting Sky](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shifting+Sky).

Clearly, nobody was thinking about [Grindstone](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Grindstone) on this one.

Also:

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Mind+over+Matter)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mind+over+Matter)

Mind over Matter

D1: It's a [Cadaverous Bloom](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cadaverous+Bloom), and it works with your [Winter Orb](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Winter+Orb). It's a Flood and a [Relic Barrier](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Relic+Barrier).

D2: This seemed fairly scary and annoying in playtest.

D3: Changed from 2UUU to 2UUUU. Feeling was it needed to be 4UUU or 2UUUU. Should be okay at this cost.

D3: Tested some at 2UUUU. Seems fine.

Hindsight is 20/20, etc.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Blazing+Shoal)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blazing+Shoal)

[Blazing Shoal](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blazing+Shoal)

D1: The creature-kill version could go here if we have a better black effect we like.

D2: Nervous about pitch spells that hit players ([Fireblast](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fireblast)). But it may be there are enough conditions on this that no deck that can consistently make this work for a lot of damage.

D3: Nice design, theoretically best in a weenie deck until you read the line about X being CMC. Still might be pretty good.

D4: Mountain, [Raging Goblin](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Raging+Goblin), two of these, and two [Searing Flesh](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Searing+Flesh) equals a first-turn kill. There are other cards you can use other than [Searing Flesh](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Searing+Flesh), but that's not the point. I usually hate these speed examples, but this card seems extreme. The potential for doing easy, insane amounts of damage is really high.

D5: First-turn combos are hard, but second-turn ones are pretty easy to imagine with this card.

D6: I think that the deck this creates is so inconsistent that it's okay, but we should definitely test.

D7: I played it. My deck sucked, but it could kill quickly out of left field sometimes. I believe somewhere someone will abuse the hell out of this, and we'll be sad.

D3: This card still on the table or shelved?

D5: It's still in.

D5: In our meeting today, D8 said this card would be "no problem."

D2: "No problem" in Type 2. In a world where [Erratic Explosion](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Erratic+Explosion)/[Draco](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Draco) made Top 32 in an Extended Pro Tour, this card could make it in Extended.

Cue the *Laverne and Shirley* theme song with [Blazing Shoal](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blazing+Shoal) and [Progenitus](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Progenitus). Obviously, there was no real way to know that this would work with infect, but there was clearly the idea this was a card that could work as a combo in the same way that [Draco](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Draco)/[Erratic Explosion](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Erratic+Explosion) worked. We were willing to take that kind of risk at that time—which was reasonable, considering breaking it took the better part of a decade, a then-unimagined mechanic, and a new format.

For another dangerous-looking card, I looked up the comments and found this:

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Show+and+Tell)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Show+and+Tell)

[Show and Tell](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Show+and+Tell)

D1: LOTUS VALE PROBLEM

Hmm...I have no idea what the [Lotus Vale](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Vale) problem was. Maybe that, when working on *Sixth Edition* rules, it was clear that [Lotus Vale](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Vale) would turn this into a turn-one play if it wasn't errata'd. I don't know. But in my further investigations on another card in this article, I found this:

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Summer+Bloom)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Summer+Bloom)

[Summer Bloom](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Summer+Bloom)

D1: LOTUS VALE PROBLEM

Hmm...still kind of mysterious. I assume this was a similar issue, where the proposed *Sixth Edition* rules changes would have caused problems with [Lotus Vale](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Vale), unless we made it so you couldn't use it as a [Black Lotus](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Black+Lotus). I looked up the [Lotus Vale](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Vale) problem in Multiverse, and found the tag on the following cards.

*   [Sacred Ground](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sacred+Ground)
*   [Manabond](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Manabond)
*   [Burgeoning](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Burgeoning)

So, what exactly was the [Lotus Vale](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Vale) problem? [The world may never know](/en/articles/arcana/2015/03-31-tempest-pre-mastered).

[![](https://i.ormos.uk/0d/3e/0d3eb09ed61a161d101153e932040eb4e0d1ad0fb700e9a5c3a7e5bf05af958d.jpg)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cloudpost)

[Cloudpost](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Cloudpost)

D1: Filling a hole...needs to be tested, could be good in a bad way in Constructed (could also be at urza-tron power level, which is what we're hoping for).

D1: Should this be "you control" or "in play." In play could be pretty cool in team games. If power level is not a concern, then I think we should change to that.

D1: Was uncommon, but we had one too many uncommons and a hole at common. Team hasn't talked about this decision yet. My thought was to give up on finding more instant artifacts and fill one of those holes with this. Currently the set has one common too many.

D1: Team fine with this at common (and numbers work now). Team switching to "in play." Let the team players have their fun.

D2: This would be an interesting place to use a land subtype—could make this a Lair and have it count Lairs in play. Interaction with the *Planeshift* Lairs seems okay.

D1: Team likes D2's suggestion to give this a subtype, but we don't think "Lair" is the correct one.

D1: The subtype should be something we can use in future years when

D3: When what? Changed to "Locus," which seems flavorful yet generic to me.

Sure enough, when we returned to Mirrodin, the subtype came up to help create the sixteen-Post deck in Modern! So well that we banned it.

Now, sometimes we knew cards could be a problem but left them in because they might also be cool.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Omniscience)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Omniscience)

[Omniscience](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Omniscience)

D1: In for [Future Sight](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Future+Sight).

D2: Banning [Show and Tell](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Show+and+Tell) in Legacy yet?

D1: Now at ten.

Something tells me moving it from nine to ten wasn't the thing that has kept it or [Show and Tell](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Show+and+Tell) from being banned in Legacy. But I could be wrong.

This article isn't just about the strong cards that we laughed at for years, only to see them show up as combo cards. It's also about the true weirdos that really made people do a double-take on them and give them way more attention than you would expect for cards of their power level.

[![](https://i.ormos.uk/93/f0/93f0d7915a9a4a7c9525d2bc4624ea5df9725a6c2875eafb9d8fa0f444a7cad8.jpg)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Norin+the+Wary)

[Norin the Wary](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Norin+the+Wary)

D1: Is printing a blank piece of cardboard really a good idea?

D2: Nice execution of the concept. He's scared.

D3: Should be end of turn.

D2: Agreed.

D4: Can this be a Barbarian, Warrior, or Berserker?

D5: New version, was "Haste; Whenever a player plays a spell, remove CARDNAME from the game. Return CARDNAME to play under its owner's control at end of turn."

D4: I don't get what this guy does. Also, I don't think we should have some effects that RFG \["remove from game"\] until end of turn and others that blink RFG.

D6: Are we willing to print a card this bad?

D7: When did we put the "and the little schlub can't even attack" clause on him? Did I just not see it before?

D8: Seems like this rare is pointless. Like [Chimney Imp](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chimney+Imp) bad.

D6: This is way worse than [Chimney Imp](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chimney+Imp).

D9: I love this card. Super flavorful. Looks beatdown, but is actually a wacky combo piece. Pair with anything that triggers when a creature comes into play ([Genesis Chamber](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Genesis+Chamber), [Intruder Alarm](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Intruder+Alarm), Juniper Order Convert, etc.).

D10: I vote for 2/2 so he doesn't even die to [Prodigal Sorcerer](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Prodigal+Sorcerer).

D11: I prefer 2/1 because it's a much more famous P/T (especially with a cost of R).

Speaking of famous red weirdos, [Steamflogger Boss](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Steamflogger+Boss) may be the most famous one of them all.

[![](https://i.ormos.uk/b2/11/b2111505e3cb889c1218031c6f2e7e19e991b6c68d02da9402e99c906d6f8942.jpg)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Steamflogger+Boss)

[Steamflogger Boss](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Steamflogger+Boss)

D1: Cut "R, Sacrifice a Goblin: All Splorgs gain double strike until end of turn." Added new more-serious ability: "R, Sacrifice a Splorg: All Goblins gain +2/+0 until end of turn."

D2: Awesome card! Probably broken when we make Monuments, though.

D3: I think the "useful sentence" should come first. And thank god we put [Mistform Ultimus](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mistform+Ultimus) on the bonus sheet. 4/3 haste!

D4: Are we supporting the words "erect" and "monument" or ignoring them? If "monument" is a subtype, it needs to be capitalized. If it's a card type, it doesn't. If it's a subtype, what card type is it associated with? If the answer is land, can effects that let you choose a land type let you choose monument?

D5: I would assume it would be associated with artifacts.

D6: Gah, I don't know! Smallish monument equals artifact, bigger monument equals land. I think "erect" should go, not because of tee-hee issue, but for the same reason that spells aren't "cast," lands aren't "explored," and artifacts aren't "built." Seems like you might want is, "If an ability of a Splorg you control would put a Monument into play, that ability puts two Monuments into play instead."

D3: New subtypes are created all the time. The unsupported game term is what screams "future."

D7: What is a monument?

D5: Now 3R.

D8: This is my favorite card in *Future Sight*.

D9: This is my least favorite card in *Future Sight*. I feel like this and planeswalkers play the same as terms the audience doesn't know but is "coming." The audience doesn't get the joke that this is never coming, and that's the only funny thing about it. Planeswalker on the other hand is something we're paying off in the very next set. My two cents is replace this card with something real and not just an in-joke that doesn't do anything.

D3: This isn't an in-joke. It is funny because it is visibly absurd to anyone playing *Magic*.

D10: Could publish the card, then update Oracle to eliminate the ability.

D10: Added "you control" to the first ability.

Let's just say [Steamflogger Boss](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Steamflogger+Boss) wasn't the least liked by everybody, but it sure got people talking—and I think, in that sense, it accomplished its job.

Sometimes we make cards that are really good. Sometimes we make weird cards that are much harder to evaluate. And sometimes we make cards that are just plain bad. Here is one of those:

[![](https://i.ormos.uk/c2/9f/c29f50bbdea92556ebd5aee5b2e2cb9a6258400d2fa1e94447a3a424c9c26098.jpg)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=One+with+Nothing)

[One with Nothing](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=One+with+Nothing)

D1: Bad card. The design team is split here. My side says this is going too far with the badness. Plus it works against the set's theme. The other guys say it's cool to combo it with reanimator and threshold. Putting it in for discussion purposes.

D2: While I sympathize with the "going too far with the badness" argument, I think "working against the set theme" is no different than us printing a card like [Hum of the Radix](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hum+of+the+Radix) in *Mirrodin* block. As it stands, I'd be happy to see this card in the set.

D1: This card is less like Hum and more like "G, Instant, Sacrifice all artifacts you control." It only hurts you. But anyway that's not the main argument. This is worse than [Pale Moon](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pale+Moon)!

D3: Rare?

D4: Should be rare.

D5: [Pale Moon](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pale+Moon) doesn't get you to threshold!

D1: Should be a new level of ultra-rare, such as zero per display box.

D1: Team makes it an instant to increase combo possibilities.

D6: Could be rare.

D6: Moved up to rare. Wow, this is bad (but there *are* narrow applications...).

D1: If this sees print as-is, I'm going to pound my forehead against a cement wall until I get a little scab.

D7: does that mean you like it or dislike it? I have a tough time reading you.

D8: Print this bad boy.

I for one don't think we can make a ton of [One with Nothing](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=One+with+Nothing)s, but the occasional one does great things.

Another card in the "all-time worst ever" category that I got a lot of questions about was [Search the City](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Search+the+City). Let's delve a bit into how it got there:

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Search+the+City)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Search+the+City)

[Search the City](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Search+the+City)

D1: I would prefer this remove all exiled copies of the played card. Right now this card might be impossible to fulfill (i.e. you exile two [Birds of Paradise](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Birds+of+Paradise)s and you have already one in play).

D2: That sounds fair to me.

D3: Added two mana, you get the cards, and rebuy!

D4: Confirm that the rebuy isn't supposed to be a separate ability?

D3: It could be a separate ability.

D5: Conceptually, a never-ending scavenger hunt doesn't feel right to me. Would prefer that when I win the scavenger hunt, I get a prize—not just more scavenger hunting. ([Bribery](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Bribery) has been suggested, for example.)

D4: Play/cast discussion.

D4: Confirm that the rebuy isn't supposed to be a separate ability?

D3: It could be a separate ability.

D3: I am not sure how to word it as a separate ability. My concern (with the obvious approach) is that it would enter, have exile four cards on the stack, then give you your reward (which may or may not be four cards by the end of development), then trigger resolves.

D4: Doesn't fit on a card. Need to find a way to trim some words. I think we have some options.

D4: Targets a permanent every single time. Is there a better way to do this?

D3: It no longer targets.

D3: Hunt increased to five cards, but reward changed to bribery.

D3: Changed to confiscate.

D3: Changed to time walk.

So, there you go. If you wanted to know how you get [Search the City](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Search+the+City), that's how you get [Search the City](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Search+the+City). Just as bad as (if not worse than) [One with Nothing](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=One+with+Nothing), but I think much less satisfying.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Angel%27s+Grace)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Angel%27s+Grace)

[Angel's Grace](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Angel%27s+Grace)

D1: Narrow Johnny rare?

D2: Narrow but interesting.

D3: Pretty hilarious. Might make children cry.

D1: Good with [Hurricane](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Hurricane).

D3: I no longer think this is sufficiently hilarious. Players will think this can save them from [Fireball](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fireball)s, and be confused and upset when it doesn't. I do not like it.

D4: I don't know what to make of this. Time matters.

D5: May I suggest "until the end of your next turn"?

D6: Made slightly less bad with worship rider. Not liked.

D7: Made the "[Worship](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Worship) rider" no longer prevent loss of life. Note that there's a big difference between "until end of turn" and "this turn" in that first sentence. Do you want people losing during cleanup or no? Also, [Platinum Angel](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Platinum+Angel) included "and your opponents can't win the game"—do you want that too?

D8: Intent is that life loss is prevented as well? Is that a problem? The link to [Worship](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Worship) isn't terribly important here.

D6: Added split second to this. New plan for split second is uncommon in spell colors, and rare for all colors.

D3: I reeeally like the addition of [Worship](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Worship) text here, so this card does something.

D9: How easy is this to recur?

D6: Not useless...I thought it cost 1W.

Always good to see that the department goal of "making children cry" has been taken off the list.

Testing cards is important, especially when they have risky lines of text.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Braids%2C+Conjurer+Adept)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Braids%2C+Conjurer+Adept)

[Braids, Conjurer Adept](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Braids%2C+Conjurer+Adept)

D1: Someone want to try this?

D2: Not it!

And yet, nothing bad has happened with her. Yet. (Famous last words for some future Latest Development author's retrospective.)

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Barren+Glory)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Barren+Glory)

[Barren Glory](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Barren+Glory)

D1: Why cards rather than permanents? And remember that [the Cheese](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=The+Cheese+Stands+Alone) isn't on the templating team.

D2: Updated.

D2: Moved to the main set.

D3: I liked this on the bonus sheet because it's an extrapolated card. Having something in the past makes it feel like this is a change (making it tournament-legal) we will make in the future.

D1: It's like the anti-[Coalition Victory](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Coalition+Victory). Anyway, note that the "no cards in hand" part is pretty easy to do with something like [Tolarian Winds](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tolarian+Winds). Do you want to make that an intervening-if clause so it's a little more challenging, or is this okay as is? [Warp World](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Warp+World) can take care of the permanents part, but those kinds of board-clearing effects are less common than effects that temporarily give you an empty hand.

D4: So if you have no cards in the middle of the resolution of a spell, this will trigger? I wouldn't have guessed that.

D5: This may be better than I first though...

D1: [Veiled Crocodile](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Veiled+Crocodile) is about the only case where it mattered before. If you don't want [Tolarian Winds](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tolarian+Winds) to affect this, the template is "When you control no permanents other than CARDNAME, if you have no cards in hand, you win the game."

D2: I think we are stuck with whatever the Cheese did. Although personally I like your new template better.

D6: If we're stuck with what [The Cheese Stands Alone](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=The+Cheese+Stands+Alone) did, then we have to change this card so you win the game even if you still have a token creature in play. (TCSA checks for *cards*, not *permanents*). However, there's no Oracle for *Un*\- cards, so I think we have some leeway.

D2: Gave it suggested template.

D7: This card is a real issue, and may require drastic measures.

D1: Dev changes trigger. Was "When you control no permanents other than CARDNAME, if you have no cards in hand,"

D5: We agreed to get rid of this, correct? Oh, never mind, we changed trigger time.

D8: But we're making it in the present...?

D9: Say Cheese!

Making *Un*\- cards black-bordered is serious business.

Finally, I'll leave you with a card that is definitely cool and weird, but has also seen a reasonable amount of tournament play. It certainly fits the definition of what we like for this category of cards.

[![](https://i.ormos.uk/ff/e3/ffe3438d706314a39d3fcffb24667a69ab8495d43ff24c045e425f7a2232f894.jpg)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver)

[Mindslaver](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver)

D1: Trimming a mana to push a cool design a bit

D2: Seems cheap for an artifact time walk that often lets you mess up your opponent. Not sure if we need to cost this effect aggressively for it to be "cool."

D3: Agree

D1: Team agrees this shouldn't be aggressive—and this costing isn't (since the RFG nature of it and the fact they always get at least one more turn makes it essentially impossible to abuse).

D1: Adding one mana to make sure it isn't inflationary.

D4: Wow, that seems like a mistake. This is/was a fun, cool card at six, and nowhere near Constructed power. I mean, if this *was*, in fact, inflationary or in danger of seeing real play, then sure bump it up. But why beat Johnny with a nerf stick when we don't have to?

D1: Going back to six.

In hindsight, I am very glad we went with a converted mana cost of 6. This is the kind of card that is fun if you are going out of your way to do it, and the easier it gets to do, the less fun it is.

That's it for this week. I hope you enjoyed this look back at memory lane as much as I did. I'm sure there will be another one of these articles in the future, perhaps just going over the cards with Multiverse comments like this:

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Windfall)](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Windfall)

D1: Try this in the same deck with [Time Spiral](https://web.archive.org/web/20160617000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Time+Spiral) and free discard effects.

D2: Was on list. Never tested.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod))