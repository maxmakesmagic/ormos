---
id: 1ffk28rr
kind: article
lang: en
path: /en/articles/youmakethecard/2002/08-27-you-make-the-card-step-20
title: You Make The Card - Step 20
published: '2002-08-27'
column_slug: youmakethecard
column: You Make the Card
authors:
- slug: brianschneider
  name: Brian Schneider
  byline: "Brian Schneider, Magic developer"
detected_lang: en
metadata_evidence:
  title:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtgcom/feature/85
    lang_detected: en
    capture_id: 815967
    url: https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
    captured_at: '2009-06-04 15:39:45+00'
    rule: aspx.article_heading
  published:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtgcom/feature/85
    lang_detected: en
    capture_id: 815967
    url: https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
    captured_at: '2009-06-04 15:39:45+00'
    rule: aspx.byline_date
  authors:
    page_key: wizards.com/magic/magazine/article.aspx?x=mtgcom/feature/85
    lang_detected: en
    capture_id: 815967
    url: https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
    captured_at: '2009-06-04 15:39:45+00'
    rule: aspx.byline
  column:
    page_key: wizards.com/default.asp?x=mtgcom/feature/85
    lang_detected: en
    capture_id: 2023198
    url: http://www.wizards.com/default.asp?x=mtgcom/feature/85,,pt,0
    captured_at: '2005-04-20 21:36:22+00'
    rule: registry.known_article
    registry_match: registry.explicit
sources:
- document_id: 1ffk28rr
  url: https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
  page_key: wizards.com/magic/magazine/article.aspx?x=mtgcom/feature/85
  lang: en
  template: aspx
  captured_at: '2009-06-04 15:39:45+00'
  capture_id: 815967
  wayback_url: https://web.archive.org/web/20090604153945id_/https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
- document_id: 1ffk28rr
  url: http://www.wizards.com/default.asp?x=mtgcom/feature/85,,pt,0
  page_key: wizards.com/default.asp?x=mtgcom/feature/85
  lang: en
  template: classic_asp
  captured_at: '2005-04-20 21:36:22+00'
  capture_id: 2023198
  wayback_url: https://web.archive.org/web/20050420213622id_/http://www.wizards.com/default.asp?x=mtgcom/feature/85,,pt,0
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 1ffk28rr
  capture_id: 815967
  url: https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
  wayback_url: https://web.archive.org/web/20090604153945id_/https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/85
  captured_at: '2009-06-04 15:39:45+00'
  template: aspx
  sha256: dc6b80efd3d95f38b349a243923d944e2da3b1c83af5934977d17db38c385663
render_recovery:
- code: legacy_card_link
  element: a
  target: javascript:autoCardWindow('Birds_of_Paradise')
  reason: The archived link uses the old Wizards card popup. The preview kept the
    card text.
  labels:
  - Birds of Paradise
  occurrences: 2
- code: legacy_card_link
  element: a
  target: javascript:autoCardWindow('Llanowar_Elves')
  reason: The archived link uses the old Wizards card popup. The preview kept the
    card text.
  labels:
  - Llanowar Elves
  occurrences: 1
- code: unsupported_link
  element: a
  target: javascript:alert("not implemented yet (personregister)");
  reason: The archived link runs JavaScript. The preview kept its text.
  labels:
  - HERE
  occurrences: 1
- code: unsupported_link
  element: a
  target: javascript:alert("not implemented yet (loginsurvey)");
  reason: The archived link runs JavaScript. The preview kept its text.
  labels:
  - HERE
  occurrences: 1
- code: unsupported_link
  element: a
  target: javascript:alert("not implemented yet (mail)");
  reason: The archived link runs JavaScript. The preview kept its text.
  labels:
  - editor@wizards.com
  occurrences: 1
---
I have good news and bad news. The good news is that Mr. Babycakes will be appearing in the set codenamed "Jack," the last set in the *Onslaught* block.

<table>&#10;  <tbody><tr>&#10;    <td>&#10;      <img alt="Mr. Babycakes" src="https://www.wizards.com/global/images/mtgcom_feature_85_pic1_en.jpg">&#10;      <br>&#10;      <i>Mr. Babycakes and his new art.</i>&#10;    </td>&#10;  </tr>&#10;</tbody></table>

