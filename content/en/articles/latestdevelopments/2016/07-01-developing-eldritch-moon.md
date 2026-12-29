---
id: ehn0c0bt
kind: article
lang: en
path: /en/articles/latestdevelopments/2016/07-01-developing-eldritch-moon
title: Developing Eldritch Moon
published: '2016-07-01'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    lang_detected: en
    capture_id: 720826
    url: http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    captured_at: '2016-08-23 22:51:43+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    lang_detected: en
    capture_id: 720826
    url: http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    captured_at: '2016-08-23 22:51:43+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    lang_detected: en
    capture_id: 720826
    url: http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    captured_at: '2016-08-23 22:51:43+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    lang_detected: en
    capture_id: 720826
    url: http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
    captured_at: '2016-08-23 22:51:43+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: ehn0c0bt
  url: http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
  page_key: magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
  lang: en
  template: drupal
  captured_at: '2016-08-23 22:51:43+00'
  capture_id: 720826
  wayback_url: https://web.archive.org/web/20160823225143id_/http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
- document_id: ehn0c0bt
  url: http://magic.wizards.com/en/node/1032571
  page_key: magic.wizards.com/en/node/1032571
  lang: en
  template: drupal
  captured_at: '2016-07-06 03:56:47+00'
  capture_id: 2478555
  wayback_url: https://web.archive.org/web/20160706035647id_/http://magic.wizards.com/en/node/1032571
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: ehn0c0bt
  capture_id: 720826
  url: http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
  wayback_url: https://web.archive.org/web/20160823225143id_/http://magic.wizards.com/en/articles/archive/latest-developments/developing-eldritch-moon-2016-07-01
  captured_at: '2016-08-23 22:51:43+00'
  template: drupal
  sha256: dd6328af1bac22ed53deb40b3dd782945ab3f57d67d4375d271df0cbca23389c
render_recovery: []
---
Hello everybody! Preview Week is in full swing, and I hope you are excited by what you have seen so far. There are a lot of things in this set, like meld for example, that were very difficult to pull off not just for the development team, but for teams all over the building—from creative, to frame design, digital, and of course rules management. Meld in particular was a very tricky mechanic to create, and one of the main creative reasons behind why we came back to Innistrad. I hope that it is as exciting for you all to see and play with as it was for us to come up with.  
  
 Today on Latest Developments, I have a pretty exciting preview card using a different mechanic: escalate. But, before I get to it, let me introduce you to the members of the *Eldritch Moon* development team.

