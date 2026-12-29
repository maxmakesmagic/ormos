---
id: pn6m6010
kind: article
lang: en
path: /en/articles/makingmagic/2014/07-28-story-time
title: Story Time
published: '2014-07-28'
column_slug: makingmagic
column: Making Magic
authors:
- slug: markrosewater
  name: Mark Rosewater
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    lang_detected: en
    capture_id: 947047
    url: https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    captured_at: '2022-01-28 16:41:39+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    lang_detected: en
    capture_id: 947047
    url: https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    captured_at: '2022-01-28 16:41:39+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    lang_detected: en
    capture_id: 947047
    url: https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    captured_at: '2022-01-28 16:41:39+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    lang_detected: en
    capture_id: 947047
    url: https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
    captured_at: '2022-01-28 16:41:39+00'
    rule: drupal.posted_in_link
    registry_match: registry.explicit
sources:
- document_id: pn6m6010
  url: https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
  page_key: magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
  lang: en
  template: drupal
  captured_at: '2022-01-28 16:41:39+00'
  capture_id: 947047
  wayback_url: https://web.archive.org/web/20220128164139id_/https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: pn6m6010
  capture_id: 947047
  url: https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
  wayback_url: https://web.archive.org/web/20220128164139id_/https://magic.wizards.com/en/articles/archive/mm/story-time-2014-07-28
  captured_at: '2022-01-28 16:41:39+00'
  template: drupal
  sha256: 57020da579589c6f8029ed96113b004102b1189a1c0566a2efdbabd01f296478
render_recovery:
- code: unsupported_link
  element: a
  target: mailto:making.magic@hotmail.com
  reason: The archived link opens an email client. The preview kept its text.
  labels:
  - making.magic@hotmail.com
  occurrences: 1
---
A few months ago, I was invited to speak at a company called Walt Disney Imagineering (WDI). These are the people who create the rides and experiences for all the Walt Disney parks and facilities around the world. Their R&D department was hosting a series of talks on game design and I was asked to come down and give a speech. The topic they were interested in hearing me talk about was how we work story into our game design. As this is a topic I've spent a lot of time on, I was very excited to talk about it.

![](https://i.ormos.uk/ed/73/ed737dba0866634434a7b55be5883e8ee3c21d54689bb7aa2d72d03c8ab2c45e.jpg)

[Story Circle](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Story+Circle) | Art by [Aleksi Briclot](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5B%22Aleksi%20Briclot%22%5D)

Once I gave the talk, it dawned on me that it would make a good article. I have previously turned some talks I gave into articles (such as the talk to my daughter's fifth grade class on [basic game design](/en/articles/makingmagic/2011/12-19-ten-things-every-game-needs-part-1-part-2) and [my Career Day speech](/en/articles/makingmagic/2012/06-04-how-to-get-your-dream-job) at the local middle school) and they worked out well, so I thought it was time to do that again. So today, in article form, I am going to go over the speech I gave at WDI. I hope you enjoy it as much as they did.

"Here's a Story..."

When I design a *Magic*set, I have multiple goals in mind. I'm trying to make a fun game experience. I'm trying to push the pendulum in a new direction. I'm trying to explore new design space while re-exploring old design space. I'm trying to find the most direct way to accomplish my goals without adding too much excess complexity. But while I'm trying to do all that, I'm also doing something else important—I'm trying to tell a story.

Let me stress this goal is not a solitary one. There is an entire creative team that works extraordinarily hard to create this story and find all sorts of different means to communicate it. I am directly responsible for only one means of telling the story and that is through gameplay. My article today is talking about what I need to do to try and accomplish this task while recognizing all the other work that is happening around me. The art of creating a *Magic*set is a cooperative one and the act of telling the story is no exception. So, today, I am going to talk about telling the story, but through the lens of game design.

Let's begin by exploring the problems one has to face when trying to tell a story in a *Magic* card set.

Problem #1: The Story Has to Be Told through the Medium Of Trading Cards

See this?

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=373379&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=373379)

This is a *Magic* card. Films have a movie screen. Television has a television screen. The Internet has a computer screen or a tablet screen or a phone screen. Trading cards get a card. That is the canvas on which we have to paint our picture.

While it has areas of strength, the medium of trading card has a lot of limitations. Let's take the art box. By far, this is the most expressive part of the card, and *Magic* art demonstrates the beauty possible. That said, a still, single piece of art has a lot of limitations. For example, it has trouble showing things that involve movement or change because, barring double-faced cards, you only get to show one moment in time. Here's another example.

![](https://i.ormos.uk/83/ec/83ec8ddc81f1d70b27811820946fa8fa7f14b07be96a2b050c3a63d0df0eac99.jpg)

Art by [Jason Chan](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5B%22Jason%20Chan%22%5D)

What is this art about? Click here to see the correct answer.

The card is of this guy, the one riding the dragon.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Kargan%20Dragonlord)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Kargan%20Dragonlord)

