# A brief history of Wizards’ *Magic* websites

An old link to a *Magic* article can tell you which version of the Wizards website it came from. These notes grew out of the research for [Ormos](../README.md).

## `www.wizards.com/Duelist_Online/` and `www.wizards.com/duelist/`

Wizards put selected articles from *The Duelist* on the web. A [December 1996 capture of Jim Lin’s “In Control”](https://web.archive.org/web/19961221161309/http://www.wizards.com/Duelist_Online/Issue_8/8-in_control.html) survives from the first of these sites. The [back issues page](https://web.archive.org/web/19990422023926/http://www.wizards.com/Duelist_Online/DOL_Back_Issues.html) links to the magazine’s tables of contents. Those list more articles than Wizards published online.

Wizards later served articles under `/duelist/Issue_*` and grouped them in directories such as `/duelist/columns/`. Ormos links these addresses to the same article. The [back issues directory](https://archive.ormos.uk/the-duelist) uses the date from each issue when it differs from the directory. For example, [issue 14](https://archive.ormos.uk/the-duelist/issue-14) says December 1996, while the directory says November.

Wizards also published web features such as [Will McDermott’s Barcelona Diary](https://archive.ormos.uk/columns/duelist-barcelona-diary). Some captures return an error page even with HTTP status 200. For the diary, the original HTML for part two and later ASP captures for the other entries preserve the text.

The covers for issues 18, 20, 23–27, 31 and 35 come from [scans of the magazine](https://www.mtghistory.info/Docs/TheDuelist/TheDuelist.html). The other covers come from Wizards. The image URLs in [the media list](../data/media-urls.jsonl) identify each source.

## `www.wizards.com/default.asp` - January 1, 2002

The original magicthegathering.com site served articles through `default.asp`. The `x` query parameter specified the article. For example, `default.asp?x=mtgcom/daily/aa1` took you to Anthony Alongi’s [“On Your Mark... Get Set... Radiate!”](https://archive.ormos.uk/en/articles/seriousfun/2002/01-01-on-your-mark-get-set-radiate).

Alongi’s article is dated January 1, 2002, a day before Mark Rosewater introduced the new site in [“In the Beginning...”](https://archive.ormos.uk/en/articles/feature/2002/01-02-in-the-beginning).

The last copy of the [`mtgcom/fullarchive` index](https://web.archive.org/web/20080518031038/http://www.wizards.com/default.asp?x=mtgcom/fullarchive) recovered for Ormos dates to May 18, 2008. Despite the name, [its 5,854 entries](../data/sources/wizards-fullarchive-20080518.md) cover only articles from the original `default.asp` publishing system.

## `www.wizards.com/Magic/Magazine/` - August 26, 2008

The transition to the new MagicTheGathering.com happened around August 26, 2008, when Wizards published [Welcome to the New Magicthegathering.com!](https://web.archive.org/web/20080831014057/http://www.wizards.com/Magic/Magazine/Article.aspx?x=mtg/daily/news/082608).

The second site served articles through `Article.aspx` and kept the `x` query parameter. Other pages included `Events.aspx`, `News.aspx` and `Hall of Fame.aspx`.

## `magic.wizards.com` - June 17, 2014

Wizards launched magic.wizards.com in June 2014 with [Welcome to the New Magic Site!](https://web.archive.org/web/20140621150155/http://magic.wizards.com/en/articles/archive/welcome-new-magic-site-2014-06-17).

The `generator` meta tag identified Drupal 7 as the content management system. The site used a custom theme called `wiz_mtg`.

Between September 1 and September 9, 2017, Wizards made `https://` the default on the site.

Between August 22 and August 27, 2018, the `wiz_mtg` theme changed. The `length` that the Wayback Machine reported for a page jumped from about 20 KB to about 80 KB. This appears to be because Wizards embedded complex SVG logos directly in the page.

## `magic.wizards.com` 2, Electric Boogaloo - November 8, 2022

In [A New Daily(MTG)](https://magic.wizards.com/en/news/announcements/a-new-daily-mtg), Wizards set November 10 as the date for DailyMTG’s move from Drupal to the same publishing system that powered Magic.gg.

The new system appears to be [Contentful](https://contentful.com). The page source includes image URLs on `images.ctfassets.net`.

Wizards left many older articles behind in the move. That’s why the [Ormos project](https://github.com/maxmakesmagic/ormos) started.
