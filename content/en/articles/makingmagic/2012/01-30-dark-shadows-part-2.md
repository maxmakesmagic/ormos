---
id: nt55tsn8
kind: article
lang: en
path: /en/articles/makingmagic/2012/01-30-dark-shadows-part-2
title: Dark Shadows, Part 2
published: '2012-01-30'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    lang_detected: en
    capture_id: 872584
    url: https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    captured_at: '2022-09-26 02:17:45+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    lang_detected: en
    capture_id: 872584
    url: https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    captured_at: '2022-09-26 02:17:45+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    lang_detected: en
    capture_id: 872584
    url: https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    captured_at: '2022-09-26 02:17:45+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    lang_detected: en
    capture_id: 872584
    url: https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
    captured_at: '2022-09-26 02:17:45+00'
    rule: drupal.posted_in_link
    registry_match: registry.explicit
sources:
- document_id: nt55tsn8
  url: https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
  page_key: magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
  lang: en
  template: drupal
  captured_at: '2022-09-26 02:17:45+00'
  capture_id: 872584
  wayback_url: https://web.archive.org/web/20220926021745id_/https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
- document_id: nt55tsn8
  url: https://magic.wizards.com/en/articles/archive/feature/dark-shadows-part-2-2012-01-30
  page_key: magic.wizards.com/en/articles/archive/feature/dark-shadows-part-2-2012-01-30
  lang: en
  template: drupal
  captured_at: '2022-08-18 04:34:05+00'
  capture_id: 617141
  wayback_url: https://web.archive.org/web/20220818043405id_/https://magic.wizards.com/en/articles/archive/feature/dark-shadows-part-2-2012-01-30
- document_id: nt55tsn8
  url: http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/mm/180
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/180
  lang: en
  template: aspx
  captured_at: '2013-06-30 21:52:38+00'
  capture_id: 645057
  wayback_url: https://web.archive.org/web/20130630215238id_/http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/mm/180
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: nt55tsn8
  capture_id: 872584
  url: https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
  wayback_url: https://web.archive.org/web/20220926021745id_/https://magic.wizards.com/en/articles/archive/making-magic/dark-shadows-part-2-2012-01-27
  captured_at: '2022-09-26 02:17:45+00'
  template: drupal
  sha256: 9161e14308ba2af0f4116f705cd455e17a4582b780fefd5944ae8884b27b2cf7
render_recovery:
- code: image_without_source
  element: img
  reason: The preview omitted the image because it had no usable source address.
  occurrences: 1
- code: unsupported_embedded_media
  element: iframe
  target: /magic/flipcards/flipcard.html?ca=10i0s12uwj_enamp;cb=11f20tdu7g_enamp;lang=en
  reason: The preview omitted the iframe that loads this separate page.
  occurrences: 1
- code: unsupported_embedded_media
  element: iframe
  target: /magic/flipcards/flipcard.html?ca=1xs9mx35v5_enamp;cb=1crm8e4x2h_enamp;lang=en
  reason: The preview omitted the iframe that loads this separate page.
  occurrences: 1
- code: unsupported_embedded_media
  element: iframe
  target: /magic/flipcards/flipcard.html?ca=1uyhw6dsgm_enamp;cb=1woxkbtyz5_enamp;lang=en
  reason: The preview omitted the iframe that loads this separate page.
  occurrences: 1