This was a level-up creature from *Rise of the Eldrazi* and he starts as a little 2/2. Eventually, he gets a dragon, and by the end he gets to ride a pretty big dragon, but that one piece of art has trouble showing the various levels. We only got one picture so we showed the coolest thing, which was the fully leveled-up creature. While that makes the best-looking card, it doesn't do the best job of conveying what the card is.

Another big limitation is text space.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Spark%20Fiend)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spark%20Fiend)

This card is [Spark Fiend](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Spark+Fiend) from *Unglued*. Basically, the card is making you play the game [craps](http://en.wikipedia.org/wiki/Craps) and the only way to fit it onto the card was to shrink the art box. The only reason we could even do that was it was for a parody set, where we could play around more with how the cards looked. My point is the text box isn't all that big and words are a limited resource.

Now, if we manage to get all the rules text on the card and have a little space left over, then, and only then, do we get flavor text.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=3357&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ray%20of%20Command)

As this version of [Ray of Command](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Ray+of+Command) shows, it often isn't that much. And lots of cards don't even have room for flavor text.

Problem #2: The Story Has to Be Told through the Medium Of a Game

First and foremost, *Magic:The Gathering* is a game. What that means is that, whenever there is a conflict between flavor and gameplay, gameplay tends to win. This is because, in order to keep telling our story, we first have to make a product people will purchase and, if it isn't a good game, they won't. Now, this doesn't mean that gameplay always trumps story but it wins the vast majority of the fights. The reason this is a problem is that the needs of the game are different from the needs of the story.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Yet%20Another%20%C3%86ther%20Vortex)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yet%20Another%20%C3%86ther%20Vortex)

Here's the best example. In a game of *Magic*, here is a rough breakdown of the cards:

**Creatures—50%**

