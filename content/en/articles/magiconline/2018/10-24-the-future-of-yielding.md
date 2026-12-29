---
id: gb5y297g
kind: article
lang: en
path: /en/articles/magiconline/2018/10-24-the-future-of-yielding
title: The Future of Yielding
published: '2018-10-24'
column_slug: magiconline
column: Magic Online
authors:
- slug: madison-mosley-67822a85
  name: Madison Mosley
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    lang_detected: en
    capture_id: 783526
    url: https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    captured_at: '2019-04-11 19:07:18+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    lang_detected: en
    capture_id: 783526
    url: https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    captured_at: '2019-04-11 19:07:18+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    lang_detected: en
    capture_id: 783526
    url: https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    captured_at: '2019-04-11 19:07:18+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    lang_detected: en
    capture_id: 783526
    url: https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
    captured_at: '2019-04-11 19:07:18+00'
    rule: url.article_section
    registry_match: registry.separator_and_case
sources:
- document_id: gb5y297g
  url: https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
  page_key: magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
  lang: en
  template: drupal
  captured_at: '2019-04-11 19:07:18+00'
  capture_id: 783526
  wayback_url: https://web.archive.org/web/20190411190718id_/https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: gb5y297g
  capture_id: 783526
  url: https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
  wayback_url: https://web.archive.org/web/20190411190718id_/https://magic.wizards.com/en/articles/archive/magic-online/future-yielding-2018-10-24
  captured_at: '2019-04-11 19:07:18+00'
  template: drupal
  sha256: d0da83d2bf704496cd1dde0a500b1d2d6bf6753a811990f214be97ebba8fc668
render_recovery: []
---
Hi, I'm Madison! I'm one of the developers for *Magic: The Gathering Online*. Most of my work is in updating and maintaining the MTGO client. This includes adding new visual treatment for existing features, improving performance, and implementing client-side support for new game mechanics. When one spends enough time in these areas, they find themselves at the smart end of a deluge of ideas that usually results in a series of saved code changes numbered and titled "Features I Wish Existed." Often, these ideas can have some lofty overhead, and not all these ideas for features persist through the scrutiny necessary to warrant implementation. Sometimes, however, the proposal of a feature demonstrates enough utility that it makes its way through the process. This, dear reader, is the harrowing account of one such feature that has ascended from its abstract form and manifested into reality!

The tale begins not long ago. I was tasked with updating the visual treatment for yielding to triggered abilities, yielding until end of turn, and yielding until a specific point on the phase ladder. While testing my updates, I couldn't shake the feeling that there was something unseen calling out to me, like an ancestral spirit whispering in my ear. "No, you must remove *all* of the yields and start over again. Every time." I turned around slowly to find that this voice belonged to my teammate Shaun, and that the immediate area was still, to my knowledge, not actually haunted. Now that the first mystery was solved, Shaun and I decided it was heart-of-the-matter time.

Yields, we agreed, are underrated. They filter out noisy trigger pop-ups while simultaneously increasing the visibility of the abilities to which you *do* want to respond. They let players skip multiple response prompts at a time, effectively removing would-be obstacles to a more streamlined and custom gameplay flow. The only shortfall is that players can't remove them individually, which becomes a headache if one of those fourteen abilities that cascade into 40 triggers on the stack threatens to steamroll high-impact cards into exile if allowed to resolve. Shaun made some offhand comment about UI for removing yields individually or something when I was struck suddenly with divine inspiration. "I have the solution! UI that lets players see and remove individual auto-yields they have set!" I said, and set out cackling upon my merry path.

Since I had just spent a bunch of time figuring out the auto-yield system, I figured this would be a good focus for the several days of free development time the MTGO team had scheduled. I threw together a prototype of the UI: a context menu that displays all auto-yields the player currently has set, which card the ability belongs to, and the card's owner. Admittedly, this was as far as I expected the project to go. That is, until I showed the prototype to my other teammates. "This actually would be nice to have," they said. "*Actually* . . ." I replied, quickly recalculating my angle of approach, "I'm taking it to the shot-callers right now!" So, taking my *totally* original idea to Design, I was given the greenlight to implement the whole thing as a full feature with the stipulation that I not actually name it "The Madison Menu."

Though my ego had taken an *L*, the initiative for a better tomorrow (with respect to auto-yields in *Magic Online*) was underway. For the yield menu to be fully implemented, we needed a way for the server to remove yields individually instead of all at once. I asked some of my teammates if they could modify the game server to support this. They swiftly obliged with a state message sent from the server to the client at relevant intervals that contained current auto-yield info. I added handling for this type of message and a data class that would hold the information extracted from the message for the lifespan of the game. Next, I wired up the model, a list of data class objects to be referenced for display in a context menu, displaying which auto yields are currently active on the server side, with the added functionality of being marked as "pending removal." From there, I needed only to write a new type of message to the game server that would inform it which auto-yields the client would like to remove. After some visual indicator placement revisions, style template iterations to ensure client appearance uniformity, and an "on mouseover" highlight that adds a more tactile feel (a design tenet I will almost certainly harp on ad nauseum in future dev blogs), it was showtime.

Enter the yield menu! Haven't noticed it yet? Well, everyone get in the lotus pose and follow me in some guided meditation.

![](https://i.ormos.uk/22/f8/22f8ef8a3881e5c13e0271dcb94ce3f37d4093a554744d4dde6d9fb2dbed890b.jpg)

Let's say you're building up a board state that has a bunch of upkeep triggers to retain sanity . . .

![](https://i.ormos.uk/d0/54/d0548d6da8484e73d3679fe4639c038e0afe9d24dc7a3255f6263178b92153e6.jpg)

You probably want to add all of these to the auto yield list. Before, if you had anything on the nominal auto-yield list you had to dump the whole thing and add back the triggers you still want to ignore.

![](https://i.ormos.uk/5f/a0/5fa0700cff9ce6d743590fb37b0116136c53be41f7fe40bf50d28a2c2bc86b1a.jpg)

However you look at it, it disrupts the flow of gameplay and requires extra effort. But no more!

![](https://i.ormos.uk/8c/ac/8caca6a2a388208d8add5d6d03089f40a9f8f57fe3489e8f3263a7b8e4309690.jpg)

Now you can bring up the visual list of all active auto-yields with a single mouse click! Mark only the ones you want to get rid of for removal, leaving the things you still want to ignore in place. If you miss that old-school style of dumping the whole list, there is still a "select all" option for removing! The yield menu is fun for the whole family, making MTGO a little slicker, one yield at a time.