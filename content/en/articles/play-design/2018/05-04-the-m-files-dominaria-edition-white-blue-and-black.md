---
id: k0zakng9
kind: article
lang: en
path: /en/articles/play-design/2018/05-04-the-m-files-dominaria-edition-white-blue-and-black
title: 'The M-Files: Dominaria Edition – White, Blue, and Black'
published: '2018-05-04'
column_slug: play-design
column: Play Design
authors:
- slug: dan-musser-bfe6f90f
  name: Dan Musser
detected_lang: en
metadata_evidence:
  title:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    lang_detected: en
    capture_id: 1134005
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    captured_at: '2019-06-10 19:44:30+00'
    rule: meta.og_title
  published:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    lang_detected: en
    capture_id: 1134005
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    captured_at: '2019-06-10 19:44:30+00'
    rule: drupal.posted_in_date
  authors:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    lang_detected: en
    capture_id: 1134005
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    captured_at: '2019-06-10 19:44:30+00'
    rule: drupal.div_author
  column:
    page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    lang_detected: en
    capture_id: 1134005
    url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
    captured_at: '2019-06-10 19:44:30+00'
    rule: url.article_section
sources:
- document_id: k0zakng9
  url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
  page_key: magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
  lang: en
  template: drupal
  captured_at: '2019-06-10 19:44:30+00'
  capture_id: 1134005
  wayback_url: https://web.archive.org/web/20190610194430id_/https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
source_selection: The catalog's primary source rendered.
archive_source:
  document_id: k0zakng9
  capture_id: 1134005
  url: https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
  wayback_url: https://web.archive.org/web/20190610194430id_/https://magic.wizards.com/en/articles/archive/play-design/m-files-dominaria-edition-%E2%80%93-white-blue-and-black-2018-05-04
  captured_at: '2019-06-10 19:44:30+00'
  template: drupal
  sha256: 51d6699a9af4d91ce9178bb165f211ace253e0b3aa969c3d8e7b183fc5561862