![](https://i.ormos.uk/e5/13/e513b177dd8cc5f0359944df56d9f9f0432057a181e1266405c0b81bc8b65c30.jpg)

**Land—5%**

![](https://i.ormos.uk/47/61/476131297435258e2e389a6fc6f9095d9e69bcc717e3ac77c94203fd907991b6.jpg)

**Spells—25%**

![](https://i.ormos.uk/04/ec/04ec674ec85fd5f72657dafeae3b3a59dd2168ed2e6428c734c005a78c4857db.jpg)

**Miscellaneous—20%**

![](https://i.ormos.uk/02/89/0289dd8fdba96463b63016789682bef285da6459938941b131f70564317cde28.jpg)

Half the cards are creatures. Only a tiny portion are lands and only a quarter are spells. Things like artifacts, enchantments, and Planeswalkers take up the rest of the space. Stories like action, yet the cards that have the art to show action, the instants and sorceries, don't make up a lot of the set. Meanwhile, creatures, which have the largest portion, are something stories usually want less of. As I explained during my talk, if Disney tried telling stories with the same constraints as *Magic* sets, we'd get a story like this.

![](https://i.ormos.uk/42/d6/42d686ac1d0c34d01ae28e9da7b9fdd24694d4c6833628c7b0d3be9805ab25fb.jpg)

*Snow White and the Ninety-Four Dwarves*

Problem #3: *Magic* Sets Are Non-Linear

Film and television and books all have one thing in common: They have the ability to control the order by which you are exposed to the story. For simplicity sake, let's divide up a story into 26 parts, from A to Z. In most mediums, A will always happen before B, which will always happen before C, and so on. Trading card games don't have that luxury.

The first piece of the story you pull out of a booster pack might be N or V or F. The second piece could be before it or after it, and you don't even know which direction it goes in. Telling stories without the aid of a linear guide is very hard. Of all the problems I am going to explain today, I'm pretty sure this is the most difficult.

Problem #4: We Constantly Change Our Worlds

To demonstrate this problem, I am going to look through our last six years.

![](https://i.ormos.uk/d1/00/d1000e13b0bd0e9cc1b7dc385b00e2f1c84dfa2ba2a767408902f51a9ab56fc9.jpg)

In 2008, we visited the shards of Alara, a plane that broke apart into five distinctive worlds, each defined by the lack of two colors of magic.

![](https://i.ormos.uk/cb/c1/cbc13d27918b2a0c7afaf7aef81a7d065e3c45f728b2a546d2dbc7de48bc55ce.jpg)

In 2009, we visited Zendikar, a wild adventure world where the land itself was deadly at every turn and deep inside the earth were ancient beings held prisoner.

![](https://i.ormos.uk/3f/9a/3f9a8e642cef6599c1f73e8325e95c51d5e4492e9b084b68d003cef372b4a9a6.jpg)

In 2010, we visited the metal world of Mirrodin and watched as the Phyrexian invaders slowly transformed it into New Phyrexia.

![](https://i.ormos.uk/21/f1/21f1f26d65d584b15a5bd26da2afe8f9c34edb88c3c9cfe405b261a66a711b82.jpg)

In 2011, we visited Innistrad, a dark Gothic-horror world filled with monsters.

![](https://i.ormos.uk/b4/e6/b4e685f123199d77d974ced2a077f011884d5c7ef59a2c9936ab84f62bd2bf25.jpg)

In 2012, we visited the city-world of Ravnica, with its ten two-color guilds.

![](https://i.ormos.uk/09/2f/092f19bb4504b3a3d249f233b2f92883a8cec75f97598082f4890e921ae05676.jpg)

In 2013, we visited Theros, a pastoral world inspired by Greek mythology.

Six years, six radically different worlds. Telling a story is difficult. Telling a story where the backdrop is constantly changing is exceedingly difficult, especially because it forces us, as the storytellers, to keep having to reintroduce the environment.

So we have to tell our story through trading cards through a game in random order while the setting constantly changes. That's definitely a challenge. Luckily, though, we've found a few tools to help us.

Solution #1: Use All Parts Of the Trading Card

If trading card games are our medium, we have to be good at maximizing how we use it.

![](https://i.ormos.uk/2f/03/2f038a825f8b66d8abadbe15c14713b202cc7236a5c05f5a8f73720d91ea3652.jpg)

There are seven components capable of expressing story elements.

**Name**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Deicide)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deicide)

The name might only get to be a few words but, if used correctly, can be quite potent. My example here is the card [Deicide](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deicide) from *Journey into Nyx*. [Deicide](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Deicide) literally means "the murder of a god." That one word carries a lot of story within it.

**Mana Cost**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Emrakul,%20the%20%C3%86ons%20Torn)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Emrakul,%20the%20%C3%86ons%20Torn)

Next, we have the mana cost. My example for this is [Emrakul, the Æons Torn](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Emrakul%2C+the+%C3%86ons+Torn) from *Rise of the Eldrazi*. Emrakul is the largest of the Eldrazi titans. What is one way to loudly communicate this? The mana cost. Most creatures cost between one and six mana, so when one costs fifteen, it says pretty loudly that this is a giant and important creature.

**Art**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Chandra,%20the%20Firebrand)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Chandra,%20the%20Firebrand)

It would take a lot of words to convey what this single picture says about Chandra. Up above, I talked about some of the weaknesses of the art, but now it's time to talk about its strengths. I believe strongly that without the art boxes filled with the wonderful fantasy art that*Magic* never would have become the success it has. Pictures have great power and can do a lot to tell story.

**Creature Type**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Silent-Blade%20Oni)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Silent-Blade%20Oni)

If I was doing stand-up, I would just get up and say "Demon Ninja" and drop the mike. Those two words pack a lot of storytelling punch and show how the creature type line has potential to turn heads and make people want to know more.

**Rules Text**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=46724&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=46724)

You want to know what this object does in the story? Read the rules text. It explains it as concisely as six words can.

**Flavor Text**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=2576&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=2576)

I remember the first time I saw this card and read the flavor text. I wasn't even quite sure what the card did in the game but I knew one thing—if I ever saw a [Lhurgoyf](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Lhurgoyf), I was supposed to run in the other direction.

**Power/Toughness**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=9780&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=9844)

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=9844&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=9844)

