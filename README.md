# RailRuns public pages

This repository holds the public web pages for the RailRuns app: the privacy policy, support page and terms. The App Store and Google Play ask for links to these pages, so they need to be online and up to date.

Each page is a plain text file written in Markdown. GitHub turns them into web pages automatically. You don't need to install anything.

## The pages

| File | What it is for |
|---|---|
| `privacy.md` | **Privacy policy.** Explains what the app keeps on the phone, what it sends to our server, and who else sees it. The App Store and Google Play both require a link to this page. |
| `support.md` | **Support page.** How people get help. The App Store requires a support link. |
| `terms.md` | **Terms of use.** Optional for the stores, but good to have. |
| `index.html` | **Home page.** The app's landing page: what it does, how it works, screenshots, privacy summary, common questions and the store buttons. The words are plain HTML and can be edited like the other pages. |
| `_data/faq.yml` | **The questions on the home page.** Search engines are given the same text, so edit questions here only. |
| `_includes/store-buttons.html` | The App Store and Google Play buttons. |
| `_includes/structured-data.html` | Facts about the app for search engines (free, iPhone and Android versions, screenshots). |
| `_layouts/default.html` | The header, footer and search-engine tags shared by every page. |
| `sitemap.xml`, `robots.txt`, `404.html` | The list of pages for search engines, where to find it, and the "page not found" page. |
| `stations/`, `_layouts/station.html`, `tools/build_station_pages.py` | The station pages, their design, and the script that makes them (see below). |
| `compare/`, `_layouts/compare.html` | **Comparison pages** (for example `compare/where-is-my-train.html` → railruns.com/compare/where-is-my-train/): a Yes / No table of RailRuns and another train app. Each answer for the other app must come from its store page or website (listed under `sources`), with the date checked in `checked`; "—" when its store page doesn't say. Check them again every 3 months. |
| `assets/` | The app icon, screenshots, `og-image.png` (the picture shown when the link is shared) and `site.css` (colours and layout; the site is always light). |
| `_config.yml` | Website settings: site title, the title shown in search results, the site address and the two store links. |
| `SEO.md` | **SEO playbook:** the rules every page follows, what to do in what order, how to check it worked, and a log of changes. Not shown on the website. |
| `README.md` | This guide. It is not shown on the website. |

## The address

The site lives at **https://railruns.com**. The `CNAME` file and `url` in `_config.yml` both name that domain; GitHub Pages serves the site there and sends visitors of the old address (`sibinms.github.io/railruns-site`) to it. `railruns.in` forwards to railruns.com from the domain registrar. `railruns.org` is the home of the open station facts (the `railruns-stations` repository's GitHub Pages): https://railruns.org/ and https://railruns.org/stations.json.

## Store links

The App Store link is set (the India store, where the app is sold). When the Android app is live, open `_config.yml` and paste its link between the quotes after `play_store_url`. The Google Play button then changes from "Coming soon" to "Get it on Google Play", and search engines are told about the store page too. Also update the "When can I download it?" answer in `_data/faq.yml` and the last answer on `support.md`.

## Station pages

`stations/` has one page per railway station (for example `stations/ktym.html`), with what's at the station, what's a short walk away, phone numbers, a map link, nearby stations and the store buttons. They are made from the open RailRuns station facts (the `railruns-stations` repository) by a script, not written by hand:

```
python3 tools/build_station_pages.py
```

It reads `../railruns-stations/dist/stations.json` (or a path or https address you give it), writes the pages and `_data/stations.json` (the list on `stations/index.html`), and leaves pages it didn't write alone. A station gets a page once at least three facts are known about it (`MIN_FACTS` in the script): fewer would be a near-empty page, which helps nobody and makes search engines trust the site less. Run it again after the station facts change, then commit. The page design is `_layouts/station.html`.

The pages use only those open facts, never the train data the app gets from its data provider.

## Building the site on your computer

GitHub builds the site by itself. To see a change before it goes live (needs Ruby 3.3.5, named in `.ruby-version`):

```
bundle install
LC_ALL=en_US.UTF-8 bundle exec jekyll serve
```

then open http://127.0.0.1:4000.

## Search engines

The pages already carry titles, descriptions, link-preview pictures and app facts for search engines, and `sitemap.xml` lists every page with the day it last changed: `last_modified` at the top of each page. **When you change what a page says, set its `last_modified` to that day**; a design change doesn't count. The station script keeps each station page's date until its facts change. To help Google find the site sooner, add it in [Google Search Console](https://search.google.com/search-console) as a Domain property for `railruns.com` and submit `https://railruns.com/sitemap.xml`.

## What needs filling in

Nothing at the moment: the placeholders have been filled in.

The privacy policy and the terms were rewritten and published without a draft note on 12 December 2026, at the owner's request. Neither has been read by a lawyer. Before changing what either page promises, check it against what the apps and server really do, and get the owner's approval.

The contact address on the privacy policy, support page and terms is info@railruns.com. It is a Hostinger mailbox, and the domain's mail records point to Hostinger, so mail sent to it arrives. Read it in Hostinger's webmail. If the address ever changes, change it on all three pages.

## How to edit a page on github.com

1. Open the file on github.com, for example `privacy.md`.
2. Click the **pencil icon** (top right of the file) to edit.
3. Make your changes. Click **Preview** to see how it will look.
4. Click **Commit changes…**, write a short note saying what you changed (for example "Fill in contact email"), and click **Commit changes** again.

If GitHub Pages is turned on, the website updates by itself a minute or two later.

### A few Markdown basics

- `# Title` is a big heading, `## Section` a smaller one.
- `**bold**` shows as **bold**.
- A line starting with `- ` is a bullet point.
- `[link text](page.html)` makes a link.

## Important: keep the privacy page in step with the app

The privacy policy must say exactly the same things as:

- the **Privacy page inside the app**,
- the **"Private by design" section and the data question on the home page** (`index.html` and `_data/faq.yml`), and
- the **privacy answers given to the App Store and Google Play** (what data the app collects and why).

If they disagree, the app can be rejected or removed from the stores. So:

- **Before changing what the privacy policy says** (not just fixing a typo or filling a placeholder), **talk to the app owner first.**
- **If you hear the app has changed** how it handles data, tell the app owner so all three can be updated together.

## Things that must never go in this repository

This repository is public: anyone on the internet can read it, including its history.

- No app source code, server addresses, passwords, API keys or secret settings.
- No personal details beyond the contact details you choose to publish.
- Don't name the company that supplies our train data. Call it "our railway data provider", as the policy does.
- Don't say the train data comes from IRCTC or Indian Railways. RailRuns is independent and not affiliated with them.