The bad news is that the Jack development team has decided that Mr. Babycakes, in its current form (![1 Mana](https://i.ormos.uk/6b/4c/6b4cf558eab279fb9414f146ebdd0e0705ec92984fec530597dd2a3bce43ce24.gif)![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif)![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif), 0/3), is too good to print.

Before I go further, let me explain.

It’s the development team’s responsibility to evaluate and test each card individually. If and when we determine that a card’s too good, naturally, we have to make a change. This happens all the time and cards rarely get printed exactly as they’ve been designed. We knew there was a chance of such a change being necessary for Mr. Babycakes when we first gave you the size and cost options, but [Mark did warn everyone](https://web.archive.org/web/20020827000000/https://www.wizards.com/Magic/Magazine/Article.aspx?x=mtgcom/feature/45), so hopefully this isn't too much of a surprise. Keeping that in mind, I’ll explain the problem with Mr. Babycakes as a ![1 Mana](https://i.ormos.uk/6b/4c/6b4cf558eab279fb9414f146ebdd0e0705ec92984fec530597dd2a3bce43ce24.gif)![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif)![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif), 0/3 creature.

First turn: Birds of Paradise or Llanowar Elves.  
 Second turn: Mr. Babycakes. 

That may not seem like a good explanation at first (and, I suppose, it isn’t), but it turns out that if the 0/3 Mr. Babycakes hits that table by the second turn, most decks simply cannot handle him. He gets too big too fast, and consequentially, outgrows much of the available removal in our future environment. I can’t tell you how many times an early 11/14 Mr. Babycakes has throttled me (in part, that’s because he’s usually moved his +1/+1 counters onto the Birds of Paradise, but still.).

So the development team will now propose three new options for you to choose from:

**Mr. Babycakes #1:** ![1 Mana](https://i.ormos.uk/6b/4c/6b4cf558eab279fb9414f146ebdd0e0705ec92984fec530597dd2a3bce43ce24.gif) ![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif) ![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif) , 0/1.

We consider this an interesting option because while Mr. Babycakes #1 may come into play as quickly as the original, it’s quite a bit easier to handle. This version is far more vulnerable in the early game than its predecessor. That said, after the first few turns Mr. Babycakes #1’s growth will be just as dramatic and just as quick as the original’s.

**Mr. Babycakes #2:** ![3 Mana](https://i.ormos.uk/7f/5d/7f5d2f1e55eaa9d19a9a23027b63bfbb5b39dbf8642160dda1a477a03df23a6a.gif) ![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif) , 0/3.

On one hand, option #2 seems to be “just a more expensive version of the original card.” On the other hand, this card is much easier to play in decks that aren’t running a lot of green-mana-producing lands. You can splash Mr. Babycakes #2 in any deck and you won’t be forced to play predominantly green. A big plus... And, like the original, it’ll live through many of the environment’s available removal spells.

**Mr. Babycakes #3:** ![2 Mana](https://i.ormos.uk/f9/cc/f9cc8a15b009997919d58ad79964384351495d1b6c9231f938316577453038a8.gif) ![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif) ![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif) , 0/4.

Option #1 is the little Babycakes. Option #2 is the mid-sized Babycakes. Option #3 is clearly the BIG Babycakes. While you’re moving your counters from Mr. Babycakes to another creature, “Big” Babycakes is easily the most difficult of the three to remove from play. That said, you pay for this with the ![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif)![Green Mana](https://i.ormos.uk/d9/d5/d9d556256faf839099c06019302393fab57e6e9a77769d6f6813a7c961c4cb59.gif) in its mana cost, making it difficult to splash in multicolored decks.

The development team believes these three options to be both fun, and safe to print. We eagerly await your decision.

Register HERE - Vote HERE

This vote will run until midnight Monday morning, September 2.

* * *

The results of last week's vote:

![Mr. Babycakes art vote](https://www.wizards.com/global/images/mtgcom_feature_85_pic2_en.jpg)

* * *

*Send questions and comments to editor@wizards.com.*