The rules text spends a lot of words explaining how big the B.F.M. is, but the power and toughness do just as good a job with only two numbers.

The point to this section is that, yes, trading cards are somewhat of a limited medium, but there is much to work with on a *Magic* card, so we have to make sure to make use every part.

Solution #2: Resonance

I wrote [a whole article about resonance](/en/articles/makingmagic/2009/06-29-resonate-days-a-week) when *Magic* 2010 was released, but as this is a very important part of today's topic, I'm going to go over it again. The basic key to resonance is this: People respond more freely to things they already understand.

If something is strange or foreign, you have to spend time trying to figure it out and are more skeptical when it comes to accepting it. If something is familiar, you are able to comprehend it much quicker and thus are more willing to accept it.

When trying to tell a story, you can use resonance to help you. Here's how. The average person has had a lot of interaction with many stories over his or her life. Certain components have become familiar. If you use some of those components in your story, even if you make changes to them, you make your story much more approachable.

I'm going to use Innistrad as my example for this point. When we chose to do a Gothic horror world, we knew we were tapping into something much larger than our game. The horror genre is something most people are familiar with, so when Innistrad came along with its vampires and werewolves and zombies, many in the audience was quick to accept it because they already felt comfortable with the genre.

Yes, we did *Magic*'s version of Vampires and Werewolves and Zombies, but we made sure each of them acted like how the audience would expect. When I chose what mechanics to put on them, I and my team did so trying to capture what we expected the audience would think they would act like. For instance, we knew zombies travel in number and are slow to overwhelm their victims. Any one zombie wasn't a threat, but the endless swarm of zombies was. This meant that our Zombies didn't want to be particularly strong, individually, but wanted to create a style of play that would slowly overwhelm the opponent.

