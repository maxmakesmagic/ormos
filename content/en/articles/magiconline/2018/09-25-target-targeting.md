---
id: 9vp9fyf8
kind: article
lang: en
path: /en/articles/magiconline/2018/09-25-target-targeting
title: 'Target: Targeting'
published: '2018-09-25'
column_slug: magiconline
column: Magic Online
authors:
- slug: christopher-bellach-36e01f58
  name: Christopher Bellach
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    lang_detected: en
    capture_id: 827443
    url: https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    captured_at: '2021-12-08 04:45:16+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    lang_detected: en
    capture_id: 827443
    url: https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    captured_at: '2021-12-08 04:45:16+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    lang_detected: en
    capture_id: 827443
    url: https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    captured_at: '2021-12-08 04:45:16+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    lang_detected: en
    capture_id: 827443
    url: https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
    captured_at: '2021-12-08 04:45:16+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: 9vp9fyf8
  url: https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
  page_key: magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
  lang: en
  template: drupal
  captured_at: '2021-12-08 04:45:16+00'
  capture_id: 827443
  wayback_url: https://web.archive.org/web/20211208044516id_/https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 9vp9fyf8
  capture_id: 827443
  url: https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
  wayback_url: https://web.archive.org/web/20211208044516id_/https://magic.wizards.com/en/articles/archive/magic-online/target-targeting-2018-09-25
  captured_at: '2021-12-08 04:45:16+00'
  template: drupal
  sha256: 032721a5e4d2992371e3cc2a894d5b36fff78687ba7325bda81b0a3a84ff77d9
render_recovery:
- code: unsupported_link
  element: a
  target: mailto:MagicOnlineFeedback@wizards.com
  reason: The archived link opens an email client. The preview kept its text.
  labels:
  - MagicOnlineFeedback@wizards.com
  occurrences: 1
---
Welcome back, fellow Planeswalkers and fans of *Magic Online*. This is Christopher Bellach again, client developer, and I have another exciting upgrade for *Magic Online* to share with you all. First, a little context as to why we decided to make this change.

Have you ever been in Game 3 of a match and you just need to draw your [Aurelia's Fury](https://web.archive.org/web/20180925000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Aurelia%27s+Fury) to burn your opponent out? Miraculously, your next draw is that very card, and you snap-play it as fast as you can. But your opponent only takes 1 damage because the *Magic Online* targeting indicators covered up a critical part of the interface that should have allowed you to choose how much damage the spell would do to your opponent? Well players, rejoice, as we have worked diligently to design a new targeting indicator system to make sure this problem will be a thing of the past.

Before we get to what the new targeting looks like, I want to take you through the iterations we made before coming to the design that made it to release. While the player targeting was the most problematic, we wanted to use consistent iconography to relay targeting information when targeting cards in all zones. Our first iteration was inspired by the iconography that map apps use to point to specific locations.

Round 1

![](https://i.ormos.uk/e9/56/e956a4e7b8d915e4813a14a47c31a7763ed65d864fad07d1c14a5087bfaa9af0.png)![](https://i.ormos.uk/f4/1f/f41f4e1a7ee80785d5507ccae338b97dbf1dbfa8011716667c6cab4918d068eb.png)

There was some confusion about which icon meant targeting and which icon meant being targeted, and our color-blind testers were having trouble seeing the icons. Our next iteration updated the coloring to be more friendly to common forms of color-blindness and used different symbols within each indicator.

Round 2

![](https://i.ormos.uk/f4/af/f4af44d84ee2549bc57c83915c3b94ea60e8d5ddd1aae5017d71e36fa6d99015.png)![](https://i.ormos.uk/3d/18/3d1869b28e8cdaf82551e13e55ff510db968b6a03a8f25e20333e6b05731995f.png)

The new icons helped show what each indictor was trying to relay to the player. The new coloring also was much clearer to our color-blind testers, but the design of the icon still wasn't very grokkable at first take. For the next iteration, we tried a couple of different designs, putting them through some A/B testing.

Round 3

![](https://i.ormos.uk/2d/37/2d371c55740594db125ee6c781ead4bf0077115304f3eb04273c8ace7e0e4ec4.png)![](https://i.ormos.uk/cf/fd/cffd4704aa96d1a1819ca9519eed7602d5a38f33cba96e24622fbe9320d4140d.png)![](https://i.ormos.uk/e0/59/e059866d0dd45b2ec54fad9f579b2ce723e8c11bb66e2f2167bafb905aa19c00.png)![](https://i.ormos.uk/63/e4/63e484a9c1fadb15f1400bbefe35bdaeb5c4b6e90a6f844cc2d443ef93bdfaf9.png)

After testing these new icons, the arrow design ended up being the most successful at clearly indicating the game state to the player. However, some playtesters commented that the icons felt out of place, especially when side by side with the [new counter icons](/en/articles/magiconline/2018/09-05-counter-development). We also heard that the icons were hard to notice. Also, when something was targeting itself, having both the outward targeting icon and the inward targeting icon on the same card took up a lot of space. For our last iteration, we increased the size of the icons significantly and added white and black borders around the icons. Then, to keep the display simpler, we created a special icon to indicate when something is targeting itself instead of showing two separate icons.

Final

![](https://i.ormos.uk/48/7a/487a72dacb4eb569b0bc9ead2e2afcfbffacf1129b05a703dfee04b30d48a6fb.png)![](https://i.ormos.uk/08/7a/087a256565e1fa1dbefd5160b5c701a1c0db47bffc9ed0682666de1d9c9290b8.png)![](https://i.ormos.uk/ea/f7/eaf7a9f16493d4db3f921b4dd4b88a926e594bece50275a5345c8cf2f7b961ba.png)

These are the icons you will see in the next update to *Magic Online.* The sky blue up arrow indicates that this thing is targeting something, and the vermillion down arrow indicates what is being targeted. The merged icon is used to indicate when something is targeting itself.

Here are some examples of what the icons look like in the *Magic Online* client:

![](https://i.ormos.uk/a3/f4/a3f4d475d9ed0e30fa639dcdc2928229e803cf900615cd8cebfc5979aff91c18.jpg)

The next time your only out is that [Aurelia's Fury](https://web.archive.org/web/20180925000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Aurelia%27s+Fury), this is what the interface on *Magic Online* will look like. The vermillion down arrow indicates that the player is being targeted and the damage spinner is no longer being covered up. It will be much easier to let *Magic Online* know that you want to deal that 20 damage to your opponent, instead of the default 1.

Here is what it looks like when you target yourself with your [Ancestral Recall](https://web.archive.org/web/20180925000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ancestral+Recall):

![](https://i.ormos.uk/5e/60/5e607cdc89b0e07430214cb6b4bae4638b890dce9f6d4993f6409f54e0441ce7.jpg)

On the battlefield, the icons will be large on the card and will always point up/down regardless of the tapped state of the card.

![](https://i.ormos.uk/97/d7/97d730e1e8e2e799a95db4276daeaa3c636f7370abf3c9fa61981afd7d7dfded.jpg)

That's all I have for this update. Thanks for reading, and I'm excited for you all to get a chance to use the new targeting system. Feel free to send your feedback to MagicOnlineFeedback@wizards.com, and I look forward to hearing what you all think of these changes. See you next time, and may all of your packs have epic foils!