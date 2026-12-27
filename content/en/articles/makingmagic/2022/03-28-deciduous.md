---
id: f0c55dnj
kind: article
lang: en
path: /en/articles/makingmagic/2022/03-28-deciduous
title: Deciduous
published: '2022-03-28'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    lang_detected: en
    capture_id: 214689
    url: https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    captured_at: '2024-05-18 01:43:31+00'
    rule: jsonld.headline
  published:
    page_key: magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    lang_detected: en
    capture_id: 214689
    url: https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    captured_at: '2024-05-18 01:43:31+00'
    rule: jsonld.date_published
  authors:
    page_key: magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    lang_detected: en
    capture_id: 214689
    url: https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    captured_at: '2024-05-18 01:43:31+00'
    rule: jsonld.author
  column:
    page_key: magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    lang_detected: en
    capture_id: 214689
    url: https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
    captured_at: '2024-05-18 01:43:31+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: f0c55dnj
  url: https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
  page_key: magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
  lang: en
  template: contentful
  captured_at: '2024-05-18 01:43:31+00'
  capture_id: 214689
  wayback_url: https://web.archive.org/web/20240518014331id_/https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
- document_id: f0c55dnj
  url: https://magic.wizards.com//en/articles/archive/making-magic/deciduous-2022-03-28
  page_key: magic.wizards.com//en/articles/archive/making-magic/deciduous-2022-03-28
  lang: en
  template: drupal
  captured_at: '2022-03-29 15:39:33+00'
  capture_id: 872887
  wayback_url: https://web.archive.org/web/20220329153933id_/https://magic.wizards.com//en/articles/archive/making-magic/deciduous-2022-03-28
- document_id: f0c55dnj
  url: https://magic.wizards.com/en/articles/archive/making-magic/deciduous-2022-03-28
  page_key: magic.wizards.com/en/articles/archive/making-magic/deciduous-2022-03-28
  lang: en
  template: drupal
  captured_at: '2022-05-19 07:02:26+00'
  capture_id: 872889
  wayback_url: https://web.archive.org/web/20220519070226id_/https://magic.wizards.com/en/articles/archive/making-magic/deciduous-2022-03-28
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: f0c55dnj
  capture_id: 214689
  url: https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
  wayback_url: https://web.archive.org/web/20240518014331id_/https://magic.wizards.com/en/news/making-magic/deciduous-2022-03-28
  captured_at: '2024-05-18 01:43:31+00'
  template: contentful
  sha256: 9820f46f3ddcc8f149035ece91a10e3f80284c51b580ddb3410d5f0aea5115d2
render_recovery:
- code: unsupported_link
  element: a
  target: mailto:making.magic@hotmail.com
  reason: The archived link opens an email client. The preview kept its text.
  labels:
  - and you can here
  occurrences: 1
---
Today, I'm going to go into some depth on a term R&D has used for a long time but is something I've never delved into much in my column—the term "deciduous." What exactly does it mean and how does it impact how we design sets? Today, I answer those questions.

I think we need to first begin with a different keyword: "evergreen." This term was coined very early on in *Magic*'s existence (although I don't remember by whom) to describe mechanics that *Magic* uses every set or almost every set. This includes things like flying, deathtouch, and trample. These are named mechanics that are just things we use all the time. Usually in sets aimed at beginners, these mechanics have reminder text. For more on the history of evergreen mechanics, you can read my article "[Evergreen Eggs & Ham](/en/articles/makingmagic/2015/06-08-evergreen-eggs-ham)."

The term "deciduous" (which I believe I did coin) was created to label mechanics that aren't quite evergreen but are still mechanics that designers have access to in any set where they want to use them. I like to think of deciduous mechanics as a toolbox full of more specialized tools that are available if needed but aren't expected to be in most sets. As you will see today, how often a deciduous mechanic gets used varies widely. Like evergreen mechanics, a deciduous mechanic can be used in whatever volume is needed, so it could be on one card or many cards.

