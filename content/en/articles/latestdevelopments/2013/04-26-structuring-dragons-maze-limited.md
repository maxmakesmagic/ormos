---
id: 9vagdg6f
kind: article
lang: en
path: /en/articles/latestdevelopments/2013/04-26-structuring-dragons-maze-limited
title: Structuring Dragon's Maze Limited
published: '2013-04-26'
column_slug: latestdevelopments
column: Latest Developments
authors:
- slug: sam-stoddard-0c6b27df
  name: Sam Stoddard
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    lang_detected: en
    capture_id: 735185
    url: https://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    captured_at: '2022-08-18 07:58:33+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    lang_detected: en
    capture_id: 735185
    url: https://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    captured_at: '2022-08-18 07:58:33+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    lang_detected: en
    capture_id: 735185
    url: https://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    captured_at: '2022-08-18 07:58:33+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    lang_detected: en
    capture_id: 735185
    url: https://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
    captured_at: '2022-08-18 07:58:33+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: 9vagdg6f
  url: https://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
  page_key: magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
  lang: en
  template: drupal
  captured_at: '2022-08-18 07:58:33+00'
  capture_id: 735185
  wayback_url: https://web.archive.org/web/20220818075833id_/https://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-26
- document_id: 9vagdg6f
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/244
  page_key: wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/244
  lang: en
  template: aspx
  captured_at: '2014-04-13 15:28:28+00'
  capture_id: 620308
  wayback_url: https://web.archive.org/web/20140413152828id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/244
- document_id: 9vagdg6f
  url: http://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-25
  page_key: magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-25
  lang: en
  template: drupal
  captured_at: '2016-11-01 22:45:00+00'
  capture_id: 735183
  wayback_url: https://web.archive.org/web/20161101224500id_/http://magic.wizards.com/en/articles/archive/latest-developments/structuring-dragons-maze-limited-2013-04-25
source_selection: An alternate source supplies a usable body or more table rows.
archive_source:
  document_id: 9vagdg6f
  capture_id: 620308
  url: http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/244
  wayback_url: https://web.archive.org/web/20140413152828id_/http://www.wizards.com/magic/magazine/article.aspx?x=mtg/daily/ld/244
  captured_at: '2014-04-13 15:28:28+00'
  template: aspx
  sha256: 3d709e9c04015606301fba1997932260b6fb07fe89afc8e15b5596b97d61591d
render_recovery:
- code: unsupported_link
  element: a
  target: javascript:void()
  reason: The link uses a JavaScript placeholder. The preview kept any visible label.
  labels:
  - Jelenn Sphinx
  - Murder
  - Terminate
  - Gray Ogre
  - Rakdos Guildgate
  occurrences: 7
---
As you get ready for the [Prerelease](/en/events/2008/prerelease-facts/worldwide-prerelease-tournaments) for *Dragon's Maze*, I am excited as a game designer because I get to see how all of our effort at Wizards of the Coast R&D over two years translates into the player experience. *Dragon's Maze*/*Gatecrash*/*Return to Ravnica* is, in my opinion, one of the best Limited environments we have ever produced, and it is a worthy successor to the wildly popular *Ravnica*/*Guildpact*/*Dissension* of yesteryear. It teaches us something about how to design and develop better Limited environments, and I hope that you all enjoy it as much as we do. 