render_recovery: []
---
![](https://i.ormos.uk/f3/01/f3018baa62f83fc23b4e59a6effc51f0b187d6cbb4a479da437621d08afa8e79.jpg)

Welcome to the M-Files, *Dominaria* edition! Now, you might be asking yourself, "What on earth is an M-File?" Honestly, when I first read this article series penned by Melissa DeTora, I just assumed that the M was her first initial. I didn't really assume she was just naming an article series after herself, but it wasn't obvious where the name came from. It turns out, the program we used to use to store all of the mystical data about current, future, and past *Magic: The Gathering* cards was dubbed the Multiverse. Since the beginning of the series, we've switched to a different program called Drake. I wonder if that means the name of this series should also be changed? The D-Files. Hmm, D and M are both my initials. We'll see . . .

Oh, right, I am quite new here and might need a small introduction. My name is Dan Musser, and I joined the Play Design team in 2017 after traveling the world playing this beautiful game for years. I hail from Ohio, where I started playing *Magic* during *Stronghold*. Modern is my favorite format, [Thought-Knot Seer](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Thought-Knot+Seer) is my favorite card, and green is my favorite color. Also, cats rule!

But enough about me. Let's dive right in and take a look at some of the design and development commentary on some *Dominaria* card files from about a year ago.

For brevity, names have been initialed. Click below to meet the commenters.

## Click to Reveal

![](https://i.ormos.uk/ef/72/ef720e25ac1b4ff1389d81c9977841b7deca7e5cf8d15df7528af1b3635b7ad0.jpg)

 **DGH** – Dave Humpherys, lead set designer.

![](https://i.ormos.uk/39/49/3949c350f34b7a828d48a053045a7bc1cd1619c5e23b3276653cb8b0dea83f04.jpg) **EEF** – Ethan Fleischer, lead exploratory designer

![](https://i.ormos.uk/e0/0c/e00c2900e4532fed44efdbc0223f486ee1518c0cf594bb289867319eeda0f043.jpg) **KD** – Kelly Digges, lead writer

![](https://i.ormos.uk/cc/88/cc886ad1801d000e9f8ccad3e73a31d571306e9ce45cdc656ac198f23d06f9f0.jpg) **AF** – Aaron Forsythe, senior director of R&D

![](https://i.ormos.uk/8b/f8/8bf8b99d2d2a4ae192213f9c95a86e8da8d4ac6707a5b2e0affb9ff0d7f517a5.jpg)**Bryan** – Bryan Hawley, play designer

![](https://i.ormos.uk/73/dc/73dc2c209bef80978eea09781f3075d348fa6472480299108af0945ff889dce7.jpg)**KEN** – Ken Nagle, set designer

![](https://i.ormos.uk/dd/5b/dd5b36ed5c5c918218371bda13c7064cf292be614b36fc53d9679ecd6b71588e.jpg)**Eli** – Eli Shiffrin, set designer and rules manager

![](https://i.ormos.uk/af/ad/afad134c39a8069844fd333432659cc60d7d6b9581524321fb4ae35e443bbc9e.jpg)**Alli** – Alli Medwin, *Magic Online* editor

![](https://i.ormos.uk/2c/11/2c11e3c83c00b431c9ce63bd3fec77756dcb56c64267c66df8a0bdfce240983d.jpg)**Tabak** – Matt Tabak, senior editor

![](https://i.ormos.uk/19/49/1949645a01d310c86c6b0ac3edcf907cff356780740f155304fc31430b5cc543.jpg)**MDT** – Melissa DeTora, play designer

![](https://i.ormos.uk/5c/bf/5cbfaea6502ae9342b6d573f9edd9b8ccac53be3a0cd16066f3c4780e4e7397c.jpg)**GJ** – Glenn Jones, set designer and editor

![](https://i.ormos.uk/ae/44/ae44f5efd1b347b79dac49271ca1bb3fe5f3043d0369f06e99b86aa894d36fc6.jpg)**ABro** – Andrew Brown, play designer

![](https://i.ormos.uk/a3/b8/a3b88e7d7f0d7e9bc111f4e1149c808d9a8720ad945e30ef48046e924f760e83.jpg)**DougB** – Doug Beyer, creative lead

![](https://i.ormos.uk/35/43/35438afe971b374c1becc398c36ffbc0f53d897202a99416ae4bdb18ebb4f244.jpg)**JDR** – Jules Robins, designer

![](https://i.ormos.uk/82/2b/822b917034ff4543ec86ea9e0a479c80f7232f507471856a098422ca9b0c809b.jpg)**ID** – Ian Duke, Play Design lead

![](https://i.ormos.uk/62/d7/62d7e2c9ff49bab730e0151784d179a3178e53289b8a9fd4e5f808c086ac4351.jpg)**EVL** – Erik Lauer, co–lead set designer

![](https://i.ormos.uk/4d/dc/4ddc1a5610e25bdea670cea138b2b38fc61dbeefc03c0bcaea1898697863b95a.jpg)**YS** – Yoni Skolnik, set designer

![](https://i.ormos.uk/92/ce/92ceeab73eb3a7f33920535b070768559eb14c5b512cccee052bbb624575be15.jpg)**MJG** – Mark Globus, product architect

![](https://i.ormos.uk/85/af/85af9384b993c201d89b83c6d7a339df4e96bd1ec5030b95718b98f9c41dab33.png)**DMus** – Dan Musser, play designer

![](https://i.ormos.uk/b4/9a/b49a97d847733a73985c5d85979f9c0df999dfc0380369be66282a7035d6c565.jpg)**MJJ** – Mons Johnson, *Duel Masters* lead developer

![](https://i.ormos.uk/58/18/58182c8f04c91d292b0c044d72c2c3a5c48f40a95f28905aeed0ac4f507059d4.jpg)**NKM** – Nat Moes, editor

* * *

**Tragic Poet**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Tragic+Poet)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tragic+Poet)

DGH: Tragic Poet seems like a very good reprint given Sagas flavor with name, from Dominaria set, etc.

DGH: Reprint Urza's Legacy.

EEF: I love this reprint.

KD: Very flavorful and charming.

AF: "Ohh, tell us about Nicol Bolas again!" "Hmmm  . . .   okay." (dies)

KD: She works herself to death writing her magnum opus. Sad!

Bryan: Really cool reprint with Sagas in the set.

Talk about a perfect reprint! Originally from a Dominaria set? Check. Interacts with a major set mechanic? Check. I hope she returns the Saga The Eldest Reborn so she can come back and see how her magnum opus was received.

* * *

**Dub**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Dub)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Dub)

DGH: New from Ethan.

DGH: Changed instant to Aura.

KEN: 1W? :)

Eli: What is the cost "to dub" a creature? Two-dub.

Bryan: Extremely resonant. Love it.

DGH: I miss the name "Dub" here.

Alli: Also miss "Dub." It's elegant, simple, and not likely to be used elsewhere. This feels like it could be just top-down from that name.

Eli: Also loving "Dub."

Tabak: With that mana cost? "To Dub" I'd buy.

All right, there is a bit of R&D shorthand going on here, so let's break it down. When we reference mana costs on cards, we speak the number of the colorless part of the cost followed by the letter(s) form the colored part of the cost. The letter W is quite a mouthful to say, which leads us to shortening it even further, to simply "dub." Playtest names are usually cute and generally get their meaning across; however, they often get changed to something more creatively resonant. Dub costing 2W was such a perfect balance of wit, flavor, and simple elegance that it made it all the way to print without having to break from the original design.

* * *

**Seal Away**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Seal+Away)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Seal+Away)

DGH: Journey to Nowhere variant, cares about creatures up to 4 power.

DGH: Up to 4 power at color pie request.

MDT: I found this to be weak in FFL so far.

DGH: Might want to change to exile target tapped/attacking creature as long as in play.

EEF: FFL meeting: 1W Flash, exile a tapped creature an opponent controls until CARDNAME leaves the battlefield?

GJ: Changed.

Pro Tour *Hour of Devastation* took place around the same time that Seal Away was going through its paces in FFL. Hazoret the Fervent was the all-star of that Pro Tour, and we had a removal spell that wasn't quite pulling its weight. These factors combined brought forth a new addition to the Play Design process. We can now add targeted cards later down the line to keep certain other cards or strategies in check.

* * *

**Benalish Marshal**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Benalish+Marshal)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Benalish+Marshal)

DGH: New card from Standard mini-teams.

ABro: Glorious.

Another example of the new processes. With the expansion of the Play Design team over the last year, we have been able to run focused "mini-teams." This is when portions of R&D split off into small groups, each with a set of specific goals. Here, a team was built to brainstorm and design a bunch of standard power level cards. This takes some of the weight off of the Set Design team and allows Play Design to really flex its creative muscles. Also, Andrew Brown coming in with the pun.

* * *

**Healing Grace**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Healing+Grace)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Healing+Grace)

DGH: Changed to effectively choose both.

DougB: Creatively I really like associating dmg prevention with life gain like this, FWIW. The resonant "laying on hands" art for prevention effects is an odd match mechanically, since damage isn't really healed.

GJ: Dave: Should this be able to protect planeswalkers?

DGH: No, not unless clean words.

Tabak: I think "creature, planeswalker, or player" is fairly clean. If it's not, I have bad news about burn spells. :)

GJ: The words would be exactly as Tabak suggests, so I think it's easy to do; just wasn't within the prescribed scope of cards I'd automatically update.

DGH: Okay, changed to those words.

ABro: Thanks to Play Design we can make stronger cards. Alpha power creep, yw.

Talk about power creeping on Healing Salve! Interestingly, Healing Grace here was being developed around the same time we decided to do away with the planeswalker redirection rule and let direct damage spells target planeswalkers instead. To further power creep Healing Salve, Glenn wanted this to be able to prevent damage to planeswalkers as well. It turned out the words would end up cleaner than anyone expected  . . .   Sorry, Healing Salve (#notsorry).

* * *

**Tolarian Scholar**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Tolarian+Scholar)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Tolarian+Scholar)

DGH: Moved down to 3 mana.

JDR: Wizards that are just about attacking and blocking are still super strange to me. I imagine there are limited implications.

DGH: Note makes sense. We are in tough spot where what makes this card Limited playable is that it has the hidden text "This counts as a Wizard," something we do for vanillas at times.

In *Magic* terms, a "vanilla" creature is one with a text box that is blank except for flavor text. Tolarian Scholar appears to be a vanilla creature, but since one of the Limited themes is "Wizards matter," this scholar here is more than meets the eye. What kind of vanilla should that be called?

* * *

**Arcane Flight**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Arcane+Flight)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Arcane+Flight)

DGH: Going for something simple.

EEF: Simple and appealing.

DGH: Combo with vanilla legend.

ABro: P1P1 Yargle, P2P1 thiiiisssssss.

It doesn't get much simpler than this. Sorry, Flight, you'll have to take a back seat to your arcane cousin. There's nothing quite like enchanting your beloved house cat with some glowing wings and letting them zip across the skies. Also, tossing this on a Yargle, Glutton of Urbog is some serious business! Ten ya.

* * *

**In Bolas's Clutches**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=In+Bolas%27s+Clutches)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=In+Bolas%27s+Clutches)

DGH: New design that seemed fun in theme.

DGH: Sounds like this might want to show Liliana, which then works better.

DGH: Added legendary.

ABro: Awesome that this triggers historic.

I always thought Bolas was capable of clutching many things. Historic describes legendaries, artifacts, and Sagas. Here, we get a non-Saga enchantment that gets to be historic as well. Adding Liliana to the art gave us a delightful peek at a truly awesome story moment  . . .   for Nicol Bolas.

* * *

**Naban, Dean of Iteration**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Naban%2C+Dean+of+Iteration)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Naban%2C+Dean+of+Iteration)

DGH: New from Andrew B. Fits pretty well with what's going on in set, lots of Wizards do have ETBs here. Somewhat weird words. Will excite people with Snapcaster.

DGH: Could use some opinions on this card. Is this too narrow? Is it cool if enough Wizards here have ETBs? Is it weird given Panharmincon is around another 6 months?

Eli: It inspires me to find Wizards with cool ETBs to build a deck around. It's pretty narrow, but narrow in an encouraging way that reminds me of when I was a new player discovering new ways to think about building decks.

Eli: Does anything break with Arcane Adaptation from XLN teaching all of your creatures Wizardly ways?

ID: Nothing that wouldn't already break with Panharmonicon.

Nice one, Andrew! Wizardharmonicon. If you put enough Wizards together in a room, sometimes magic just  . . .   happens. Wizards developing cards for other Wizards. Could this be Wizardception?

* * *

**Zahid, Djinn of the Lamp**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Zahid%2C+Djinn+of+the+Lamp)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Zahid%2C+Djinn+of+the+Lamp)

EEF: New card by Ethan Fleischer.

EVL: Nice!

Eli: Some Lamp Djinns emerge from Vehicles. They have the easy life.

YS: Awesome!

DGH: Does this card want there to be a lamp in the set?

MJG: Cool concept, though I agree that a lamp doing this could be cooler.

DGH: Added legendary.

DGH: Should this be noncreature artifact?

Eli: Thoughts on tapping a creature and an artifact plus 2U for the cost? The creature has to rub the artifact.

DGH: Going to Eli's suggestion

ID: Strong with Pirates that make Treasure. FFL also liked 3U and 5/6.

KD: 5/6 has upside for the Moti callback.

DGH: Going to 3U and 5/6 then if that's on the table.

DGH: Don't have to tap creature as part of cost (again).

The flavor of Zahid, Djinn of the Lamp is extraordinary. I was sad when I first read that we took away the cost that you had to tap a creature in order to activate this. It seemed so fitting for the creature to rub the artifact to get the Djinn out. The reason that was removed was twofold. From a gameplay perspective, it wasn't strong enough, and why would you actually need a creature to rub the lamp? You are a Planeswalker! You pay 3U and YOU rub the lamp  . . .   I hope Mahamoti Djinn isn't too upset.

* * *

**Windgrace Acolyte**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Windgrace+Acolyte)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Windgrace+Acolyte)

ABro: Flying cat warrior? Is creature typing correct/possible?

Eli: Concept checks out, it's a cat riding a dinosaur.

ABro: Okay I know nothing.

DMus: Are you ABro or ASno?

In Andrew's defense, neither Cats nor Warriors are normally depicted flying through the air. Unless they get enchanted with Arcane Flight, of course. While his question might seem silly, we do visit a lot of worlds, and maybe on some of them cats DO fly. Here we just have a Cat riding a dinosaur, obviously.

* * *

**Fungal Infection**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Fungal+Infection)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Fungal+Infection)