Today, I'm going to walk through all of the current deciduous mechanics, explain their history, why they're deciduous, and how we tend to use them.

# Anchor Words

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=391892)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=391892)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=You+Meet+in+a+Tavern)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=You+Meet+in+a+Tavern)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Buzzing+Whack-A-Doodle)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Buzzing+Whack-A-Doodle)

Like many things that I'm going to talk about today, anchor words are a little more of a tool than a mechanic, but they are a design resource available to all sets. Anchor words are descriptive text used to differentiate choices in a modal spell. So far, there are three different ways we've used them.

First, to show a conflict. Cards can show each side of a fight, but it's sometimes hard to illuminate the conflict itself, and anchor words do a good job of flavoring two sides. *Fate Reforged*, the first set to use anchor words, built a whole cycle around the conflict between the khans and the dragons.

Second, they also are good for creating a narrative of a design tree where the player must choose what they do next. *Dungeons & Dragons: Adventures in the Forgotten Realms* made very good use of this second technique.

Third, they can be used as a tool to help the players reference a mode for a secondary use. On [Buzzing Whack-a-Doodle](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Buzzing+Whack-a-Doodle) in *Unstable*, the players have to compare which modes they each chose that impacts what effect happens, and having a singular word for each ability makes it much easier to use.

Anchor words have proven to be flavorful and can make the cards more intuitive, so we made them deciduous.

# Blood Tokens

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Blood+Fountain)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Blood+Fountain)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Voldaren+Estate)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Voldaren+Estate)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Strefan%2C+Maurer+Progenitor)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Strefan%2C+Maurer+Progenitor)

Artifact tokens have proven popular as a simple tool to help flavor a set. The key to them is being concepted as a commonly found item that is doing one simple task, usually for a cost, that is applicable to many decks.

Blood tokens were introduced in *Innistrad: Crimson Vow*, so they really haven't had a chance to return yet, and I guess time will tell if they become deciduous, but they were designed such that they could be useful in small doses in future designs. In a game about combat, it's not that hard to create spells that flavorfully care about Blood. Rummaging (R&D speak for discarding and drawing) is, likewise, universal as a mechanic.

# Cantrips

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=139512)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=139512)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=153968)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=153968)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=265156)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=265156)

Cantrips are a slang term for cards that draw you a card as a secondary effect in addition to the main effect of the card. Basically, cantrips don't make you go down a card because they replace themselves.

Cantrips first appeared in *Ice Age* (as a collective thing; [Jeweled Bird](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Jeweled+Bird) from *Arabian Nights* has the honor of being the first card that did it), but all of them were what we now call "slowtrips" because you didn't draw the card until the beginning of your next turn. Interestingly, it was the set *Portal* that first did just "draw a card," and it did it to simplify the effect and remove memory issues (as *Portal* was an entry-level product). Seeing how these played fine, R&D changed over to normal cantrips in *Weatherlight*.

I list cantrips as deciduous because they're not things we go out of our way to make sure are in every set. We use them when we need them, but they're never a requirement.

# Clue Tokens and Investigate

![Tireless Tracker](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=409997&type=card)![Lonis, Cryptozoologist](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=522280)![Elmar, Ulvenwald Informant](https://media.wizards.com/2022/images/daily/en_kNh2dbweWW.png)

Clue tokens began as a tool to solve a problem. We wanted investigate to be a keyword, but having it directly draw you cards was proving to be too powerful. We asked, was there a way to draw half a card? That led us to the idea of an artifact token that required you to spend mana to get the card.

Clue tokens were so successful that they opened the door to artifact tokens as a design tool where we built sets around a single, flavorfully named token that had a basic effect. Unlike all the artifact tokens that followed in its wake, Clue tokens are tied to a named mechanic, investigate. Technically, we are allowed to make Clue tokens without having to "investigate" first, but we've found the word very flavorful.

# Colored Artifacts

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=136212)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=136212)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=174931)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=174931)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=The+Great+Henge)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=The+Great+Henge)

