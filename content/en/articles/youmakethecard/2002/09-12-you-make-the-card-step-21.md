---
id: zm2ygp3q
kind: article
lang: en
path: /en/articles/youmakethecard/2002/09-12-you-make-the-card-step-21
title: You Make The Card - Step 21
published: '2002-09-12'
column_slug: youmakethecard
column: You Make the Card
authors:
- slug: markrosewater
  name: Mark Rosewater
  byline: "Mark Rosewater, R&D senior designer"
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
    lang_detected: en
    capture_id: 1244773
    url: https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
    captured_at: '2021-10-20 13:28:16+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
    lang_detected: en
    capture_id: 1244773
    url: https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
    captured_at: '2021-10-20 13:28:16+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
    lang_detected: en
    capture_id: 1244773
    url: https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
    captured_at: '2021-10-20 13:28:16+00'
    rule: drupal.div_author
  column:
    page_key: wizards.com/default.asp?x=mtgcom/feature/89
    lang_detected: en
    capture_id: 2023549
    url: http://wizards.com/default.asp?x=mtgcom/feature/89,,pt,0
    captured_at: '2005-01-26 15:15:03+00'
    rule: classic.column_marker
    registry_match: registry.explicit
sources:
- document_id: zm2ygp3q
  url: https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
  page_key: magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
  lang: en
  template: drupal
  captured_at: '2021-10-20 13:28:16+00'
  capture_id: 1244773
  wayback_url: https://web.archive.org/web/20211020132816id_/https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
- document_id: zm2ygp3q
  url: http://wizards.com/default.asp?x=mtgcom/feature/89,,pt,0
  page_key: wizards.com/default.asp?x=mtgcom/feature/89
  lang: en
  template: classic_asp
  captured_at: '2005-01-26 15:15:03+00'
  capture_id: 2023549
  wayback_url: https://web.archive.org/web/20050126151503id_/http://wizards.com/default.asp?x=mtgcom/feature/89,,pt,0
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: zm2ygp3q
  capture_id: 1244773
  url: https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
  wayback_url: https://web.archive.org/web/20211020132816id_/https://magic.wizards.com/en/articles/archive/you-make-card-step-21-2002-09-12
  captured_at: '2021-10-20 13:28:16+00'
  template: drupal
  sha256: 9e28fcf576b15c81acd2b5ef0f4aefe1c31d34446c7c616ffcba157728246bf2
render_recovery: []
---
The goal of **“[You Make the Card](https://web.archive.org/web/20020912000000/http://archive.wizards.com/default.asp?x=mtgcom/columnarchive&column=youmakethecard)”** is to give all of you a sense of what it’s like to work on a **Magic** card set. This week you’ll experience a common R&D phenomenon – dual processing. You see, Mr. Babycakes is set to appear in Jack (the codename for the spring 2003 expansion), and we are running out of time to finalize the card. As such, this step of “You Make the Card” is not one but two different tasks stuck together.

First, it’s time to pick Mr. Babycakes’ real name. (Don’t worry, I’m sure “Mr. Babycakes” will stick as an unofficial nickname for the card.) Second, it’s time to start submitting flavor text for Mr. Babycakes.

But before we get to this week’s step, it’s time to find out what happened last step. Developer Brian Schneider had come to you to ask how you all wanted to tweak Mr. Babycakes since his original stats proved too good in playtesting. The vote was close, but 0/3 for ![](https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/colorless3.gif)![](https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/green.gif) won by a hair. The final vote:

[](https://web.archive.org/web/20020912000000/http://archive.wizards.com/default.asp?x=mtgcom/columnarchive&column=youmakethecard)

<table><tbody><tr><td><b>Size and Cost</b></td>&#10;			<td> </td>&#10;			<td><b>Votes</b></td>&#10;		</tr><tr><td>0/3 for <img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/colorless3.gif"><img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/green.gif"></td>&#10;			<td>2073</td>&#10;			<td>35.1%</td>&#10;		</tr><tr><td>0/4 for <img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/colorless2.gif"><img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/green.gif"><img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/green.gif"></td>&#10;			<td>1919</td>&#10;			<td>32.5%</td>&#10;		</tr><tr><td>0/1 for <img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/colorless1.gif"><img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/green.gif"><img src="https://magic.wizards.com/sites/all/modules/custom/wiz_autocard/wiz_manacost/manasymbols/green.gif"></td>&#10;			<td>1909</td>&#10;			<td>32.4%</td>&#10;		</tr><tr><td><b>Total</b></td>&#10;			<td><b>5901</b></td>&#10;			<td><b>100.0%</b></td>&#10;		</tr></tbody></table>

### The Name

After receiving a flood of entries we’ve narrowed the names down to a top ten. As with the other creative elements of the card, we’ll reveal the names’ creators after the voting is complete.

The top ten names (in alphabetical order) are:

> 1) Evolutionary Force  
>  2) Forgotten Ancient  
>  3) Guardian of the Wild Spirit  
>  4) Hand of Creation  
>  5) Lifeweb Elemental  
>  6) Moss Elemental  
>  7) Protonem  
>  8) Spirit of Nature  
>  9) Verdant Nexus  
>  10) Wildwood Sentinel

You must be registered in order to vote (and you can register **here**). Vote **[here](https://web.archive.org/web/20020912000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=ymtc_step21)** to pick your favorite name. Deadline for the name vote is midnight, Sunday, September 22nd.

### The Flavor Text

Mr. Babycakes has a lot of rules text. A lot. This means there isn’t a lot of space for flavor text. In fact, there’s but a single line available. That means Mr. Babycakes’ flavor text has to be short and sweet. The maximum length is forty characters (and yes, that counts everything – spaces, punctuation, everything). For more flavor text tips, check out Rei Nakazawa's "[Adding a Little Flavor](https://web.archive.org/web/20020912000000/https://magic.wizards.com/en/articles/archive/tales-beyond-veil-2005-06-13)" article.

To speed the process, we are restricting players to one entry each. Submit your flavor text **[here](https://web.archive.org/web/20020912000000/http://archive.wizards.com/Magic/Magazine/Article.aspx?x=ymtc_step22)**. Deadline for the flavor text submission is midnight, Sunday, September 22nd.

Mark Tedin is currently working on the final art. We’ll have one last step to choose the flavor text and Mr. Babycakes will be complete.

*Send questions and comments to editor@wizards.com.*