---
id: e1axf511
kind: article
lang: en
path: /en/articles/latestdevelopments/2009/08-07-meet-the-exiled
title: Meet the Exiled
published: '2009-08-07'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: tom-lapille-059233bf
  name: Tom LaPille
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    lang_detected: en
    capture_id: 728505
    url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    captured_at: '2022-10-07 13:59:14+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    lang_detected: en
    capture_id: 728505
    url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    captured_at: '2022-10-07 13:59:14+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    lang_detected: en
    capture_id: 728505
    url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    captured_at: '2022-10-07 13:59:14+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    lang_detected: en
    capture_id: 728505
    url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
    captured_at: '2022-10-07 13:59:14+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: e1axf511
  url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
  page_key: magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
  lang: en
  template: drupal
  captured_at: '2022-10-07 13:59:14+00'
  capture_id: 728505
  wayback_url: https://web.archive.org/web/20221007135914id_/https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
- document_id: e1axf511
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/50
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/50
  lang: en
  template: aspx
  captured_at: '2014-05-24 16:37:01+00'
  capture_id: 623179
  wayback_url: https://web.archive.org/web/20140524163701id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/50
- document_id: e1axf511
  url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-07
  page_key: magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-07
  lang: en
  template: drupal
  captured_at: '2021-12-08 19:38:39+00'
  capture_id: 728524
  wayback_url: https://web.archive.org/web/20211208193839id_/https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-07
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: e1axf511
  capture_id: 728505
  url: https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
  wayback_url: https://web.archive.org/web/20221007135914id_/https://magic.wizards.com/en/articles/archive/latest-developments/meet-exiled-2009-08-06
  captured_at: '2022-10-07 13:59:14+00'
  template: drupal
  sha256: 58bdf41f6a73c14e33e0972db9009201d593aa052bd3fc54c1573925f1eb4f20
render_recovery:
- code: image_without_source
  element: img
  reason: The preview omitted the image because it had no usable source address.
  occurrences: 1
---
This week was Johnny Week on Daily MTG, but it's also my last chance to tell you about the development of this year's installment of the *From the Vault* series, *From the Vault: Exiled*, before its presale at Gen Con. To give you a proper introduction to *From the Vault: Exiled*, I arranged to swap theme weeks with the upcoming Exiled Week (which, although it is about more than just *From the Vault: Exiled*, is when I would normally talk about this boxed set). My article about developing for Johnny is on its way!