Artifacts go all the way back to *Alpha*, but for many years, all artifacts were colorless. Then in *Future Sight*, we printed [Sarcomite Myr](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Sarcomite+Myr) as a hint that colored artifacts might be something players would see in the future. Interestingly, when we made that card, we were hinting at the return to Mirrodin where the Phyrexians were going to take over as the place we expected colored artifacts to "premiere," but they ended up being used in large number first in *Shards of Alara* to mechanically represent the creatures from the Esper shard.

The early plans had been to use colored artifacts sparingly, but when *Kaladesh* was the third artifact block to cause major play design issues, we realized that we couldn't keep making powerful colorless artifacts (at least not ones without a very niche use case) and needed to come up with a plan to address the issue. After some discussion, R&D adopted the idea of colored artifacts being much more prevalent. We're making so much use of colored artifacts these days that this is probably the category most likely to just become evergreen.

# Curses

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Curse+of+Bloodletting)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Curse+of+Bloodletting)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Fraying+Sanity)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fraying+Sanity)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Curse+of+Vengeance)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Curse+of+Vengeance)

In *Unglued*, I made a card called [Volrath's Motion Sensor](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Volrath%27s+Motion+Sensor) that made another player balance the card on the back of their hand. Because it was literally touching them, and it was an *Un-* set, I made it an "enchant player." At the time, that wasn't a thing. Flash-forward several years, and I'm working on the initial *Innistrad* design. The design team was tickled by the idea of curses represented by enchantments, and I recommended we make them enchant player. The total package was a flavor hit and, due to the ease by which we can use it, Curses became something we've revisited whenever we're on a world where they make sense.

# Cycling

![Brand](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=5564&type=card)![Decree of Silence](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=46430&type=card)![Ziatora's Proving Ground](https://media.wizards.com/2022/snc/en_zwNEYy5dG1.png)

Cycling, created by Richard Garfield, first appeared in the design for *Tempest*, but got removed because the set had too much going on. It would then make it to print a year later in *Urza's Saga* where it was one of the main two mechanics in the set and block. It was then the first non-evergreen named mechanic to be reused, returning in *Onslaught* block. It has gone on to be the most used non-evergreen, non-deciduous mechanic, appearing in *Time Spiral* block, *Shards of Alara* block, *Amonkhet* block, and *Ikoria: Lair of Behemoths*, as well as in various supplemental sets, like *Modern Horizons*.

But wait, what is it doing here? Cycling isn't deciduous. It is now. As of *Streets of New Capenna*, we've added it to deciduous status. We wanted to do the arc/shard versions of the Triomes, and we didn't want to wait until we had a three-color set that also had cycling, so we made the decision to make the cycle and have cycling appear on only those five cards. This decision is a sign of some larger movements in R&D that I will get to at the end of this article.

# Double-Faced Cards

 

![Bloodline Keeper](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=227061&type=card)

![Lord of Lineage](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=227072&type=card)

![Nicol Bolas, the Ravager](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=447354&type=card)

![Nicol Bolas, the Arisen](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=447355&type=card)

![Agadeem's Awakening](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=491723&type=card)

![Agadeem, the Undercrypt](https://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=491724&type=card)

Double-faced cards first appeared in another trading card game Wizards makes called *Duel Masters*. When we were trying to solve how to mechanically execute on Werewolves, *Innistrad* Design Team Member Tom LaPille, who had worked on *Duel Masters*, suggested using double-faced cards. Originally, the plan was to have a one-sided card that went into the deck that summoned the double-faced version, but the printers couldn't guarantee that the two cards would always appear together in booster packs, so we changed to just having the double-faced cards and created checklist cards that allowed you to represent them in a deck if you didn't have opaque sleeves.

While at first controversial both inside and outside of Wizards, they went on to become quite popular with the players. *Innistrad* introduced transforming double-faced cards (TDFCs) that always were played as the first face but had a means to change to the second face, and sometimes back again.

DFCs returned in *Magic Origins* with five legendary creatures that could change into planeswalker versions of themselves (*Core Set 2019* would do this with [Nicol Bolas, the Ravager](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Nicol+Bolas%2C+the+Ravager)). They would return in *Shadows over Innistrad* block, with *Eldritch Moon* introducing a new kind of DFC, meld cards. These were cards where if you got the right two on the battlefield at once, they transformed into one giant permanent (inspired by [B.F.M.](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=9844) from *Unglued*).

New TDFCs that transformed into lands showed up in *Ixalan* block. *Zendikar Rising* introduced modal double-faced cards (MDFCs) where you could play either side of the card from your hand, but they never transformed into the other side.

MDFCs also appeared in *Kaldheim* and *Strixhaven: School of Mages*. TDFCs returned in *Innistrad: Midnight Hunt* and *Innistrad: Crimson Vow*, and they showed up on Sagas that turned into creatures in *Kamigawa: Neon Dynasty*.

Double-faced cards have proven to hit the trifecta of having a very deep well of design, creating amazing flavor opportunities, and being quite popular among the players. This has caused R&D to use them a lot as of late (with six of the last seven premiere sets having DFCs). That volume is going to slow down (with none appearing in *Streets of New Capenna*, for example), but will be a recurring tool that R&D is going to make use of.

# Food Artifact Tokens

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Oko%2C+Thief+of+Crowns)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Oko%2C+Thief+of+Crowns)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Gyome%2C+Master+Chef)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gyome%2C+Master+Chef)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=The+Underworld+Cookbook)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=The+Underworld+Cookbook)