---
Last week, I began telling card-by-card stories of *Dark Ascension*. Whenever I'm the design lead, I tend to have more stories, so I couldn't fit everything in last week (nor this week, as you'll see). Today is part two of my stories. If you haven't read [part one](https://web.archive.org/web/20120130000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/mm/179), you might want to give it a peek, although unlike most multi-part columns this one stands alone better than most.

Before I continue where I left off, I need to talk about two cards I didn't talk about last week that I've received a lot of email on:

![](https://i.ormos.uk/ff/86/ff8617f019d5556ce50ad6c6c62eeaca6600beda3f01cd4bbe27026703f92b7a.jpg)![](https://i.ormos.uk/8f/27/8f27d93d9d26c96235106650d710a06edf73c78957d56cdcc16ba7593fa03fba.jpg)

The big question about this card seems to be: Why is this a mythic rare? A good question, as this card very easily could have been a rare. So, here's what happened. The card that filled this slot for most of design and development was a weirder giant effect involving life gain (I'm not telling you what it is because although it got rejected, I think we might be able to salvage part of it). Playtesting showed the card might be problematic and at the last minute it was decided to swap it out for a different card.

What this meant was two things:

1.  The card had to match the preexisting name and art. This forced us to consider cards that had something to do with life gain.
2.  The card had to be something development had total confidence in printing, meaning it had to be on the lower side of power. The reason we shoot low in this situation is if we miss the card will still be safe enough to print. Ramp;D has been burned multiple times making a last minute switch that ended up with a broken card in the environment ([Skullclamp](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Skullclamp) and [Umezawa's Jitte](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Umezawa%27s+Jitte) being two famous examples).

I'll be the first to admit that this card doesn't quite have the sexiness of most mythic rares. It can produce a very large effect (for example, late game, this card could easily gain a player 40 or 50 life), so it does have some "potential for awesomeness" (Ramp;D's loose guideline for mythic rare). With more time and less restrictions, this card would most likely have ended up at rare.

![](https://i.ormos.uk/4f/ae/4fae5530d136652b8d19bf2ddb8fc11376899854d855465c94573ea16984be8d.jpg)![](https://i.ormos.uk/55/eb/55ebb03b40ad50d8eef72bf460180f92bd5ad4e13e362b34db5da2047b03fa86.jpg)

This is the other card everyone is talking about. So why didn't I talk about this card's design last week? Because neither I nor my design team had anything to do with it. We *didn't* design it.

Grafdigger's Cage is what I call a developer's specialty card. It's designed to specifically plug holes that development is concerned about. Why does it affect the library as well as the graveyard? Probably because there's a card (or cards) that development is worried about. Not my area, but I'm willing to guess [Birthing Pod](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Birthing+Pod) has something to do with it. [Birthing Pod](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Birthing+Pod) and the undying mechanic are quite a potent combo.

The bigger question I can answer: Why make a card that hoses the very thing the set is pushing? The answer is that we've tried in the past not having answers to threats in the set and it has burned us on several occasions. (You sense a "once burnt, twice shy" theme?) Putting the answers in the same set is a good safety valve to make sure we didn't miss something. If Thing X gets out of control, answer to Thing X is right there to keep it in check.

So why Grafdigger's Cage? Because development felt strongly that the environment needed access to it. Not to stop interesting graveyard decks but to be an answer to them if they get out of control. Zac talked about this [in much greater detail on Friday](https://web.archive.org/web/20120130000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/ld/179).

Now that I have those two cards out of the way, let's continue on.

![](https://i.ormos.uk/a6/c3/a6c3c926329c72c1d612104956e4e42eb681c20a8e17853e3a6560c1645d6b70.jpg)  

The one question I keep getting on this card is: Why isn't it legendary? The answer happens to be in a column I wrote last May ("[The Issue Is Legen- Wait For It—Dary](https://web.archive.org/web/20120130000000/http://archive.wizards.com/magic/magazine/article.aspx?x=mtg/daily/mm/142)"—yes, by the way, that column was full of quotes by Barney from *How I Met Your Mother* because he was played by Neil Patrick Harris, who goes by NPH, just like the three-letter card code of *New Phyrexia*, the set that had just come out... stuff like that entertains me).

At the time, many players were asking why I was making an issue out of something that wasn't an issue. I got numerous "If it ain't broke, don't fix it" letters. This card, though, does a good job of showing the problem. When deciding whether or not this card should be legendary, we had the following issue:

1.  If we made it non-legendary, we would upset a lot of Commander players (and Vorthoses who just love the flavor of legendary creatures) because we wouldn't be giving the Werewolf creature type its own general.
2.  If we made it legendary, we upset the players who could care less about Commander or flavor and just want to be able to put four copies of this awesome Werewolf in their Werewolf decks.

You see, having legendary be nothing but a drawback if you don't care about the flavor means that some of our players want it and some of our players don't. That means sometimes we have to go one way and sometimes we have to go the other. For Huntmaster, we chose not to make it legendary. What I want to fix about the legendary supertype is that I don't want it to be a negative to some subset of our audience, forcing us to not use it at times when others so desperately want us to use it.

Be aware that there were some other reasons that nudged us that direction. The biggest reason being the weirdness of double-faced cards, especially ones that changed back and forth. They cause weird interaction with the legendary supertype. For example, if you play a Huntmaster of the Fells and then transform it, you are now allowed to play a second Huntmaster of the Fells and have both in play because the legendary supertype only looks for a matching name.

![](https://i.ormos.uk/3f/f3/3ff3dcb7b774fd07922b6c632afcf55b1f2e80344e818caf06ced9ab3188e03c.jpg)  

Trivia question: Was this cycle designed in *Dark Ascension* design or *Dark Ascension* development?

![](https://i.ormos.uk/68/10/68109e0ce8e01b56237f071160c6c205b6d2cebd376fcc96d4e894f835466c3f.jpg)  

When you think you know, reveal the answer.

The answer to the question is, "Neither." I do so love tricky trivia questions. Okay, who did design this cycle? The answer is the *Avacyn Restored* design team. So *Avacyn Restored* has flashback? No. Well, it did at one time, when this cycle was designed. You see, one of the things we decided about *Rise of the Eldrazi* (based a good deal on the feedback from all of you) was that it wasn't connected enough mechanically with the rest of the block. (Really, we should have had Allies fighting the Eldrazi.)

So when we started designing *Avacyn Restored* (then called "Roll"), one of our design goals was finding a way to take elements of the design of the previous two sets in the block and fitting them in. One idea of how to do this was having flashback stretch through the entire block. With that in mind, the design team came up with this cycle as a way to do something new with flashback in the set.

Then we decided that flashback wasn't the best way to meet our goal because flashback wasn't as flavorfully entrenched as other mechanical elements. If we were going to carry elements across, we decided, they needed to be the more flavorful parts. Also, we chose to not make the graveyard a focus (you'll see why soon) so we didn't like having a mechanic that still made you track the graveyard.

What this meant, though, is that we had a cool cycle and no need for it. Well, it turns out that one of the members of the *Avacyn Restored* design team was *DarkAscension*'s lead designer (me), so I did what a design lead would does when a cool cycle gets tossed into the Æther—yell "Dibs!"

The *Dark Ascension* development team fiddled with the effects but the basic idea of "do it once, flash it back to do twice the amount" made it all the way to print.

![](https://i.ormos.uk/b3/01/b301ab3a8a20ae18152d97cd66d598c432fcc724c04149b5c5c6266d01cca9e1.jpg)![](https://i.ormos.uk/e0/f7/e0f7d250af646aa6a3cdc6f4e31592810d818e6334e9320473c15575b693c18a.jpg)

During my article on *Innistrad*'s design I talked about one of the things I had the team do in design meetings was take flavorful names (provided by team member Jenna Helland) and top-down design to them. This, for example, is how we got what I consider one of the best designs in *Innistrad*—[Evil Twin](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Evil+Twin). Jar of Eyeballs was one of these in-meeting, top-down-design cards.

This was the card I previewed on my various social media outlets ([Twitter](http://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), and [Google+](https://plus.google.com/107824009487778543249/posts)) and I got a very interesting reaction. Players tended to love the flavor of the card or felt like it was a warmed over version of [Shrine of Piercing Vision](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shrine+of+Piercing+Vision) (by the way—Jar of Eyeballs doesn't sacrifice itself to use). I joked in my "Tales from the Pit" comic that the card was a Melvin/Vorthos test. (Go [read this article](https://web.archive.org/web/20120130000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/daily/mr278) if you have no idea who Melvin or Vorthos are.) 

I absolutely love cards like Jar of Eyeballs and my email showed me there are many who share my love. If you don't see the joy of getting two eyeball counters, then this card just isn't for you. If, on the other hand, you're first response is "What about a Cyclops? Or Spiders? Or [One-Eyed Scarecrow](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=One-Eyed+Scarecrow)?" then this card is for you. Enjoy.

![](https://i.ormos.uk/42/34/42341abdf95cae51e4c4e02ec600290a6cb1fa0b5a5a834e8cd31056137c4c47.jpg)  

This was the card I talked about being called Librarian in design. The idea behind it was that the card is this little old lady as a Human but became very dangerous when it transformed into a Werewolf. This was the card that got us down the path of making the Werewolves have a little more spread between their Human and Werewolf sides. I liked stretching it because a big part of the Werewolves for me in the design was how they created suspense and dread. I loved how the Werewolves scared you not because of what they were but what they could become. That, to me, felt like the essence of the horror genre. I so much prefer talking about horror in print because every time I'm interviewed about it, it always sounds like I'm talking about a completely different topic—one not appropriate for a family-friendly column like this.

![](https://i.ormos.uk/50/db/50dbe4f2fa9bd22137c87fd8cb680a8a0939fb3b4e895f97829829daedb85724.jpg)![](https://i.ormos.uk/e0/60/e060c4a4791215492273fe802596270ec6b098120a024918a57a68587ac6812d.jpg)

In the past, I've mentioned several times my favorite book is one called *A Whack on the Side of the Head* by Roger von Oech. It's a book about creative thinking that I feel applies to just about everyone. If you've never read it, I heartily encourage you to do so. One of the ideas von Oech talks about is Stepping Stones. Often by going somewhere different, even if that difference seems crazy on the surface, you manage to get somewhere you'd never have gone normally.

Lost in the Woods is an example of a card that I'd never have made in a million years. (I should note it was a group effort by a roomful of designers and not solely designed by me.) Nothing about it follows any sense of traditional card design. But as a completed card, it has a charm all its own. That's why I find top-down design fascinating. I've spent sixteen years fine-tuning my design sensibilities but part of that is that my instincts tend to always go in the same directions.

Top-down design makes us prioritize something other than our normal instincts and it allows us to create things that have a different sensibility. That said, I know this card won't be for everyone, but I believe the players who do like it will have a stronger emotional response to it than for the average card because the card was created to evoke something. And that is an important lesson.

![](https://i.ormos.uk/d7/c3/d7c301a207ba5dbd9398b42f62cb4f03ef738ae92a0c84fd45a509e19c28c0b6.jpg)![](https://i.ormos.uk/a4/81/a481b6a75eb7e728adff9a6c4a8272c54f0114dc2a270a0ecfaf31d1c87a74ac.jpg)

One of the problems of capturing design in a column like this is that I tend to tell the stories that are on the splashier end of the spectrum. People in general respond well to what I'll call inspirational design. That is, they like hearing stories where I have a problem and then I get some cool insight that helps me solve the problem. In cliché form, this is the lit light bulb popping above my head.

In reality, though, there are many other design skills just as important as coming up with the fresh new thing. One of them is what I call adaptive design. Adaptive design is all about taking some element of the set you're working on and finding other ways to tweak it. A very common example of this will be a set mechanic. We usually want the mechanic to show up on twenty or more cards in the block, so we have to work our way through all the options in the available colors.

Markov Blademaster is a perfect example of adaptive design. The *Innistrad* development team wanted to give the Vampires a mechanic that tied them together (the design team gave the Vampires a mechanical flavor but we didn't link them together with a mechanic). The mechanic they chose is what we call the slith mechanic in Ramp;D (named after a series of cards in *Mirrodin* that all got a +1/+1 counter after damaging an opponent; originally, though, based on a card called [Whirling Dervish](https://web.archive.org/web/20120130000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Whirling+Dervish) from *Legends*).

For *Dark Ascension*, we knew we needed to make some more Vampires with the slith mechanic, but the obvious choices had already been used in *Innistrad*. The trick was finding some new but simple ways to do that. The reason I really like Markov Blademaster is because we found a solution that was both elegant and sexy. That's not easy to do. Adaptive design might not be as compelling as other types of design, but when you're in the thick of doing it, designs like this feel just as exciting as the thunderbolt innovative discoveries.

![](https://i.ormos.uk/6e/08/6e08e45c5f27188b3adc8a5378906e2dfac9f599e953313817d7355d43771a40.jpg)![](https://i.ormos.uk/46/1a/461a77cf27709f5875578115d46b6b44be79cbf609fba2d65c4168a5740c0752.jpg)

The interesting tidbit about this card was that we made it very early in *Dark Ascension* design. So early, in fact, that Mikaeus hadn't yet been finalized in *Innistrad*. Yes, we knew the religious leader of the humans was going to be there, but we didn't know what he was going to do yet. The reason the design was important is we loved the idea that one of the ways to show hopelessness for the humans is to watch their leader get turned into a monster.

Then once we knew what Mikaeus was going to do in *Innistrad*, we designed his Zombie version to be a dark reflection. I particularly like the boosting of Humans versus the boosting of non-Humans and the way that each uses +1/+1 counters but in very opposite ways. I also love the job creative did with the contrasting pieces of art.

![](https://i.ormos.uk/36/27/3627d10a46124b9c25ea446cdf1d0962a0c28eab0bfd15855de10c20327f29da.jpg)  

The design for this card was very straightforward. I wanted to make a Werewolf that punished the opponent for transforming it back. I tried a lot of subtler solutions but ended up with one of the more blunt designs I tried. Sometimes blunt gets the job done.

![](https://i.ormos.uk/1a/33/1a33e9fcb5374d70c0901458b052c327be601de79e4a1e8d8f1ec3d068060612.jpg)![](https://i.ormos.uk/32/8a/328ad3b83d1ede3c59abd81c9744bad2e1e19dd44c2eaf9fe255c3c7ce9dd638.jpg)

The big question I've been getting about this card is: Why have dragons in *Innistrad* block? We left out Goblins and Elves, that don't have a natural fit in horror, so why not leave out Dragons? Note that this is more of a creative question than a design one (creature type is the biggest area where creative and mechanics overlap) but as I've had so many people asking, I thought I'd give my two cents.

Players like Dragons. *Really* like Dragons. No, *really*, *really* like Dragons. They are by far the most popular creature type we do. It's the reason, for example, we made the first *From the Vault* box set with a dragon theme. As such, there is more pressure on us to make Dragons than any other creature type. After talking it over, creative felt as if Dragons could have a small role as, while they are not core to horror, their essence doesn't contradict the key ethos of the genre. As such, they decided to only do a few (one in each set so far) but try extra hard to do them a little differently than we normally do them.

I like how they came out, but I understand those of you who rather they weren't in the block. Just remember that having a game that occasionally caters to fan service means creating a few cards you like that maybe we weren't supposed to do.

![](https://i.ormos.uk/2f/4e/2f4ef2fe22226b721520d494b02a7d8f42b99a96c36f86c8083b4b41555de7fe.jpg)![](https://i.ormos.uk/96/c2/96c2cd856d7a9ed019221eb0e303c027c1fc49c71e81ecd6f8db33a03fe8d5ec.jpg)

Are you and your friend arguing about whether Predator Ooze has anything to do with the Blob? Are you on the Blob side? If so, please print out the following:

> Hello friend of a very discriminating reader,
> 
> So you know how you and your friend have been arguing about whether or not *The Blob* was the inspiration for Predator Ooze? I'm sure you explained that *Innistrad* block is based off of the 1950s Universal Studios horror films and that *The Blob* was part of the science fiction/horror genre mash-up that happened the following decade. You also probably explained that *New Phyrexia* was more the place where **Magic** did science-fiction-style horror. All that is well and good but you forgot one thing:
> 
> That I, Mark Rosewater, Head Designer of **Magic** and lead designer of both *Innistrad* and *Dark Ascension **love*** Oozes. Would I miss a chance to cross horror with one of my favorite creature types of all time? Uh, no.
> 
> So is Predator Ooze inspired by *The Blob*? Absolutely. 100%. The design name was even The Blob.
> 
> This means that whatever wager you were foolish enough to make must now be forfeit to the person showing you this letter. In the future, follow this maxim: Never doubt Rosewater's love of Oozes. Or Zombies. Or poison.
> 
> Sincerely,
> 
> Mark Rosewater

I hope you can put that letter to good use.

![](https://i.ormos.uk/6c/2f/6c2f89da9de14b2930f1dcd736a0ed2d3161d0b57bcfab9282baa01c0529ddf9.jpg)  

Card Copy

That's all the time we got for today. If you're good at alphabetization, you'll realize that part 3 is coming next week. I'll continue to journey to the file until I get to one of my favorite cards in the set (and one with a cool design/development story): Zombie Apocalypse.

Join me next week for part 3.

Until then, may you stop and smell the Oozes.

* * *

  

![](https://i.ormos.uk/8b/b1/8bb1514434d03f5c7657795e0f85266b424dfa24a81d5b70be739ff057ea3e58.png)![](https://i.ormos.uk/1c/81/1c8195ce1a8b449975fa1ac645d73f0ae8e0c2a000a3357f7170096e8a0dd9b7.png)![](https://i.ormos.uk/0f/9a/0f9a62031a3329cc4f623c962ef9df551170ecf0d634d5fa017a34f8d18d493e.png)

![](https://i.ormos.uk/bb/4d/bb4d525556b5ceb9307ccc31bd5a17a5117731f63445853d57ee602ed56d79f4.jpg)[![](https://i.ormos.uk/26/ea/26ea1be8e1ea498476cabd0b0cd7589ee2afc6ea95481611c4516207c52e0219.jpg)](https://web.archive.org/web/20120130000000/https://magic.wizards.com/magic/tcg/products.aspx?x=mtg/tcg/products/darkascension)