![](https://i.ormos.uk/89/3c/893c026e13574be8db2d6a844ab6365578dc7f497b37fb856d7ad8da3e1305da.jpg)  

*From the Vault: Exiled* contains fifteen cards that have been banned or restricted at some point. You might guess that many of these cards have not been printed in quite a long time or that some of them would be very powerful, and you'd be right. However, that wasn't good enough for us, so eight of them have never-before-seen art. I'll show you some of that art today. *From the Vault* sets are printed in the current card frame using a special foiling process that is unique to the series. Eight of the cards have never before been printed in the current card frame, and seven of those have never previously been printed in foil.

Every card in *From the Vault: Exiled* has been banned or restricted in a **Magic** tournament format. I could write an entire article about the stories behind these bannings and restrictions, and in some cases later unbannings and unrestrictions. Those who purchase their own copies of *From the Vault: Exiled* will find that article on the insert that comes inside the box. This is Latest Developments, so here I'll be talking about the **Magic** development lessons taught by each of the fifteen cards we chose to include. I'll go in alphabetical order. Here we go!

[Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance)

[Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance) has showed that even one copy of a sufficiently powerful card can warp games in formats with powerful tutoring effects. Multicolored control decks were among the best decks in Vintage for a long time. One of the reasons they were so strong is that if an aggressive creature deck got ahead of them, all they had to do to catch up was find their single [Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance) with one of their myriad tutoring effects. This meant that any creature deck had a massively uphill battle to fight, which had an oppressive effect on the format. Good players simply played control decks rather than expose themselves to getting [Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance)d out of games.

[Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance) has been printed in foil in the new card frame before, but this time we chose to give it entirely new art. Here it is!

![](https://i.ormos.uk/57/4d/574d55cfd8def50c47007a14c57d0b55f537f8672df36ba7826c46f8b201e47a.jpg)  

[Berserk](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Berserk)

Early **Magic** developers systematically overestimated creatures and underestimated spells. One manifestation of this is the fact that [Berserk](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Berserk) was on the very first restricted list in 1994, but [Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance) was unrestricted until 1995. This seems hardly fair to me; I can't imagine a healthy format that contains four [Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance)s, but [Berserk](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Berserk) has caused no problems since its unrestriction. Now [Berserk](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Berserk) has been released from the restriction it languished in for years, and it's legal to play four copies of this awesome foil version in Vintage.

![](https://i.ormos.uk/7f/0e/7f0eadd715cdc7fbe60b0ec8f04f69d977665eecd3441844a5b5fb2211dc701a.jpg)  
![](https://i.ormos.uk/f9/82/f9826bad2ec63a2c528253427f7fbc34c540b66b7a8fbd2d8b3913b9b119fdac.jpg)  

[Channel](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Channel)

Mana is one thing we use to balance **Magic**, and [Channel](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Channel+) is a great way to circumvent the need for mana. The near-instant win that [Channel](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Channel+) and [Fireball](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fireball) together provided made them one of **Magic**'s first famous combinations, and I'm sure there are similarly degenerate things people would do these days with access to four [Channel](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Channel)s. Thankfully, Vintage only allows players one.

[Gifts Ungiven](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gifts+Ungiven)

Powerful things happen any time strong tutoring and card advantage is paired with tons of mana. Extended decks have used [Gifts Ungiven](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gifts+Ungiven) with the Urza's lands to set up infinite [Mindslaver](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mindslaver) recursion and with [Heartbeat of Spring](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Heartbeat+of+Spring) to create a high storm count. In Vintage it combined so well with [Mana Drain](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mana+Drain) and [Yawgmoth's Will](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yawgmoth%27s+Will) that it had to be restricted. However, in non-Eternal formats this card has enabled interesting decks that weren't miserably overpowered. Compared to some of the other cards in *From the Vault: Exiled*, [Gifts Ungiven](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gifts+Ungiven) worked out pretty well.

![](https://i.ormos.uk/66/dd/66dd3e275f269d6867dd14a5b9f58e73f2d385b40c0af7c20bbca0e2d31e3e2c.jpg)  

[Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey)

It's no fun when a game is over so quickly that no one got to make any decisions. When [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) was printed, the most exciting Goblin to cheat into play was [Goblin Mutant](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Mutant). This was fun and exciting to do, but could be foiled by a simple [Terror](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Terror) on the Mutant. *Onslaught* block gave [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) a new friend in the form of Seige-Gang Commander, which significantly increased the potential lethality of an unopposed [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) and forced the banning of [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) in Extended as part of a push to slow the format down. 

A two-card combination like [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) and [Siege-Gang Commander](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Siege-Gang+Commander) is something that we try to avoid putting into a Standard environment. However, Magic is fun because it is modular and we do our best to allow cards to interact with other cards. The existence of [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) in *Urza's Saga* must have made it difficult to justify putting a powerful and expensive Goblin in any of the sets that would be in Standard with it, but the developers of *Urza's Saga* must have known that someday a very powerful Goblin would see print. Putting limitations on cards like [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey) that reduced interactions with future cards is a way to avoid problems, but it usually costs far too much in lost interactivity between cards to be worth it.

This will be the first foil [Goblin Lackey](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Goblin+Lackey), and it has new art. Here it is!

![](https://i.ormos.uk/b6/9b/b69b37f607d79df96341f19fa4be63650b67fce665e06c46478d8ba5910959fe.jpg)  

[Kird Ape](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kird+Ape)

Some may be confused by the presence of [Kird Ape](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kird+Ape) on this list, but it was on the very first Extended banned list. The card was considered to be too powerful a creature for the format, so it was removed. Oddly, that same format also contained far sicker spells like [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence). It's quite rare that a creature built only to attack and block causes serious problems, and that is why you no longer find things like [Kird Ape](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kird+Ape) or [Tarmogoyf](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tarmogoyf) on our modern banned lists.

[Lotus Petal](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Petal)

**Magic**'s history has shown that one-shot mana acceleration cards are usually either extremely powerful or almost irrelevant. The last time we tried to print a new "fair" one was *Coldsnap*'s [Rite of Flame](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Rite+of+Flame), which later helped fuel the [Dragonstorm](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dragonstorm) deck that won the [World Championships](https://web.archive.org/web/20090807000000/https://magic.wizards.com/Magic/Magazine/Events.aspx?x=mtgevent/worlds06/welcome) in 2006. Given that, you might wonder why we would print them at all. The reason is that even if they aren't powerful, they are very appealing to players. When I drafted *Tempest* back in 1997 at my local store almost every [Lotus Petal](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Petal) we opened found its way into someone's main deck even though tournament players considered it unplayable in Limited. This continues today; [Lotus Petal](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lotus+Petal) is very popular in casual Classic games on **Magic Online**. It is sad to me as a developer when a card archetype that popular is so dangerous that we can barely make any of them.

![](https://i.ormos.uk/51/5d/515de6cc3e9ce95ea53c311c8ba47059d0dd11f800680c6add8b6a7a4ea0dd79.jpg)  

[Mystical Tutor](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mystical+Tutor)

Searching your library for cards—"tutoring"—is very powerful, even at great cost. Spells like [Demonic Tutor](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Demonic+Tutor) and [Demonic Consultation](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Demonic+Consultation) that put cards immediately into a player's hand are good in almost any deck. However, the *Mirage* tutors are a little more restrictive. They require you to wait a turn to draw the cards you found, and for those tutors to show up in tournaments, that wait had better be worth it. This cuts down the number of decks that are interested in playing them. However, for the decks that do want them, they are no less powerful. Legacy decks built around [Ad Nauseam](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ad+Nauseam) are not afraid to play [Mystical Tutor](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mystical+Tutor), nor are Vintage decks that can use cards like [Yawgmoth's Will](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yawgmoth%27s+Will) or the aforementioned [Balance](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Balance) to steal games. [Mystical Tutor](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mystical+Tutor)'s power depends entirely on how powerful the cards around it are. These days, we try not to print cards that are only powerful or worth playing if they have degenerate friends.

![](https://i.ormos.uk/f6/d4/f6d433519038b02afe269e5e489eebb14c5e5c4d4a999c415230edba37656e32.jpg)  

[Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence)

[Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) teaches many lessons about **Magic**. One of them is that powerful card drawing engines aren't very picky about what sorts of decks they fuel. Early [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) decks used the card to fuel seemingly endless creature assaults. Later ones used repeated Drain Life and [Corrupt](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Corrupt) effects to win the game without playing creatures. The final evolution of [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) came in the form of [Illusions of Grandeur](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Illusions+of+Grandeur) / [Donate](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Donate) combination decks. These decks all looked different, but they all worked fundamentally the same: draw tons of cards, then throw them at the opponent until the [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) player wins.

![](https://i.ormos.uk/54/d4/54d450512772d81b970baffcc53775445ae2be8f0f8d4040365506580b87f5ca.jpg)  

Another lesson of [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) has to do with managing formats. [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) was a dominating presence in **Magic** tournaments for years, and many times the DCI chose to ban or restrict the cards that were in the [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) decks rather than [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) itself. However, each time this happened [Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) surrounded itself with new friends and continued to cause the same problems. These days, when a card shows the potential to be a repeat offender in this way, we don't wait to ban it.

[Necropotence](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Necropotence) appeared in foil in the Deckmasters box set, but has never before been printed in the current card frame. We gave it new art to commemorate the occasion, although you might not want to know what is happening to the unfortunate mage in the art.

![](https://i.ormos.uk/03/64/0364cdf9d7bb2d41c47197491c14b0d4b6458bc0f73c57c3d3bbea93dbdf1c22.jpg)  

[Sensei's Divining Top](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sensei%27s+Divining+Top)

The physical operation of a [Sensei's Divining Top](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sensei%27s+Divining+Top) takes a long time. Looking at three cards, thinking, ordering them, and putting them back is a lot of things to do. Some people enjoy performing delicate manipulations of this sort, but many do not, and few people enjoy sitting across from someone else who is doing them. [Sensei's Divining Top](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sensei%27s+Divining+Top) is so powerful that people who didn't enjoy such manipulations but like winning were encouraged to play it, which made formats less fun and slowed tournaments down. We won't stop making cards like this altogether because some of our players like them, but we have learned to be more careful when we do.

[Serendib Efreet](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serendib+Efreet)

From the very beginning of **Magic**, blue was the color that was best known for having powerful spells. However, some very early aggressive tournament decks chose to splash blue in order to have access to [Serendib Efreet](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Serendib+Efreet), which was one of the most efficient beatdown creatures in the game when *Arabian Nights* was released. This is a failure of development. Blue's creatures should be strong enough for blue decks to win with, but they should not be so good that it is correct to splash for them in beatdown decks. Errors like this hurt color pie definition. 

[Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp)

Powerful artifacts can be problematic. Because they don't require color commitment, one sick artifact can warp an entire format. [Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp) was one such artifact. The three best-performing deck archetypes in U.S. Regional Championships in 2004 were Ravager Affinity with [Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp), Goblins with [Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp), and Elf and Nail with [Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp). These decks were all different, but basically you had to play with [Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp) or not be competitive. That's pretty oppressive, so [Skullclamp](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp) was banned.

[Strip Mine](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Strip+Mine)

It is fun to cast spells. Three-mana land destruction sometimes comes close to being too good at keeping people from playing spells. [Strip Mine](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Strip+Mine) costs zero mana and can be used over and over again with recursion effects like [Life from the Loam](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Life+from+the+Loam) and [Crucible of Worlds](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Crucible+of+Worlds). Nothing to see here, move along ....

[Tinker](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tinker)

Two of the most powerful categories of effects in **Magic** are mana acceleration and tutoring, and [Tinker](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tinker) manages to fit into both of them. The tutoring is obvious, and the mana acceleration happens when the artifact that was searched for jumps immediately onto the battlefield rather than going to the player's hand. Most ways to cheat expensive permanents onto the battlefield require multiple steps; for example, [Animate Dead](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Animate+Dead) can produce a [Kalonian Behemoth](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kalonian+Behemoth) for only two mana, but first that Behemoth needs to find its way into the graveyard. [Tinker](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tinker) doesn't even require the second step. There are so many things wrong with [Tinker](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tinker) that it's no surprise it has found its way onto tons of banned lists.

This version of [Tinker](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tinker) has new art featuring a familiar face. However, he looks a little different now ....

![](https://i.ormos.uk/a0/5b/a05b7a91af13a23956c165d68877ec5cafc07b8282e9377d5c6d60e3bf1e8ef6.jpg)  

[Trinisphere](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Trinisphere)

Once again, it is fun to cast spells. It is not fun when [Mishra's Workshop](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mishra%27s+Workshop) pops one of these out on the first turn of a Vintage game and keeps you from playing any spells. However, I don't consider this one a development error because [Mishra's Workshop](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mishra%27s+Workshop) is itself a silly card, and [Trinisphere](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Trinisphere) has played a hero's role against combination decks in Extended and Legacy. Sometimes we have to accept that a card we want to make may be silly in Vintage but is correct to print for **Magic** as a whole. [Trinisphere](https://web.archive.org/web/20090807000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Trinisphere) is one of those cards.

If you want to be one of the first four hundred people to get their hands on a copy of *From the Vault: Exiled*, you'll need to be at [Gen Con Indy](https://web.archive.org/web/20090807000000/https://magic.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/events/gencon09) next weekend. We'll be selling one hundred copies of it each day at the Wizards booth in the exhibitor hall. Everyone else will have to wait until August 28, when the set releases to the general public.

Last Week's Poll

<table><tbody><tr><td colspan="3"><b>What direction do you tap your cards?</b></td></tr><tr><td>To the right / clockwise</td><td>8210</td><td>80.0%</td></tr><tr><td>To the left / clounterclockwise</td><td>1485</td><td>14.5%</td></tr><tr><td>No preference</td><td>566</td><td>5.5%</td></tr><tr><td><b>Total</b></td><td><b>10261</b></td><td><b>100.0%</b></td></tr></tbody></table>

  

This Week's Poll

<table><tbody><tr><td><div><b>Which of the following best describes your favorite non-<b>Magic</b> game?</b>Board gameTraditional card gamePaper trading card gameOnline trading card gameTabletop roleplaying gameMassively multiplayer online gameOther console or computer video gameNone of the above categories describes my favorite non-<b>Magic</b> game well.</div></td></tr></tbody></table>