Food tokens first appeared in *Throne of Eldraine* prompted by the success of Clues and Treasure artifact tokens. It turned out Food played a big role in a lot of fairy-tale tropes, so it made sense in the set. Its tie to life was a flavor homerun. Over time, we've found several sets where Food made sense flavorfully, so it's been something R&D has been happy to reuse. The one challenge to be careful with is making sure there's not so much life gain that it dramatically slows down games.

# Hybrid Mana

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=83720)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=83720)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=158106)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=158106)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ashiok%2C+Dream+Render)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ashiok%2C+Dream+Render)

Hybrid mana is a mana symbol of two different colored mana that allows you to pay either of the two colors. It first appeared in original *Ravnica* block. It then showed up in large number (about half the set) as the major theme of *Shadowmoor* block.

Hybrid mana has been used in many sets (*Alara Reborn*, *Fate Reforged*, *Throne of Eldraine*, *Ikoria: Lair of Behemoths*, *Zendikar Rising*, *Jumpstart*, and *Strixhaven: School of Mages*) and has proven to be a very versatile design tool. It allows multiple colors access to cards and abilities. It adds colors to color identity without increasing color requirements. It can subtly convey flavor. It's probably the best example of a deciduous mechanic in that it performs useful functions that help solve larger design issues yet is not necessary for every design.

# Protection

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=274)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=274)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=46429)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=46429)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=464065)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=464065)

Protection is a complex mechanic that appeared in *Alpha* that helps protect your things from certain subsets of cards. (The latest reminder text is "This \[object\] can't be blocked, targeted, dealt damage, enchanted, or equipped by anything \[quality\].")

Protection was evergreen for many years but was changed to deciduous because of its complexity. A few years back, it was sort of returned to evergreen status but is sporadically used, so I wasn't sure whether to label it evergreen or deciduous. My gut says it's slightly more evergreen than deciduous right now, but I wanted this article to be thorough, so I chose to include it.

# Prowess

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Monastery+Mentor)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Monastery+Mentor)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=426850)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=426850)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Stormwing+Entity)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Stormwing+Entity)

Prowess is an ability that grants creatures +1/+1 until end of turn whenever you cast a noncreature spell. It first appeared as the Jeskai mechanic in *Khans of Tarkir*. It quickly became evergreen as a mostly blue and red mechanic. Over time we found that it had issues with certain types of designs and got changed to be deciduous. Not every set wants it, but in the sets that do, it's very useful.

