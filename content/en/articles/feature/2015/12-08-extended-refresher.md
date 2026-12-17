---
id: vk6hsca5
kind: article
lang: en
path: /en/articles/feature/2015/12-08-extended-refresher
title: Extended Refresher
published: '2015-12-08'
column_slug: feature
column: Feature
authors:
- slug: wizardsofthecoast
  name: Wizards of the Coast
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    lang_detected: en
    capture_id: 599670
    url: https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    captured_at: '2022-07-04 09:08:49+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    lang_detected: en
    capture_id: 599670
    url: https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    captured_at: '2022-07-04 09:08:49+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    lang_detected: en
    capture_id: 599670
    url: https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    captured_at: '2022-07-04 09:08:49+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    lang_detected: en
    capture_id: 599670
    url: https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
    captured_at: '2022-07-04 09:08:49+00'
    rule: drupal.posted_in_link
    registry_match: registry.explicit
sources:
- document_id: vk6hsca5
  url: https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
  page_key: magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
  lang: en
  template: drupal
  captured_at: '2022-07-04 09:08:49+00'
  capture_id: 599670
  wayback_url: https://web.archive.org/web/20220704090849id_/https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: vk6hsca5
  capture_id: 599670
  url: https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
  wayback_url: https://web.archive.org/web/20220704090849id_/https://magic.wizards.com/en/articles/archive/extended-refresher-2001-12-04
  captured_at: '2022-07-04 09:08:49+00'
  template: drupal
  sha256: 9a0e9305a5a9a3645fe9acd7faf65a79ec9b7ea95a0722025ae07c201490816b
render_recovery: []
---
*John Carter*

The winter months this year bring with them the Pro Tour Qualifier season enjoyed by both new and old players-- Extended. With the changing of the season, tournament players and staff must adjust and update their thinking to adapt to the new environment. The rules are all the same though some rules may apply that could previously be ignored (Enchant Worlds and Poison effects are still in Extended though it is unlikely there will be any real need for rulings in this realm). The core coverage here is likely card interactions for popular Extended cards at the PTQ level. Complete card texts for cards referenced in this article can be found at the end.

### Graveyard Order Matters:

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Phyrexian+Furnace)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Phyrexian+Furnace)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Krovikan+Horror)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Krovikan+Horror)

*The Horror must be in the graveyard before the final  
 main phase ends for its ability to trigger that turn*

In the Standard (T2) environment of late, graveyard order was a moot point. Current Standard graveyard manipulation is targeted or merely disregards card order. This is not true with several Extended cards. Death Spark (AL), **Krovikan Horror** (AL), and **Phyrexian Furnace** (WL) depend on graveyard order in one way or another. Death Spark is an unlikely card at best, and Krovikan Horror is not expected given that its best friend **Survival of the Fittest** is banned. The only tricky point to recall is that Krovikan Horror's trigger is "at end of turn" which means the creature must be in the graveyard before the final main phase ends, or the ability won't trigger that turn. If a player says, "before the end of your turn" and dumps the Horror, it's stuck. They should specify, "before the end of your main phase" or the less revealing "before the end of turn step."

Phyrexian Furnace is an entirely different situation. Two major deck designs, Oath-based decks and Reanimator use the graveyard extensively in one way or another, and part of the popular mono-blue Trix card drawing engine runs on graveyard contents. The three key points to remember are:

1.  All triggered abilities use the stack.
2.  The last part of resolving a spell is putting the card into play or into the graveyard.
3.  Indeterminate values are calculated on resolution.

**Example #1**

Bob activates his **Oath of Druids** and reveals cards, including a **Gaea's Blessing**, until he reveals a creature or empties his library. The creature is put into play if applicable, and then the other revealed cards are put into the graveyard, triggering Gaea's Blessing. Bob then puts the trigger on the stack and passes priority. At this time a player may respond to the trigger by removing the bottom and / or target card (such as the offending Gaea's Blessing) from the game.

Monty: would you put here, side by side Oath of Druids and Gaea's Blessing  
 caption: All triggered abilities use the stack>

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Entomb)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Entomb)

[![](https://i.ormos.uk/98/0c/980c69df7b201f340246dfbdfe293d6c9c9d2ea64c545520f5e64f3f3d854103.jpg)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Crosis%2C+the+Purger)

*The last part of resolving a spell is putting  
 the card into play or into the graveyard.*

**Example #2**

Darwin plays an Entomb and searches his library for Crosis, the Purger. The dragon is put into the graveyard, and the Entomb goes on top of it. Thus, if a Phyrexian Furnace's remove-the-bottom-card ability is used, it will actually be removing the creature card, not the Entomb. This is often misrepresented by putting the Entomb in the graveyard and then putting the searched card on top.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Accumulated+Knowledge)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Accumulated+Knowledge)

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Intuition)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Intuition)

*How many cards are drawn is determined  
 when Accumulated Knowledge resolves* 

**Example #3**

Kai plays an **Intuition**, reveals three **Accumulated Knowledges**, and puts one of them into his hand and the others into his graveyard. When he plays the third Knowledge, there are two in the graveyard. His opponent responds but tapping a Phyrexian Furnace to remove the bottom Accumulated Knowledge (see Ex. #2) and then spends 1 and sacrifices the Furnace targeting the second Knowledge. When the Knowledge on the stack resolves, it counts Knowledges in the graveyard and finds none. Kai draws 1 + 0 cards, not 3.

**Other Cards to Remember:**

[![](https://i.ormos.uk/5d/69/5d6968aa043ffac3bf3ade494de6095671183eeee0c9c800ee6c7ce579e1c341.jpg)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Impulse)

**Impulse** has had errata for a long time. Players do not shuffle from Impulse.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Academy+Rector)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Academy+Rector)

**Academy Rector's** triggered ability removes the Rector when the ability resolves-- if the Rector is not there when the trigger resolves (Phyrexian Furnace strikes again), the ability does nothing.

[![](https://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Tithe)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tithe)

**Tithe** and **Land Grant** allow a player to search for Plains or Forests respectively as well as the dual lands that count as either of those land types respectively. For example, they could each search for a **Savannah**.

[![](https://i.ormos.uk/cf/ac/cfacd63a626da4b47b958dc616a15d7ab28175164d3268957cbd0afd137f18fd.jpg)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Phyrexian+Negator)

If a **Phyrexian Negator** takes lethal damage, it will be destroyed as a state-based effect just before its triggered ability goes on the stack- it cannot be sacrificed to itself in this case.

[![](https://i.ormos.uk/99/67/99677c5cfe6ec3dc163e04961f7b90d6852c586f5b55eaf788e8dcc3f8c31406.jpg)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yavimaya+Elder)

If a player activates a **Yavimaya Elder**, the lands are searched for before the draw effect resolves. Other spells or abilities may be added to the stack after the search resolves but before the draw (such as **Enlightened Tutor**).

[![](https://i.ormos.uk/ba/97/ba975cffdc24ed6537e727e969ef2ad559c540874c01588d8cac80a0d2428e03.jpg)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Firestorm)

The life for **Hatred** and discards for **Firestorm** are costs on announcement.  
 (these two are reminders)

[![](https://i.ormos.uk/d5/b5/d5b52164665f7ee6ae868531349d40ef8c12da62659525ef7354119e099f88cb.jpg)](https://web.archive.org/web/20151208000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Recall)

The discards for **Recall** and life loss for **Vampiric Tutor** is done on resolution. (these two are functional changes from the original versions though the changes are not particularly new.)

It is hoped that this refresher course helps everyone in the current season. Best of luck to everyone in all of his or her events.

   