![](https://i.ormos.uk/2a/86/2a86488eb6c99154ceb4533588d8cb515227c2d04cf5a545ffdfc6599aa740b1.jpg)

Jelenn Sphinx | Art by [Wesley Burt](https://web.archive.org/web/20130426000000/http://gatherer.wizards.com/pages/search/default.aspx?output=spoiler&method=visual&action=advanced&artist=[%22wesley%20burt%22])

It didn't get that way by accident, though. There were a lot of decisions made in both design and development that played out over the course of two years to turn it into the environment that it is. Both [Alexis Janson](https://web.archive.org/web/20130520111221/http://www.wizards.com/magic/magazine/archive.aspx?author=alexis%20janson) and [Zac Hill](https://web.archive.org/web/20140324104135/http://www.wizards.com/magic/magazine/archive.aspx?author=Zac%20Hill) were saddled with difficult jobs—tying together the two standalone Ravnica sets into one cohesive environment—and I think that, combined, they did an exemplary job. It wasn't just them, however; everyone in both design and development had a part in making the decisions that ultimately led to the environment being what it is. In today's article, I'm going to touch on a few of those points and hopefully give you all some insight on just how the full *Return to Ravnica*–block Limited experience was constructed. 

### A Golden Opportunity

The original *Ravnica* block was a high-water mark in **Magic**'s design success. To put it simply, it was a plane we knew we wanted to return to for a while (long before I arrived in R&D), but we had to wait until the time was right. There are a lot of different ways to theme a block, and while gold tends to be one of the more popular ones, we can't exactly do it year after year. We need to go through other themes to make gold feel special when it comes back every few years. 

[Mark Rosewater](https://web.archive.org/web/20140409114659/https://www.wizards.com/Magic/Magazine/Archive.aspx?author=Mark%20Rosewater), in his columns over the last few weeks, discussed how the set came into being through design. After *Return to Ravnica* block was determined to mix the guilds in the 5/5/10 pattern, the key was to figure out what that meant for the set with ten guilds. We had tried the all-gold set with *Alara Reborn*, and while it was interesting, it wasn't what Ravnica was all about. We knew we wanted a lot of gold cards. It would be hard to pay off Ravnica without using them, but we also needed to have the simple bread-and-butter cards to make Limited work, while adding in more color fixing to tie the sets together. A number of these problems were addressed by using rarity to script out how opening packs would play out in Limited. 

One of the terms we use in R&D to discuss how sets look in Limited is "as-fan," or simply how the cards will appear as you fan out your booster pack. We knew we wanted the as-fan of gold to be high in *Dragon's Maze*—after all, we had ten guilds to support—but we didn't want the *Alara Reborn* number of fourteen. The solution was to make thirty of the forty uncommons in the set gold (the rest are split cards), as well as two-thirds of the rares, all of the mythic rares—but only ten of the commons. This gave us a lot of room to create fun and exciting guild-based cards, and putting a lot of the raw power in gold, but leaving the gold as-fan of packs right around five. 

The side benefit of this is it got us focused on making more simple monocolored commons that would act at the glue to make the guild-focused decks work. Because uncommons and rares are generally stronger in Limited than commons, the focus in drafting would be to generally first take the more powerful gold cards and then have room to pick up the monocolored cards that, while less strong, are easier to cast and more likely to make your final deck. Cards like the Gatekeepers will fit in any guild combination that can play them but are easy enough to cast that you won't get run over if you can't get your mana to work exactly on curve. In our testing, this led to a happy balance of many of the movers and shakers in decks being multicolored but letting games play out interestingly when one player didn't have perfect mana.

![](https://i.ormos.uk/38/07/3807da12b0b70dceb530ddc66911f02ba83d53930f4870b1b017c79424a4d51d.jpg)

  

### Structural Integrity

While the individual large sets of the *Return to Ravnica* block were all about two-color guild combinations (with the occasional slip into a three-color arc), full-block with *Dragon's Maze* was built to naturally focus on going three colors, or even higher. This mirrors the strategies that happened with the original *Ravnica* block but I think handles the structure better to meet those goals. 

It was easy to go wrong in the original *Ravnica*'s full-block draft if you weren't in the know. For instance, it was common for less-experienced drafters to go into red-green-white in the first pack, hitting both the Boros and Selesnya guilds. In the second pack, Gruul was open, but those players would find the third pack totally devoid of gold cards (other than the split cards).

This was a natural flaw with the 4/4/3 execution. It meant that drafting a guild each pack could only be done in a few guild combinations. The 5/5/10 ordering allows for any combination of guilds to get gold cards in all three packs. Boros and Orzhov? Rakdos is still available in *Return to Ravnica*. Azorius and Izzet? Boros is available in *Gatecrash*. And so on and so forth. It also lets you combine the various aspects of different guilds in fun and interesting directions that you might not expect. 

This structure wasn't free, however. One thing we have been focusing more on for the last few years is giving all ten color combinations things to do in Limited, to widen the depth of the Draft format and give people new things to do and discover the tenth, fifteenth, or later drafts they complete. This wasn't really an option in either single-set *Return to Ravnica* drafts. We wouldn't have ever taken this route if we believed that either format would be bad (in fact, both were generally very well received), but we knew the formats would individually each have limitations because of the block structure. There just wasn't a great Boros strategy in *Return to Ravnica*, as an example. You could combine any two of the *Return to Ravnica* guilds to get a cohesive deck (we made sure the mechanics at least complemented each other that much), but it did generally reduce the number of options that were available in Draft. 

The other cost was that both *Return to Ravnica* and *Gatecrash* were a little faster than we would have naturally made the Limited environments. This was another [Erik Lauer](https://web.archive.org/web/20140430170951/http://www.wizards.com/magic/magazine/archive.aspx?author=Erik%20Lauer) innovation on how to best make the 5/5/10 environment play out optimally. If both *Return to Ravnica* and *Gatecrash* had been paced closer to a set like *Innistrad*, when you switched from two-color-based decks to three-color-based decks and added cards like Cluestones for mana fixing, the environment would've just become slower than we believe people generally enjoy. It would also really impact just how strong the aggressive strategies could be in full-block and risk trending the best decks to being four or five colors. As it ended up, I believe there is a good balance between the speeds and the abilities of the guilds in both sets, which really makes for a deep Limited experience and allows for both slow and fast strategies to work within the block. 

<table>&#10;  <tbody><tr>&#10;    <td>&#10;      <div>&#10;        <div>&#10;          <a>&#10;            <img alt="Rakdos Keyrune" src="http://gatherer.wizards.com/Handlers/Image.ashx?size=small&amp;type=card&amp;name=Rakdos%20Keyrune&amp;options=">&#10;          </a>&#10;        </div>&#10;      </div>&#10;    </td>&#10;    <td>&#10;      <div>&#10;        <div>&#10;          <a>&#10;            <img alt="Selesnya Cluestone" src="http://gatherer.wizards.com/Handlers/Image.ashx?size=small&amp;type=card&amp;name=Selesnya%20Cluestone&amp;options=">&#10;          </a>&#10;        </div>&#10;      </div>&#10;    </td>&#10;  </tr>&#10;</tbody></table>

  

We started experimenting with different block structures than the classic large-small-small in *Lorwyn* block, and I think those have generally produced good results for both Constructed and Limited. I believe it is important for us at Wizards R&D to take risks now and then to keep the game fresh, and that because (quite frankly) it would be arrogant to think we have everything figured out and that we already know how to make the best possible block structure. Experiments like *Dragon's Maze* give us valuable information on how to make better Limited environments. It lets us tie design's and creative's goals of providing a better story with better integrated mechanics with development's goal of making sure the game play is as fun and balanced as possible. I believe that, in the end, those decisions were worth it for making *Dragon's Maze* Limited the best format available, but we are excited to get feedback from you all to see if this experiment is something worth doing again in the future. 

### Mana Fixing

In previous heavy-gold Draft environments, the drafts would sometimes come down to a decision to fight other players over mana fixing or plan on getting the powerful cards early in a draft and settling for having a mediocre mana base. This is because, quite frankly, the individual mana-fixing cards were either too strong or generally not plentiful enough. We knew we didn't want *Dragon's Maze* to be all about taking as many color-fixing cards as you could early on (and ignoring the exciting cards in the set) then seeing what powerful spells would trickle your way. Erik Lauer came up with a solution, which was to make a lot of the mana fixing cards worse than most players would expect, thereby letting the cards get to the players who needed them. 

A related aside. In my opinion, one of the things that makes modern Limited work so well is the proliferation of the "bad" removal spells at common. I don't mean "bad" as in unplayable, but "bad" as in it isn't the card you want to fill your deck with. Not every removal spell can or should be on the power level of Murder. When we price "destroy target creature" at five or six mana or make it conditional, people often complain that it isn't playable, or generally "bad," but I rarely see it get cut from Limited decks. These are spells you tend to want to have in your deck to deal with bombs, but you often will have more enticing choices for your deck in your pack. If the correct answer is to always take the removal spell over anything but a Dragon, the Draft format is just less about meaningful strategies and more about following a pattern. 

Making common removal either somewhat expensive or conditional means that a lot of the best cards at common simply aren't the removal spells. Under this paradigm, if your deck is high on removal, you will pass one of these in a way that you wouldn't normally ever pass a Terminate, and if your deck is low, you will take them. These kinds of cards make their way a bit further around the table and tend to just smooth out how the draft decks end up. There are fewer "nothing but removal and Gray Ogres" decks than were so popular during *Invasion* Limited and fewer "good creatures but no removal decks." Instead, everyone's decks tend to have a more interesting mix. End sort-of-aside. 

![](https://i.ormos.uk/ba/c1/bac1a649470b181bcdebd2b2cf127daf72b4b221dae8e8183c491bbea0f564c9.jpg)

Rakdos Guildgate | Art by [Eytan Zana](https://web.archive.org/web/20130426000000/http://gatherer.wizards.com/pages/search/default.aspx?output=spoiler&method=visual&action=advanced&artist=[%22eytan%20zana%22])

In *Dragon's Maze* Draft you can take a Gate first pick, but we wanted to make sure that wasn't the correct pick most of the time. Between the Cluestones and Gates, there are around two and two-thirds cards per pack that have the opportunity to fix your mana. Yes, they won't always be the ones you are looking for, but the ones that will help you will be opened somewhere at the table. The goal was to make sure the cards traveled far enough that players would have the opportunity to pick them up once they had a chance to establish their colors, and not using the mana fixing they opened to establish colors, like how the bounce lands in original *Ravnica* or tri-lands in *Alara* block tended to direct players. 

### Wrapping it Up

I'm sure I could write another few thousand words about the nitty-gritty details of the Limited format, but I hope to do that after you all have had a chance to experience it for yourselves. We put a lot of hard work and love into the format, and I hope that comes through.

For now, I leave you all with these basics on how we got to where we got to. I'm excited for any feedback in terms of how you enjoy the format, specifically in relation to either *Return to Ravnica* alone or to *Gatecrash* alone. 

Sam

![](https://i.ormos.uk/0d/4d/0d4df1c86071a2369ed32d2ce0f183a1e651fa13b450a88aabd3ff47a77244e5.png)

![](https://i.ormos.uk/9f/a0/9fa07821341a1a7999cfdc7cf7ffde57ad6a1ed6d0d939432d442e456796dd88.png) 

![](https://i.ormos.uk/16/41/1641f3f98c6da2be2e32e1b04d7e39adff57ec73722ee180b181ff2a26df3889.jpg)

![](https://i.ormos.uk/05/a4/05a4b5c2cfe475afae2de0e1d22b360733b1e08aa0afda7020999bbf8d42722f.jpg) [![](https://i.ormos.uk/99/47/994775f1ec44cbe04bc44b97fd079e1ec6153d8324f19a76d3432a71d93a8eb4.jpg)](https://web.archive.org/web/20140425110727/http://www.wizards.com/magic/tcg/productarticle.aspx?x=mtg/tcg/dragonsmaze/productinfo) ![](https://i.ormos.uk/02/eb/02ebd3da920bc595e5368f17ae8581fd831c4e0d6ab2bd6480093a9cd7a3475b.jpg) ![](https://i.ormos.uk/5e/31/5e31bfa92d39d4025272993aaf7b8de3a7eafdd352c66cababb6a547c82e5bbd.jpg) ![](https://i.ormos.uk/07/0a/070a5f0d4ed8d9d6105147759b2603fd5f21b61c24d546e75ac8537e440eba07.jpg) [![](https://i.ormos.uk/e1/44/e14402933482e8f03181bc2bdd5103e0d3b5cd753b6464e1e0bd9e80c1d28681.jpg)](https://web.archive.org/web/20140410014633/https://www.wizards.com/magic/tcg/products.aspx?x=mtg/tcg/products/dragonsmaze)

  
  
  
  

<table>&#10;      <tbody><tr>&#10;        <td>&#10;          <a href="https://twitter.com/share">Tweet</a>&#10;        </td>&#10;        <td>&#10;          <div>Words</div>&#10;        </td>&#10;        <td>&#10;          <div id="fb-root">&#10;            <div>Words</div>&#10;          </div>&#10;        </td>&#10;      </tr>&#10;    </tbody></table>

  
 ![](https://i.ormos.uk/ee/bc/eebc9f1b548c59b7947a90d215262e44e4a9582c81af01566b4ec9ea53d7b0b6.jpg) ![](https://i.ormos.uk/de/fe/defe04bd8e7e7ef679f9c8ba5ee5a83dde5750363ead09f9d8232939746190d7.jpg)

 

![Sam Stoddard](https://i.ormos.uk/10/d0/10d0efafaed92172c7bb146c04b6e71f82b6edbef0b7f8b7586ffbb4adaca9c1.jpg "Sam Stoddard")

<table>&#10;    <tbody><tr>&#10;      <td>&#10;        <b>Sam Stoddard</b>&#10;        <br>&#10;        <a href="https://twitter.com/samstod">@SamStod</a>&#10;        <br>&#10;        <a href="https://web.archive.org/web/20130426000000/http://www.wizards.com/company/emailtoauthor.asp?author=Sam%20Stoddard&amp;amp;headline=[Structuring%20Dragon%27s%20Maze%20Limited]">Email Sam</a>&#10;      </td>&#10;      <td>&#10;        <br>&#10;        <a href="https://web.archive.org/web/20130426000000/http://staging.wizards.com/magic/magazine/archive.aspx?author=sam%20stoddard">Author Archive</a>&#10;        <br>&#10;        <a href="https://web.archive.org/web/20140325153238/http://www.wizards.com/magic/magazine/archive.aspx?tag=latest%20developments&amp;description=latest%20developments">Latest Developments Archive</a>&#10;      </td>&#10;    </tr>&#10;  </tbody></table>

  

Sam Stoddard came to Wizards of the Coast as an intern in May, 2012. He is currently a game designer working on final design and development for **Magic: The Gathering**. 

 