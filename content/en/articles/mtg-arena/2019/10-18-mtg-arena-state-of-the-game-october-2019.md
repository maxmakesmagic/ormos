---
id: 3wgt4pv9
kind: article
lang: en
path: /en/articles/mtg-arena/2019/10-18-mtg-arena-state-of-the-game-october-2019
title: 'MTG Arena: State of the Game – October 2019'
published: '2019-10-18'
column_slug: mtg-arena
column: MTG Arena
authors:
- slug: wizardsofthecoast
  name: Wizards of the Coast
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    lang_detected: en
    capture_id: 770963
    url: https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    captured_at: '2022-08-19 13:52:59+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    lang_detected: en
    capture_id: 770963
    url: https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    captured_at: '2022-08-19 13:52:59+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    lang_detected: en
    capture_id: 770963
    url: https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    captured_at: '2022-08-19 13:52:59+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    lang_detected: en
    capture_id: 770963
    url: https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
    captured_at: '2022-08-19 13:52:59+00'
    rule: url.article_section
sources:
- document_id: 3wgt4pv9
  url: https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
  page_key: magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
  lang: en
  template: drupal
  captured_at: '2022-08-19 13:52:59+00'
  capture_id: 770963
  wayback_url: https://web.archive.org/web/20220819135259id_/https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: 3wgt4pv9
  capture_id: 770963
  url: https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
  wayback_url: https://web.archive.org/web/20220819135259id_/https://magic.wizards.com/en/articles/archive/magic-digital/mtg-arena-state-game-october-18-2019
  captured_at: '2022-08-19 13:52:59+00'
  template: drupal
  sha256: fe4fc3ded413356ba38f5bca1de227eea1f696d19cc4bb57ff409b71a6aa6087
