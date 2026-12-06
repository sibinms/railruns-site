# RailRuns public pages

This repository holds the public web pages for the RailRuns app: the privacy policy, support page and terms. The App Store and Google Play ask for links to these pages, so they need to be online and up to date.

Each page is a plain text file written in Markdown. GitHub turns them into web pages automatically. You don't need to install anything.

## The pages

| File | What it is for |
|---|---|
| `privacy.md` | **Privacy policy.** Explains what the app keeps on the phone, what it sends to our server, and who else sees it. The App Store and Google Play both require a link to this page. |
| `support.md` | **Support page.** How people get help. The App Store requires a support link. |
| `terms.md` | **Terms of use.** A short draft. Optional for the stores, but good to have. |
| `index.html` | **Home page.** The app's landing page: what it does, how it works, screenshots, privacy summary, common questions and the store buttons. The words are plain HTML and can be edited like the other pages. |
| `_data/faq.yml` | **The questions on the home page.** Search engines are given the same text, so edit questions here only. |
| `_includes/store-buttons.html` | The App Store and Google Play buttons. |
| `_includes/structured-data.html` | Facts about the app for search engines (free, iPhone and Android versions, screenshots). |
| `_layouts/default.html` | The header, footer and search-engine tags shared by every page. |
| `sitemap.xml`, `404.html` | The list of pages for search engines, and the "page not found" page. |
| `assets/` | The app icon, screenshots, `og-image.png` (the picture shown when the link is shared) and `site.css` (colours and layout; the site is always light). |
| `_config.yml` | Website settings: site title, the title shown in search results, the site address and the two store links. |
| `README.md` | This guide. It is not shown on the website. |

## When the app is live in a store

Open `_config.yml` and paste the store link between the quotes: `app_store_url` for the App Store, `play_store_url` for Google Play. That store's button then changes from "Coming soon" to "Download on the App Store" or "Get it on Google Play", and search engines are told about the store page too. Also update the "When can I download it?" answer in `_data/faq.yml`.

## Search engines

The pages already carry titles, descriptions, link-preview pictures and app facts for search engines, and `sitemap.xml` lists every page. To help Google find the site sooner, add it in [Google Search Console](https://search.google.com/search-console) as a URL-prefix property (`https://sibinms.github.io/railruns-site/`) and submit `https://sibinms.github.io/railruns-site/sitemap.xml`.

## What needs filling in

Nothing at the moment: the placeholders have been filled in.

The privacy policy and terms start with a **"DRAFT. Not legal advice."** note. Leave it there until someone who can give legal advice has read the page, then check with the app owner before removing it.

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