![](https://i.ormos.uk/0e/96/0e96f27dce19bd0d2dfaa3a2e22f0221b8cf8d8bea7bdda27076edf0f16dd26d.png)

**Sam Stoddard**—That's a me! This was my second expansion lead, after *Magic Origins*.

![](https://i.ormos.uk/5b/95/5b951aa875b43993abd4152c994fbbbc9b6fc1aa0ba7c43714449b83f90d8262.png)

**David Humpherys**—Dave was the lead of *Shadows over Innistrad* and the strong second on *Eldritch Moon*. Dave has led the second-most sets of all the current developers, behind only Erik Lauer, and has a wealth of experience that I was able to draw on. As the development manager, he also had a ton of other wisdom to impart in terms of both working on sets and dealing with members of my team. Also, as the lead of *Shadows over Innistrad*, we were able to work together to make sure that both the sets would really meld. He also stole my reprint of [Unruly Mob](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Unruly+Mob), for which I will never forgive him.

![](https://i.ormos.uk/89/34/8934a3c8bb9c73392bd37076e18e4ef56a63d58d354a2d04916842c2c739c200.png)

**Bryan Hawley**—Bryan Hawley was the carry-over from the design team to the development team. He had a lot of excitement for the set, and spent a ton of time coming up with awesome designs. One of his roles on this team was to make sure we were keeping up the goals the design team. Within R&D, Bryan wears a number of hats, including that of the person who manages all of our collation. With all the challenges of meld cards doing weird things with the print sheets in *Eldritch Moon*, he was a truly invaluable asset to the team.

![](https://i.ormos.uk/5a/8f/5a8fb7601043d65585791f0e82522452dd12c7c98c85dd83d80ed935212ae144.png)

**Jackie Lee**—Jackie was the design team member on the set. Her role, besides making cards, was to ensure that the desires of the larger design team were being upheld as the set changed. Jackie had a lot of very strong opinions about the color pie, which was important for the set. Whenever we have a set like this that is trying to bend things to be darker than normal, there is a tendency to try and bend the color pie further than we probably should—and Jackie was always there to make sure we didn't go too far.

![](https://i.ormos.uk/41/fc/41fcf98caca7f099e374cb090eec3e4ae88714580801a5a095a7c18311529163.png)

**Melissa DeTora**—At the time the set was being worked on, Melissa DeTora was the most recent development intern. As the person with the most recent experience on the Pro Tour, one of her roles was to be very realistic about how powerful the cards in the set were. It's easy for people who have been in development for a long time to become a little out of touch and to lie to ourselves about whether or not things are working. Having people like Melissa who can kick the tires and just generally be the strongest players in the room helps ensure we are making the right decisions when developing the set. I am very excited for Melissa to be back in the building in just a few days, and I'm looking forward to seeing her break cards once again.

Now that the team is out of the way, it's time to talk about the actual set, and my preview card. Let me set the stage.

# Escalate

When the set came over from design, we had a lot of answers for what the Eldrazi were doing in the set, but fewer for what the people of Innistrad were doing. The set on handoff had a mechanic similar to the card [Unruly Mob](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Unruly+Mob), which wasn't novel enough for the set. I cut it from the file and set about finding a new one. We came up with the ideas that led us to emerge pretty quickly, but the good-guy mechanic was much harder to nail down. After several iterations on mechanics—none of which really worked—I looked for some help.

Talking with Mark Gottlieb, the design manager and the advisor on the set, I managed to get a mini team run by Ethan Fleischer to look at new mechanics for the set. While we didn't end up using any of the exact mechanics that he came up with, this exercise did a great job of showing what kind of mechanics the set wanted, based on what kind of mechanics were in this and the surrounding blocks. Ethan suggested entwine, which was a fun mechanic but not quite right for the set. I came up with the idea of an entwine variant where you have more than two options.

The original version of the mechanic was going to be only in white and black, and showcased the two sides teaming up. So the white cards all had "black" additional costs (like paying life), and the black cards had "white" additional costs (like tapping your own creatures). It was an interesting idea, but it made it almost impossible to make enough cards. We were also interested in moving escalate into red, and there were no really good ways to do that with the current paradigm. While many of the creative elements of the cards remained, the cards themselves moved to generally finding the additional costs they wanted, rather than branching out too far.

With that, let me present one of the most exciting cards with this mechanic in the set. Presenting Collective Brutality:

![](http://media.wizards.com/2016/ouhtebrpjwxcnw5_EMN/en_1yYc9ntsiZ.png)

# Harnessing the Power of Brutality

While each of the effects of Collective Brutality are a little weak on their own (especially at two mana), and at one discarded card per additional mode, the trick is versatility. Giving -2/-2 won't kill every creature in Standard, but it will kill a lot of them. [Duress](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress)ing an opponent with this won't hit planeswalkers, but there are generally enough targets in most decks to hit a majority of the time. Finally, you generally wouldn't want to spend a card just to drain an opponent for 2, but that does occasionally get you just over the hump to win a race. That's just how Charms work, though. It's when you add the versatility of any mode that things really shine—and unlike other Charms, this one will let you use all of the modes you deem worth the investment.

The card really shines when you can use those cards you are discarding for your own benefit. The most obvious way to take advantage of this is madness. A turn-three Collective Brutality with -2/-2 to take out a [Duskwatch Recruiter](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duskwatch+Recruiter), [Fiery Temper](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fiery+Temper) to kill a [Sylvan Advocate](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sylvan+Advocate), and the [Duress](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Duress) effect to get a [Collected Company](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Collected+Company) will really take the wind out of an opponent's sails. Later in the game you can get similar benefits from the card, throwing away extra lands or multiple madness cards in one turn to make a big swing.

Thinking beyond just the obvious madness applications, Collective Brutality is perhaps at its best when working with delirium-based aggressive decks, which *Eldritch Moon* has quite a lot of cards to help out. While it can be difficult to get the required number of card types in your graveyard naturally by turn three or four, Collective Brutality lets you achieve delirium very easily by discarding something like a land and an enchantment. It helps clear the way for your now-much-larger creatures, and can even strip away a [Languish](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Languish) or [Declaration in Stone](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Declaration+in+Stone) from an opponent's hand to keep them from getting back into the game.

One of the things I like most about Collective Brutality is how much skill it takes to play the card correctly in games. I think as the Standard season progresses, we will see a lot of discussions come up during coverage regarding the decisions players make about using the card—many of which will have giant ramifications in games. Making a good read on a matchup or board state and deciding to go with discarding the second card for the 2 life drain will not come up a lot, but it will help decide the closest of games. While we may not see quite as many debates on it as we saw on whether or not to use [Merfolk Looter](https://web.archive.org/web/20160701000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Merfolk+Looter), I suspect there will be a lot of debate surrounding when to use each mode of the card. I think it's important that not every card has this level of flexibility and choice, but creating some number of them is great for competitive *Magic*.

That's it for this week. Next week, the entire *Eldritch Moon* set will be available for you to see, so I won't have a preview card, but I will have more insights into how the set was made.

Until next time,

Sam ([@samstod](http://www.twitter.com/samstod))