# Sagas

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=History+of+Benalia)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=History+of+Benalia)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Kiora+Bests+the+Sea+God)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kiora+Bests+the+Sea+God)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Urza%27s+Saga)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Urza%27s+Saga)

Sagas are an enchantment subtype that has a series of different effects that happen over several turns. The mechanic premiered in *Dominaria* to represent the telling of a story on a card. It was mechanically based on an earlier version of the design of planeswalkers (rejected because it felt like the planeswalkers were lacking agency, but the prescriptive nature lines up well with the flavor of a story).

Sagas were a big hit and have been brought back numerous times (*Theros Beyond Death*, *Kaldheim*, *Kamigawa: Neon Dynasty*, and on a single card in *Modern Horizons 2*). The flavor of stories works well on planes based on top-down narrative sources or on any return where we can tell stories of what happened on previous visits. Its popularity and flexibility promoted it to deciduous status.

# Split Cards

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=27166)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=27166)

[![](https://i.ormos.uk/ff/43/ff43b5555cd2250f51d92634c3765ddb07a3e10d4d85a90e909a57aae8696417.jpg)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Crime+%2F%2F+Punishment)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=368950)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=368950)

Split cards are two different spells on a single card that allow you to cast one of them. They were originally designed for *Unglued 2*, the *Un-* set that never saw print, but ended up premiering in *Invasion* where each mini card was one of two ally colors.

Split cards have returned numerous times with various tweaks. *Apocalypse* had split cards of enemy colors. *Planar Chaos* had split cards of the same color. *Dissension* had split cards of different two-color gold cards. *Dragon's Maze* had split cards with the mechanic fuse, which let you cast either or both cards. *Guilds of Ravnica* and *Ravnica Allegiance* had split cards of the same two-color pair, one a traditional gold card and the other a hybrid card. *Amonkhet* had a mechanic called aftermath where you cast one card from your hand and the other from your graveyard.

Split cards have become fans favorites and do a good job of creating fun modal cards.

# Treasure Artifact Tokens

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Pitiless+Plunderer)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Pitiless+Plunderer)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Ragavan%2C+Nimble+Pilferer)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ragavan%2C+Nimble+Pilferer)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Old+Gnawbone)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Old+Gnawbone)

