---
id: nkfrbzsq
kind: article
lang: en
path: /en/articles/magiconline/2015/04-06-tark-here-there-be-dragons
title: Tark-Here There Be Dragons
published: '2015-04-06'
column_slug: magiconline
column: Magic Online
authors:
- slug: alli-steele-7c90cb62
  name: Alli Steele
  byline: Alli Medwin
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    lang_detected: en
    capture_id: 827466
    url: http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    captured_at: '2016-05-07 08:02:56+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    lang_detected: en
    capture_id: 827466
    url: http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    captured_at: '2016-05-07 08:02:56+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    lang_detected: en
    capture_id: 827466
    url: http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    captured_at: '2016-05-07 08:02:56+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    lang_detected: en
    capture_id: 827466
    url: http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
    captured_at: '2016-05-07 08:02:56+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: nkfrbzsq
  url: http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
  page_key: magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
  lang: en
  template: drupal
  captured_at: '2016-05-07 08:02:56+00'
  capture_id: 827466
  wayback_url: https://web.archive.org/web/20160507080256id_/http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: nkfrbzsq
  capture_id: 827466
  url: http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
  wayback_url: https://web.archive.org/web/20160507080256id_/http://magic.wizards.com/en/articles/archive/magic-online/tark-here-there-be-dragons-2015-04-06
  captured_at: '2016-05-07 08:02:56+00'
  template: drupal
  sha256: beebda659093e6ffe2c8053e510433f64795b36438118be342ac11a0a10a4e6c
render_recovery: []
---
Welcome back to another R&D Dragons! As with previous sets, I’m going to walk through some of the design challenges and decisions that came Dragons with *Dragons of Tarkir*. These savage behind-the-Dragons looks are ruthlessly important to keep everyone up to speed on what we’re all doing, because waiting to learn about a cunning new set shouldn’t be a matter of endurance. This one in particular was a Dragons fun set for us to work on (because Dragons), and I’m really excited to show you all some of the designs we Dragonsed up for this Dragons.

Dragons.

* * *

# Now Look Here…

Our team is always looking for ways to improve the way *Magic Online* looks and feels. It’s a constant process, and to that end, we’ve designed a new look and feel for abilities on the stack. The old look and feel was created based on the frames created for *Eighth Edition*, and it fit well enough at the time. Just as printed and digital tokens got updated with *Magic 2015*, though, we felt it was time to update the way abilities on the stack here too. We wanted abilities on the stack to look distinct from cards on the stack, yet feel like they’re part of the *Magic 2015* frame set.

We’re also—and this is very exciting to me as an editor-slash-*Magic*-rules-goob—getting rid of the unclear and unhelpful “FX: triggered ability from” text that appeared on the previous abilities.

So without further ado, here’s one of my favorite triggered abilities in all of *Dragons of Tarkir*:

![](https://i.ormos.uk/aa/c8/aac8d8645ab4fe236d7cea54935db028e293edffa0793e0ea41b4948f88173af.png)

And here’s what that looks like in a game:

![](https://i.ormos.uk/97/cd/97cd212cfc7a3df228732e8782f2d8b689f708ea0bf98af4a153f8b24feace8f.png)

She’s so hungry!

* * *

# Choose Any Number of Target Creatures

While we’re improving the look and feel, we’re also interested in improving the clarity of the information presented to players in game. Previously, casting a spell with multiple targets that affected different targets in different ways could lead to some frustrating moments. Let’s look at the problem and our solution with a scenario involving a *Khans of Tarkir* Limited experience from a few months ago:

I’m playing my boss Ryan, and I cast [Incremental Growth](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incremental+Growth) targeting three of my creatures. They’re each 1/1, but they’re about to become 2/2, 3/3, and 4/4. He’s got a couple of 4/4s, but he can’t handle me having a creature big enough to trade with one of his. I’m pretty sure I’ve got this locked up… except he has cards in his hand.

One of them is [Winterflame](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Winterflame). So he can kill the creature that’s slated to get three +1/+1 counters, keeping me from having a good attack. Just… which one is it? He can check the game log, right?

![](http://www.wizards.com/mtg/images/digital/magiconline/4-6_img_10.png)

Oops. They’re all Goblin tokens. Here’s the problem: the client buried the information he needs. For him to find out, he has to read the game log entry carefully, use the mouse to point to the third instance of the word “Goblin” in the game log entry pictured above, then remember which Goblin it was when he was clicking on it. It’s possible, sure, but it’s harder than it needs to be and there are a lot of ways this could go wrong. Good odds for me, but it’s an unsatisfying way to win a game.

So how do we solve this problem?

The solution came from the same tool we use when we’re identifying the spell to the player casting it during the casting process. We call them Target Comments, and they’ve been a useful tool to help people cast spells. Now they’re also useful to identify the spell as it’s on the stack, so you have full information as you want to respond.

If this were to happen again, here’s what we’d see: My [Incremental Growth](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incremental+Growth) on the stack, targeting three Goblin tokens.

![](https://i.ormos.uk/3a/7b/3a7bb7829a2d3e74ee3441d8fb903a1e866bc34beae1486f7923bfa6431798f1.png)

With his [Winterflame](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Winterflame) on the stack, I know which creature will be shocked and which will be tapped.

![](https://i.ormos.uk/81/e0/81e089a32fda52a56fb8270609f63b711a48f8c2c0b5cf8ab6f76d1d0d5863ab.png)

And if you point the cursor to the [Incremental Growth](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incremental+Growth), even with the [Winterflame](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Winterflame) on the stack, you can see what the Growth is doing.

![](https://i.ormos.uk/c5/a0/c5a05b137950ba8bd98808313da60e0ee662ecc07b56d469cd8b3b6cf44be155.png)

So now the [Winterflame](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Winterflame) has resolved…

![](https://i.ormos.uk/04/fa/04fa3b5db707b72635176bd7aeb456e483a13365e208d01df5ae7879c6333ad7.png)

And now the [Incremental Growth](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Incremental+Growth) finally resolves. Much less exciting for my Goblins, but maybe this way Ryan can beat me.

![](https://i.ormos.uk/9c/2d/9c2db741f0a8196c70b3780a0c3699b0cf644aa14baae6f46b276d03e1646f10.png)

Ultimately, the goal of any good interface is to help you, the user, understand what’s going on. With these enhanced targeting comments, we’re making a pretty big leap forward in clarity.

* * *

# Single Card Stories: [Archfiend of Depravity](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Archfiend+of+Depravity)

Let’s talk about design philosophy for a minute. Over the last year and change, we’ve had a shift in design philosophy: we began to focus a lot more on nuances like order of actions performed, the way we present information, etc. Most of my previous articles are based on that theme: If a card says to perform an action, we ask you to perform an action. (And, increasingly, we then tell you in a parenthetical comment where to click to make that happen, just in case it isn’t clear.)

[Archfiend of Depravity](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Archfiend+of+Depravity)’s triggered ability reads “At the beginning of each opponent’s end step, that player chooses up to two creatures he or she controls, then sacrifices the rest.” As a result, the client asks you to perform the same action as the card: choose up to two creatures you control.

So you perform the action, you move to the next step, then… whoops, you clicked through too quickly? Sorry, you lose all your creatures. Zero is a perfectly legal number to choose for “up to two” after all, and we have to allow you to make all legal decisions you could make with a card, however unusual. Unfortunately, this happened far too often, and it was almost never deliberate.

If a couple of people misclick trying to resolve a card, that’s an unfortunate part of playing *Magic Online*. When lots of people misclick trying to resolve that card, it’s on Design to improve that experience. After a lot of discussion, we ended up making three changes for [Archfiend of Depravity](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Archfiend+of+Depravity), each one coming with lessons for the future.

The first change we made was simple: replace the button. Simply by changing the button from “OK” to something else we remove the ability for players to use their keyboard shortcut (F2 by default) to bypass this step. Since a lot of people play *Magic Online* with a finger on that shortcut, this forces those players to stop and pay attention to what they’re doing.

The second change was to add more text to be helpful. The new button is labeled “Sacrifice,” and we’ve also added reminder text that’s explicit in what happens as soon as you press the button. Once you’re playing, this is what you’ll see:

![](https://i.ormos.uk/93/d8/93d8c7d179a4ae051324ae45db62acd2f821f9a44cb3b053a57bdc1dda1561c6.png)

I did say there was a third thing, and here it is: if you could choose more creatures than you’ve chosen, but you click Sacrifice, the game asks you for a confirmation click. *Magic Online* is typically a complex enough game that confirmation clicks are usually more of an inconvenience than helpful. There are so many decisions to make during a game of *Magic*, digitally or in person, that asking you to verify each action is just impractical.

What we learned from [Archfiend of Depravity](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Archfiend+of+Depravity) is that for those mistakes that are so wretched and so painful, but so simple to make, we should put in that extra step. It’s not going to show up often. Right now, I’d be surprised if it shows up even a handful of times per set. But it’s a tool in the toolbox when we need it. If we made [Door to Nothingness](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Door+to+Nothingness) today, for example, targeting yourself would probably call for such a confirmation click.

And while I’m talking about confirmation, let’s show you the confirmation step. After all, if you really want to sacrifice all your creatures, you still can.

![](https://i.ormos.uk/94/e1/94e16ff9b925537847cb000ab4ae983acf56f6de5f8c414f1651749b7bdca2d2.png)

* * *

# On the Horizon: New Foil Treatment

Previously in this space, Jon Loucks would preview things that we were working on with the understanding that such a preview wasn’t a promise or guarantee that things would turn out that way. I’ve spent most of these articles avoiding that, because most of the things that have been going on behind the scenes are pretty unexciting. Leagues is in progress, of course, but aside from that we’ve been focusing our efforts, [like Worth said here](/en/articles/magiconline/2015/02-23-magic-online-2014-executive-summary), on fixing annoyances and bugs, improving performance and the like.

Every so often, though, while we explore solutions to those problems, we figure out something new and cool that we can implement without detracting from that primary mission. This built on the development we did around *Fate Reforged*’s premium cards’ lenticular watermarks—the ones you can see on premium versions of [Crux of Fate](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Crux+of+Fate) and the five [Siege](https://web.archive.org/web/20150406000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?action=advanced&name=+%5Bsiege%5D&set=+%5B%22Fate%20Reforged%22%5D) enchantments—and some other optimizations that our programmers are working on. Hopefully someday soon I’ll be able to talk about this again without the “just an exploration, no promises” caveat.

What is this, you ask?

Oh, just a new foil treatment that’s both better-performing and much, much cooler-looking. Stay tuned. We’ll have more on this soon, including (hopefully) some preview images!

Until next set, may your opponent always click Sacrifice to confirm he or she wants to be eaten by a Dragon.

Alli Medwin  
 Digital Editor, *Magic Online*  
[@trulyaliem](https://twitter.com/trulyaliem)