![](https://i.ormos.uk/7d/a0/7da08358b1980e46c2e606add394fa53ec0cd208cce75241fc9209d172e204e7.jpg)

[Endless Ranks of the Dead](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Endless+Ranks+of+the+Dead) | Art by [Ryan Yee](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5B%22Ryan%20Yee%22%5D)

We worked hard to find a way to have the Zombies grow slowly and build their forces over time. The end result was that we made a creature type that acted the way the audience expected it to act and thus allowed the audience to willingly embrace the Zombies. The Zombies acted like zombies from all of the different horror sources the audience had experienced.

Resonance is so important because one of the biggest ways to overcome some of the inherent confusion of a trading card game is to make use of the players' own knowledge to help fill in the gaps of the story.

Solution #3: Archetypes

In many ways, this solution is just an extension of the last one. In order to make stories easier for the audience to understand, authors make use of something known as an archetype. An archetype is a pre-structured narrative the audience is already familiar with. Whenever I talk about archetypes, my favorite go-to example is the romantic comedy:

Two people start not together (often hating each other at the beginning) and by the end of the story they're together. The interesting part isn't whether or not they get together—because that part is mostly established—but rather how it happens. There have been many romantic comedies made over the years. Shouldn't people grow tired of them? No, because they represent a key part of the human experience and it's the kind of story people want to see.

I bring up archetypes because they help solve one of the biggest problems with telling a story through trading cards—the non-linearity. How can you help people piece together a story when it's not in order? By telling them a story where they already known the basic outline. Instead of making them put together a jigsaw puzzle without a picture, instead give them a picture they already know well.

![](https://i.ormos.uk/af/25/af2589ade2ba1d5d3adb615513dcacacbf99b1113296586db1d60cd5b049afcf.jpg)

My example here is the *Theros* block. We needed to tell a story. We were in a Greek mythology–inspired world. The easiest way to help the audience along was to choose the correct archetype that matched the world, in this case a mythological journey—what Joseph Campbell (a man who spent his life mapping out story archetypes) would call "The Hero's Journey."

Elspeth came to *Theros* intent on getting away from her troubles, but her own sense of honor made her have to slay a hydra to prevent the death of innocent people. That brought her to the attention of one of the gods, who then sent her on a journey. Each note in the story was designed to reinforce the type of story we were telling so the players had a much easier time following along.

Solution #4: Tell Environmental Stories

When I was in school, I took a lot of writing courses: writing for the page, writing for the big screen, writing for the small screen. The lesson I learned in each class was this—play to your medium. Movies, for example, are all about imagery. The best movies are ones where you get to tell your story in giant pictures. Television, on the other hand, is more an audial medium, meaning it is more about dialogue and sound. The kind of stories that make good movies are different from the kinds of stories that make good television shows.

So what is the strength of the trading card medium? Environment. Trading cards do a wonderful job of showing you all the different aspects of a world: the people, the creatures, the objects, the places. When trying to tell a story in a trading card, you have to lean on stories where the environment places a role in the story.

My example here is *Scars of Mirrodin* block. The story was about an invasion leading to a war. This story, though, is not just told through one individual but through the world itself. As the places and creatures of the world get transformed, we get to watch. The change from *Scars of Mirrodin* to *Mirrodin Besieged* to *New Phyrexia* allowed us a chance to see the story progress and watch as the Phyrexians slowly defeated the Mirrans. This wasn't shown on a handful of cards but rather most of the cards in the block.

The lesson here is making sure that our stories always have an environmental component, because that is the place where we have the greatest ability to reflect the story.

Solution #5: Planeswalkers

How do you tell an ongoing story that keeps changing settings? By keeping a different element consistent—the main characters. I believe the Planeswalkers do a lot of good for the story, but one of their most important traits is consistency of presence. By being the people able to travel between worlds, they become the thing the audience can hook onto. Yes, *Theros* is a completely new world, but Elspeth is someone we know. Tarkir will be something you've never seen before, but Sarkhan is a known commodity.

Planeswalkers have one other big thing going for them. They are the representation of what we, the players, are when we play the game. I've talked a bit about how I want to make sure the gameplay conveys the story, but it's also important that the overall concept of the game also feels connected.

Solution #6: The Color Pie

If you aren't aware that I believe the most important part of the game is the color pie, welcome to Making Magic. ([You can read me go on about it for a whole article here.](/en/articles/makingmagic/2003/08-18-the-value-of-pie)) Here's yet another reason why it's so awesome. The reason that resonance and archetypes are so important is because they frontload a lot of information. We help people understand our story because we make sure they already know pieces of it before they begin. The color wheel serves a similar function.

[![](http://gatherer.wizards.com/Handlers/Image.ashx?multiverseid=290538&type=card)](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?multiverseid=290538)

The very first time you see Vraska, you look at her mana cost and see that she's black and green. That tells you a lot. If she had been red-green or green-blue, that would have meant very different things about who she is. That's one of the potent things about having a series of philosophies all carefully spelled out. It allows us to teach you things about our characters and worlds quickly.

Remember that the color pie itself is built on a lot of resonance. Richard didn't invent any of the philosophies but he found a neat way to interconnect them. Having the underpinning of the game be philosophical in nature is a wonderful story-teaching aid.

Solution #7: Tell Story through Gameplay

This final solution is something that took me years to wrap my brain around. Obviously, the name and the art and the creature type and the flavor text and the power/toughness all convey elements of story. I even understood that the rules text also helps flesh out the flavor of the cards. What it took me a while to realize is that one of our greatest storytelling tools wasn't on the cards, but rather in the game.

I talk a lot about how it's important to me when I set the vision for a design that I define how I want the audience to feel. What should the act of playing the game evoke? It took me a while to realize that I treated my game designs much like I treated my stories back in my screenwriting days. When I told a story, I was always aware of what emotions I was trying to evoke.

And what is a story if not a means to evoke an emotional response out of the audience? During my resonance article, I talked about how I had a writing teacher who taught us that the way to connect to your audience was to make it relate to the problems of the character. The reason you get emotional at a movie is because the movie is able to get you to connect with what is happening in the movie. You cry because that tragedy that happens to the character could happen to you and you feel for the character what you would feel for yourself.

Getting the gameplay to evoke emotion is doing the same thing. Making you scared in *Innistrad* or triumphant in *Theros* is getting you to bring emotion to the story because we are bringing the same emotion to you through the gameplay. If we want you to feel something in the story or through the environment, we have the ability to do so through your action within the game itself.

![](https://i.ormos.uk/e2/a0/e2a0f1c364cc0c5c56aa179dd20bee9b4bf19b5b3b6b3a09409fc372063b031c.jpg)

[Boundless Realms](https://web.archive.org/web/20140728000000/https://gatherer.wizards.com/Pages/Card/Details.aspx?name=Boundless+Realms) | Art by [Cliff Childs](https://web.archive.org/web/20140728000000/http://gatherer.wizards.com/Pages/Search/Default.aspx?output=spoiler&method=visual&action=advanced&artist=%5B%22Cliff%20Childs%22%5D)

This realization is what led us to the [Fifth Stage of Design](/en/articles/makingmagic/2011/08-22-state-of-design-2011) and has radically changed how I think about and execute *Magic* design.

Happily Ever After

My goal at my talk at WDI was the same as this article. I wanted to make the listener/reader think. I've thrown a lot of information at you and I'm hoping you will process it in your own time. I think you will see that, as you absorb it all, the art of storytelling in *Magic* is a complex one, but an exciting challenge that I'm eager to keep working on.

As always, I'm very interested to hear your opinion on what I've talked about today. You can email me making.magic@hotmail.com or respond through any of my social media ([Twitter](https://twitter.com/maro254), [Tumblr](http://markrosewater.tumblr.com/), [Google+](https://plus.google.com/107824009487778543249/posts), and [Instagram](http://instagram.com/mtgmaro#)). This was an extra-meaty article so I'm even more eager to hear your feedback.

Join me next week when the hunt is on.

Until then, may there be many stories in your future.

* * *

"Drive to Work #142—Inspiration"

This week's podcast answers one of the most common questions I get: Where do you get your inspiration?

"Drive to Work #143—Invitational, Part 5"

This is the fifth and final podcast on my series about the *Magic*/*Duelist* Invitational.

*   [**Episode 143**](https://media.ormos.uk/df/4b/df4ba659cfb515a6cb049f51825400f6f87d6103236359456002e7b13672cb4f.mp3) : *Invitational, Part 5* (16.9 MB)
*   [**Episode 142**](https://media.ormos.uk/07/cf/07cf54bc62b05b2d44c743bf3a3f7695342d32567355c77b2f95cb884a26ff40.mp3) : *Inspiraction* (12.3 MB)
*   [**Episode 141**](https://media.ormos.uk/9f/2b/9f2bcf8ae5781a8631180fdbf0287b03ec4440657c4bdd6d7df49231541b1607.mp3) : *2001* (14.5 MB)
*   [**Episode 140**](https://media.ormos.uk/b1/c5/b1c58daf8566a9973adb544b5d8f12ef12894f11e2d99b3ecb026e8c543bec0d.mp3) : *Rise of the Eldrazi, Part 5* (15.1 MB)
*   [**Episode 139**](https://media.ormos.uk/e2/aa/e2aa40b10516407f16f6c55b7abca7e78889906d6357b22879c98760ee5a03eb.mp3) : *Rise of the Eldrazi, Part 4* (14.1 MB)  

*   [**Complete Drive To Work Podcast Archive**](/en/articles/media/undated/podcasts-media-articles)