Treasure artifact tokens allow you to sacrifice them to add one mana of any color to your mana pool. Original *Theros* block had two cards, [King Macar, the Gold-Cursed](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=King+Macar%2C+the+Gold-Cursed) and [Gild](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Gild), that made Gold artifact tokens that did something similar (except you didn't have to tap them to use them). When we were designing *Ixalan* block, we decided to tweak Gold tokens, adding the tap as a cost (because of how they interacted with the mechanic improvise from *Aether Revolt*), and changed their name to Treasure to make them more flexible in what they could represent.

Treasure tokens returned in *Ravnica Allegiance* and then again in *Core Set 2020*. In the latter, the tokens were made predefined, meaning the ability was now reminder text rather than rules text. Treasure showed up in *Strixhaven: School of Mages* and *Dungeons & Dragons: Adventures in the Forgotten Realms.* It was in the D&D set that Treasure first showed up on an artifact creature card ([Mimic](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Mimic)) and created a card that could turn a permanent into a Treasure ([Minimus Containment](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Minimus+Containment)).

Treasure has proven to be both mechanically and flavorfully synergistic and is a tool I expect R&D to use in many sets to come.

# Vehicles

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&multiverseid=417808)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=417808)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Esika%27s+Chariot)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Esika%27s+Chariot)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Shorikai%2C+Genesis+Engine)](https://web.archive.org/web/20220328000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Shorikai%2C+Genesis+Engine)

Vehicles are artifacts that can be temporarily turned into creatures, usually by tapping creatures (aka crewing them). They first appeared as a mechanic in *Kaladesh* block but became deciduous almost immediately. Vehicles aren't evergreen because, as a concept, they're not core to every world, so we use them where they're flavorful, but they do get used in most sets.

# Looking Toward the Future

Before I wrap up for today, I want to talk a little bit about a shift in R&D philosophy concerning deciduous mechanics. We've always been a bit stingy with them because we've been wanting to be careful with vocabulary overload. But the shift of *Magic*'s core in tabletop to larger formats, with smaller formats having a greater presence online where we can message better, has us rethinking our general philosophy. The best example of this is us making cycling deciduous, something we'd previously chosen not to do. I'm hoping this article can start a dialogue with the audience about what mechanics you'd like to see become deciduous.

Let me make a few notes about things we care about:

1.  The goal here is not to create a giant list of named mechanics to make deciduous. As you can see above, most things in this list are very functional things that allow designers to capture specific design needs. R&D is considering adding only a handful of mechanics.
2.  A lot of the usefulness of something being deciduous is the ability to add it in small doses in sets. Please keep that in mind.
3.  One of the areas we're considering is where we have a keyword for something but write it out much of the time.
4.  Finally, deciduous mechanics want to be things that have wide functionality and utility. What tools would allow designers to do cool fine-tuning in sets?

I, and the rest of R&D, are eager to hear your thoughts on this topic. While normally I enjoy you all emailing me (and you can here), this is a topic that I'd love to discuss more in the public space so that there can be a dialogue between players. Conversations with me can be started through any of my social media accounts ([Twitter](https://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), [Instagram](http://instagram.com/mtgmaro), and [TikTok](https://www.tiktok.com/@markrosewater)). Let me know what you think should be deciduous.

Join me later in the week next week for my first *Streets of New Capenna* preview article.

Until then, may you let your thoughts be heard.

 

##### #917: Lorwyn with Aaron Forsythe

37:23

I sit down with Designer Aaron Forsythe to talk about the design of *Lorwyn*.

[Listen and read the transcript](/podcasts/88e0a810709e84f50c212547c90453f2569d651ae7bd200d516f19545e31afeb) · [Download MP3 Format](https://media.ormos.uk/88/e0/88e0a810709e84f50c212547c90453f2569d651ae7bd200d516f19545e31afeb.mp3?download=1)

  

 

##### #918: Stories from Japan

30:56

One of the cool perks of my job is that I've had a lot of opportunity to travel to other countries. The country I've visited the most is Japan. In this podcast, I share three stories from three different visits to the Land of the Rising Sun.

[Listen and read the transcript](/podcasts/836db4403648681f9ddb8baa76f0fde871e529a2cebd586b9d87fb547d6f1e7a) · [Download MP3 Format](https://media.ormos.uk/83/6d/836db4403648681f9ddb8baa76f0fde871e529a2cebd586b9d87fb547d6f1e7a.mp3?download=1)

*   [**Episode 916**](/podcasts/f5e49d52dccbe159c13e7dcf0c81fc1fd9ca31bf052744e2391b8744bef66d92) Card Frames · [MP3](https://media.ormos.uk/f5/e4/f5e49d52dccbe159c13e7dcf0c81fc1fd9ca31bf052744e2391b8744bef66d92.mp3?download=1)
*   [**Episode 915**](/podcasts/251f0318703d3c691300a943e755e05f6731fe609b00d868d43a6f998982616c) New World Order with Matt Place · [MP3](https://media.ormos.uk/25/1f/251f0318703d3c691300a943e755e05f6731fe609b00d868d43a6f998982616c.mp3?download=1)
*   [**Episode 914**](/podcasts/28d92f06913cfa6fb2d234f817a05bae075ac064cb1c6b67e4206c519fdf5cb5) Initial Ideation · [MP3](https://media.ormos.uk/28/d9/28d92f06913cfa6fb2d234f817a05bae075ac064cb1c6b67e4206c519fdf5cb5.mp3?download=1)