render_recovery: []
---
Normally, this is the time and place we talk about all the fun and exciting things coming soon to *Magic: The Gathering Arena* (which we'll get to), but we wanted to start today's developer update by addressing some of the concerns currently impacting the state of the game before we talk about what's coming on October 24, 2019.

# Performance Check-In

Performance improvements and overall client health is our highest priority for the game right now and will be our primary focus for the next few months. This is something that's been on our radar since the release of *Core Set 2020* back in July, however, the improvements and changes we've made have not been enough for many of our players.

We need to do more. So, we're going to do more. And we're going to keep at it until we can provide the experience players expect and deserve.

Since the release of *Throne of Eldraine*, we've increased the number of developer resources dedicated to finding and fixing the underlying problems. Today, we want to give you more insight into what we've discovered so far and what we're doing to solve it.

**Gameplay Crashes** 

Last week, we released a patch to address crashes that players may have experienced when playing on a device with an integrated GPU. We're continuing to keep an eye out for any additional reports.

**Reconnection Issues** 

Since the September game update, we've seen increasing reports of players experiencing a "black screen" when attempting to reconnect to a match (players can hear gameplay sounds, but only see a black screen until their timers run out or they fully restart their client).

A fix for this issue is currently being tested, and we hope to have it resolved with the October game update.

**Gameplay Hitches, FPS Drops, Unresponsiveness** 

Based on player logs and internal reports, this appears to be related to how our asset database handles finding all the things necessary to display a card in *Magic: The Gathering Arena*. This goes beyond card animations or particle effects: textures, shaders, rule hangers, artwork, even the size and shape of cards when they're in your hand, on the stack, on the battlefield, in your graveyard, etc. This is why players may experience these issues outside of matches, such as during sideboarding, drafting, deck building, or opening boosters.

*Magic* is the most content-intensive CCG in existence, and as we grow *MTG Arena*, we need to scale the capacity of our asset system to accommodate this. We've identified the necessary improvements we need to make to our asset system, however, resolving this is going to take some extensive code refactoring and time.

**Memory Allocation and Management** 

Colloquially known as a "memory leak." We have identified certain assets which are not being correctly cleaned up between games, which increasingly bogs down performance the longer you play. This is currently our primary lead, and we are working toward a solution but will continue to investigate as there may be other causes.

**Your Reports Help** 

There are hundreds of factors that can lead to performance issues, further complicated by variations in computer configurations and hardware. This is why player reports are so important. Please continue to submit support tickets with the following information whenever you experience performance issues:

*   Gameplay logs,
*   DxDiag analysis, and
*   Additional details—what were you doing (building a deck, playing a match, sideboarding, etc.), how frequently do you experience issues (first time, after a few games, every time you play, etc.). The more you can provide, the better!

These reports fill in the gaps that sometimes we can't see, and they are vital to this process. Without your help, we would still be trying to find a viable solution to those gameplay crashes that are now fixed.

**In Summary**

*   **Game Crashes – Monitoring**: We believe the changes we made on October 10 have solved this for players with integrated GPUs, but we're keeping an eye out for additional reports.
*   **Reconnection Issues –** **In Test**: We are currently testing a fix that will prevent "black screens" after a disconnect, and we hope to have this for the October 24 game update.
*   **FPS Drops/Gameplay "Hitches" – Identified**: We have a found a few major culprits behind the FPS drops, and our engineers are currently working on a fix.
*   **Memory Allocation – Identified**: We also have a few leads on what's causing extensive memory usage during longer gameplay sessions and are working toward a fix. We're continuing to investigate, as there may be additional steps we need to take.

Again, we want to stress that improving our game's performance and overall stability is our highest priority right now and will continue to be our highest priority until we get the needed results. This is on us to solve, and we'll do whatever is necessary to ensure a better experience for our players.

Beyond what we've outlined above, we're also exploring other options (such as IL2CPP) for additional performance improvements. All of this is going to be a lot of work—which is why we're on [the lookout for an additional six software developers](https://web.archive.org/web/20191018000000/https://company.wizards.com/content/jobs), with more openings coming soon. Think you can help? Apply!

# Friends List Update

Though we had previously announced that this feature would be coming with the October game update, we have decided to delay this feature for the time being. As noted above, our priority right now is focusing on performance improvements and client health, and we didn't want to risk adding a new feature until we've made more progress in that area.

We also know that this is one of our most highly anticipated features, and we want to make sure we do it right.

For those of you looking forward to this, we apologize for the delay. Everything we had previously announced for our social features remains on the roadmap (friends messaging, friend deck sharing), with the goal to expand these features beyond that (eight-person drafts, spectating, four-player formats, etc.) when the time comes.

# Brawl Launch Event

Okay, so now for the exciting things.

![](https://i.ormos.uk/94/41/944153c748c9b64dc6f6da7bc6bee01076fbecec5a5f47cfcc70d8c0fec1d2df.jpg)

With the October 24 game update, we're officially adding Constructed Brawl to *MTG Arena*. We will be celebrating with a special week-long Brawl event, where you can win a copy of five rare cards and their respective card styles. These cards were previously only available in *MTG Arena* through Wildcard redemption, as these cards were built for brawling and are not found in booster or Limited packs.

These rewards can only be earned once, but don't worry—you can continue playing in the event beyond five wins.

# Brew. Build. Brawl.

For those of you who enjoyed our Courtside Brawl event back in September, it's the same format (play a deck built around a specific legendary creature or planeswalker from the Standard card pool), but now *you* get to choose the legendary creature or planeswalker to build your deck around!

![](https://i.ormos.uk/f9/86/f986cf8bf69fb500014933d821428090e6649eaf8b542fdcf86fbcdb525829c7.png)

When building a Brawl deck, the first thing you should do is decide which card shall be your commander, as their color identity will determine the color identity of the 59 *other* cards in your deck. Once you've chosen your commander, the deck builder will automatically filter based on their color identity—no need to add any additional filters—and enforce the singleton (one copy of any card) deck-building requirement (except basic lands, of course):

![](https://i.ormos.uk/6b/e6/6be64a5986bafdc71a1f7dbf18f8efc3094aa15e19d104b4aca2aae353da4b9c.png)

And for those of you interested in sharing your deck ideas, [here](https://media.ormos.uk/9f/a3/9fa3ac65bdb87a4ec0666c5cdd16ffcac5057105ffcab9dff8b04f9bb0403820.txt) is an example output of the what a Brawl deck exported from *MTG Arena* will look like.

# Wednesday Brawl

Beyond our Brawl launch event, there will be a Brawl play queue every Wednesday, starting on November 6 at 8 a.m. PT (16:00 UTC) and available for 24 hours. Like our other Standard play queues, there will be no entry fee and no additional rewards, but games will grant quest progress and contribute toward any daily or weekly win counts.

If you need more Brawl in your life, it will also be available all the time through direct challenge, and be sure to check out [your participating local game store](https://web.archive.org/web/20191018000000/https://locator.wizards.com/event-reservations-web/?searchType=magic-events&query=Los%20Angeles,%20CA,%20USA&distance=25&page=1&sort=date&sortDirection=asc) for *Magic* Weekend: Brawl (Psst! Don't forget that if you participate, you'll be sent a code via email with more *MTG Arena* rewards!)

# Showing Off

And for those of you who have been wondering when the *Throne of Eldraine* showcase cards will be in *Magic: The Gathering Arena*, the answer is\[nbsp\] . . .\[/nbsp\] soon! Starting in November, we'll be hosting the Festival of the Fae event series, where you can earn some of those whimsical card styles for your collection.

![](https://i.ormos.uk/ca/c9/cac9fec9f3c5dc96689745d3b7a6f8e0f77c7fd4a3191be127dc74e985b9adbc.png)

Each event will have a 2,500 gold or 500 gem entry fee and will feature the following formats:

*   Artisan: Build a Standard deck using commons and uncommons only.

*   Oko's Madness: It's like Momir's Madness, but your creatures are also 3/3 Elk.
*   Cascade: When you cast your first spell each turn, exile cards from the top of your library until you exile a nonland card that costs less. You may cast it without paying its mana cost.

To learn more about these formats, you can check out our [event details page](/en/articles/mtg-arena/2019/10-18-mtg-arena-formats). Mark your calendars, because the festivities begin on November 3 with Artisan! For those who've done the math, three events with five card styles leaves more room for Adventures, and you'll find the remaining showcase cards available for purchase through the in-game store.

![](https://i.ormos.uk/6c/ab/6cab592161a8cfd25b4ee32863d9b7e13ffbe0c3f23e391f3e6c125967d137a8.png)

These Adventure bundles will only be available until our November game update, though, you will be able to buy each showcase card style separately at a later date.

# Daily Wins – Now with XP!

And no, this doesn't involve us removing it from weekly win rewards either. We're adding 25 XP to daily win rewards for the first ten wins of each day as another way to help players catch up with their leveling if they missed out on a few quests or didn't always finish their weekly wins throughout the first month of the *Eldraine* Mastery Pass.

# Clean-Up Phase

Brawl, *Throne of Eldraine* showcase cards, and new events will be arriving on October 24, alongside some quality-of-life changes, bug fixes, and continued work on performance improvements. Keep an eye on our [status page](https://magicthegatheringarena.statuspage.io/) for the full maintenance schedule and follow us [@MTG\_Arena](http://www.twitter.com/MTG_Arena) for the latest information.

Last, but not least, be sure to tune into [twitch.tv/magic](https://www.twitch.tv/magic) all weekend long for Mythic Championship V, where our *Magic* Pro League faces off against some of the top *MTG Arena* players for the $750,000 prize pool!