EEF: I really like this card.

GJ: Charming.

Alli: This didn't take long to grow on me. Big fan.

KEN: Deathspore Thallid's best impression of Blister Beetle.

MJJ: This seems quite nice vs mono-red.

Simple. Powerful. Charming. Soon it'll grow on you, too. Play Design loves having answers in place for powerful cards, and this is one of the cleanest answers to a turn-one Llanowar Elves.

* * *

**Final Parting**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Final+Parting)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Final+Parting)

DGH: New design. Callback toward Demonic Tutor and Buried Alive. Jarad's Orders that can hit noncreatures.

KD: This is really cool.

EEF: Very cool design.

DGH: Gets Liliana + reanimation target. Might be better than we think.

DGH: Does this need to exile itself?

NKM: I will get Yawgmoth's Will and Tendrils. (I think this is strong but fine.)

Nat is our resident Vintage aficionado, and having someone like him in R&D is valuable to the process of creating *Magic* cards for everyone. The last time we stapled Demonic Tutor and Dark Ritual together, it had a huge effect on Eternal formats. Will Final Parting have the same impact?

* * *

**Josu Vess, Lich Knight**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Josu+Vess%2C+Lich+Knight)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Josu+Vess%2C+Lich+Knight)

YS: I like this a lot!

MJG: Cool, but 12 mana is a lot.

