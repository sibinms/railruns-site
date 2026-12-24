# SEO playbook

How railruns.com earns its place in Google: the rules, what to do in what order, and how to tell whether it worked.
It is not shown on the website.

SEO is slow and never finished. Do **one thing at a time**, wait until Search Console shows its effect, then do the next.
A small step can be checked and undone; ten steps at once can't.

## The rules

These come from Google's own guidance and from this project's decisions. Every new page must follow them.

1. **Useful to people, not made to rank.** Ask: would someone who arrived from a friend's link, not from Google, find this
   page useful? If not, don't publish it. ([Google: helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content))
2. **No pages in bulk.** Many look-alike pages made mainly to rank count as spam, whoever or whatever made them. A page
   per station is fine only because each one holds at least 3 real facts (`MIN_FACTS` in `tools/build_station_pages.py`).
   Never lower that number to get more pages. ([Google: spam policies](https://developers.google.com/search/docs/essentials/spam-policies))
3. **Facts with a source and a date.** Every fact on a page comes from somewhere a reader can check, and says when it was
   checked. Never invent or reword reviews, ratings or quotes.
4. **Never buy or swap links.** Links must be earned by being useful. Paid links count as link spam.
5. **Never add RailRuns to Wikipedia ourselves.** Others may; we don't.
6. **Comparison pages** (`compare/`):
   - Yes / No only. "—" when the other app's store page or site doesn't say. Never "No" for the other app without proof.
   - RailRuns gets "Yes" only for what the released app does: nothing switched off, unmerged or planned.
   - Test both apps on a phone before publishing, and keep a screenshot of each row's evidence in the notes.
     Google asks comparisons for first-hand evidence, not only store text. ([Google: writing reviews](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews))
   - No logos, no star ratings, no "best" or "No. 1". The other app's name is used only to say which app we mean.
     Follow ASCI's rules on comparative advertising: fair, factual, checkable.
   - Re-check every 3 months and update `checked`.
7. **Plain words.** Short sentences anyone can follow. No jargon.
8. **Never name the app's data provider** on any page, and never say the data comes from IRCTC.
9. **Dates in the sitemap must be true.** When you change what a page says, set its `last_modified` to that day.
   A design change doesn't count. Station pages manage their own date.

## Order of work

| When | Do | Before the next step, check |
|---|---|---|
| Now to end of Dec 2026 | Nothing new. Watch Search Console. | Most of the ~624 pages are indexed; no errors under Pages or Sitemaps |
| From 26 Dec 2026 | Look at Performance again, a week after Google's December core update finished (18 Dec). Add no new station pages. | Is the average position still near 56, or moving back towards 12? |
| January 2027 | Improve about 10 busy station pages first: enquiry phone numbers checked against a source, and more useful detail. Leave the other station pages as they are. | Those 10 do better than the rest after a few weeks. Only then improve more. |
| After that | Share the open station data with one community at a time: datameet, then the OpenStreetMap India forum, then GitHub lists of open datasets. Moved up because only railruns.org links to us. | Did anyone use or link it? |
| Then, every 2–3 weeks | One new comparison, tested by hand. Order: ixigo Trains, RailYatri, ConfirmTkt, NTES, IRCTC Rail Connect | The previous comparison is indexed and shows impressions |
| After 3 comparisons | A `/compare/` page listing them | It links to each one and they link back |
| Monthly | Refresh the station facts and run `tools/build_station_pages.py https://railruns.org/stations.json` | New pages have 3+ facts; no near-empty pages |
| Every 3 months | Re-check every comparison against the current apps | Nothing out of date |

Ideas for later, one at a time: a short data story from the station facts
(for example, how many stations have free Wi-Fi, by state).

## Before publishing a new page

- [ ] Someone would find it useful without Google.
- [ ] It is not a near-copy of another page with a few words swapped.
- [ ] Title and description say what's on the page, in plain words.
- [ ] Every fact has a source and a date; nothing is invented.
- [ ] `last_modified` is today.
- [ ] It is linked from at least one other page (not only the sitemap).
- [ ] Checked in the local preview on a phone-sized screen.

## Checking results

In [Search Console](https://search.google.com/search-console) for railruns.com:

- **Pages:** how many are indexed, and why others aren't. "Crawled, currently not indexed" on many pages of one kind
  means Google finds them thin: improve them before adding more.
- **Performance:** impressions and clicks per page and per search. Look a few weeks after a change, not the next day.
- **Sitemaps:** the sitemap is read without errors.

## Log

Write one line for each SEO change: the date, what changed, and what Search Console showed afterwards.

| Date | Change | Result |
|---|---|---|
| 2026-12-18 | No change of ours. Google's December core update finished this day; the likely cause, not proven. A new site's early boost fading may be part of it | Average position fell from 12 (17 Dec) to 55–57 (19–22 Dec); impressions from 4,673 a day to 56–77. No manual action or security issue. 627 pages indexed, 27 waiting. 28 clicks in total since 10 Dec; Search Console names the search for only 6, and 5 of those were for a station's phone or enquiry number. One outside site links to us: railruns.org. Check again from 2026-12-26 |
| 2026-12-14 | Station pages say where each station is (district, state, zone, division, lines, opening year), show its name in the local script and link its next stations; 27 state pages list stations by district. Done because Search Console marked 7 thin station pages "Crawled - currently not indexed" | Check that report again around 2027-01-15 |
| 2026-12-14 | Android app live: Google Play link set, "coming soon" removed, search engines told about the Play Store page | |
| 2026-12-11 | 609 station pages (West Bengal added); stations page says India has 7,400+ stations | |
| 2026-12-11 | Comparison with Where is my Train (from store listings, not yet tested by hand) | |
| 2026-12-11 | Footer links the comparison; sitemap gives each page's real change date | |
| 2026-12-11 | Open station facts moved to railruns.org, with a link back to railruns.com | |
| by 2026-12-11 | railruns.com in Search Console; sitemap submitted | |