Alli: I've had this guy in my deck in multiple playtests in different archetypes, and not once have I come even close to kicking it. Agree with MJG that 12 is too much.

YS: I'd still like this at 10 mana total.

DGH: Will move down to 11 mana for now.

DGH: Cut a mana off the kicker.

DGH: Added Zombie to token type based on rare poll feedback.

MJJ: Now that's a text box.

DougB: Rad.

DGH: 4/4 -> 4/5.

ABro: Can't have its glory brought. Sorry Glorybringer.

Josu here is another example of us making a change based on what is happening in real-world competitive *Magic*. With Glorybringer seeing significant play, we wanted to make sure you didn't curve Josu right into your opponent's Dragon and get a case of the feel-bads. Adding a point of toughness was a more flavorful change than making this into a Dragon. Will you live the dream of kicking this for the full 20 power worth of creatures?

* * *

**Yargle, Glutton of Urborg**

[![](http://gatherer.wizards.com/Handlers/Image.ashx?type=card&name=Yargle%2C+Glutton+of+Urborg)](https://web.archive.org/web/20180504000000/http://gatherer.wizards.com/Pages/Card/Details.aspx?name=Yargle%2C+Glutton+of+Urborg)

DGH: Legendary Vanilla

KEN: Secret game text "This deals commander damage".

Alli: Another one to check off the P/T matrix!

GJ: So, Human Insect Frog Spirit?

Another secret non-vanilla creature, as Ken points out. Yargle here is the first creature with this specific power and toughness combination. The story of how a lowly Frog became a legend and eventually the mascot of all of Dominaria is an awe-inspiring tale.

* * *

Looks like that is all we have time for today. Come back next week when we finish with red, green, multicolor, artifacts, and lands!

See you then,

Dan Musser

[@daniis7](https://twitter.com/@daniis7)