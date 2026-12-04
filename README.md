# Location history archives

This private repository supports independent property history sites. Each property keeps its web files and research in `sites/<slug>/`. Shared presentation and build code live in `shared/location-history/`.

| Property | Web files | Research |
| --- | --- | --- |
| [15–21 Hill Street](https://hill-street-history.pages.dev/) | [`sites/hill-street/public/`](sites/hill-street/public/) | [`sites/hill-street/research/`](sites/hill-street/research/) |
| [Woodcrest Drive](https://woodcrest-drive-history.pages.dev/) | [`sites/woodcrest/public/`](sites/woodcrest/public/) | [`sites/woodcrest/research/`](sites/woodcrest/research/) |
| [1066 Via Baja](https://1066-via-baja-history.pages.dev/) | [`sites/1066-via-baja/pages/`](sites/1066-via-baja/pages/) | [`sites/1066-via-baja/research/`](sites/1066-via-baja/research/) |
| [5572 Claremont Avenue](https://5572-claremont-history.pages.dev/) | [`sites/5572-claremont/pages/`](sites/5572-claremont/pages/) | [`sites/5572-claremont/research/`](sites/5572-claremont/research/) |

Hill Street and Woodcrest keep ready-to-publish HTML and assets in `public/`. Woodcrest also keeps its page source in `content/` and rebuilds with `python3 sites/woodcrest/build.py`. A new property can use the shared starter to generate its own `dist/` inside its property directory.

## Start a property

Copy `shared/location-history/starter/` to `sites/<slug>/`. Use a lowercase slug with letters, numbers, and hyphens. Set the site title and description in `site.json`, then add evidence-led content to the three HTML fragments in `pages/`: Home, History and About. Keep culture, residents, trivia, land and building-detail stories together in chronological History, with an image for every post. Do not add separate Culture, Residents or Trivia tabs. Put reviewed images and other public files in `assets/`. Use `/assets/` URLs in the pages and place any Cloudflare redirects in the property's `_redirects` file. When consolidating an existing property, preserve section bookmarks in History and redirect its retired page URLs.

Keep the research scope in the property's `AGENTS.md` and working material in `research/`, starting with `research/RESEARCH.md`. The shared builder publishes the HTML pages, shared presentation, approved assets, and redirects. Use the ignored `.local/` directory for any separate publishing checkouts.

From the repository root, build one property with:

```sh
python3 shared/location-history/build_history.py <slug>
```

The output is `sites/<slug>/dist/`. Preview it with a static server to check all three pages and sources. A server with Cloudflare Pages routing also resolves extensionless URLs, redirects, and the custom 404. The original `build.py` entry point retains the six-page layout for properties that have not been consolidated.

## Review History before publishing

Before any release that publishes a History page, run the [History narrative review](.agents/skills/history-narrative-review/SKILL.md) on the full page. Check how each entry connects to the one before it. Check dates, claims, and captions against the sources. Check existing bookmarks on the page you will publish.

If `main` triggers the release, finish the review before you push or merge to `main`.

## Publish a new property

Each new property gets a separate Cloudflare Pages Direct Upload project and its own public URL. GitHub Actions builds and publishes the property when its site files change on `main`. [Cloudflare Direct Upload with continuous integration](https://developers.cloudflare.com/pages/how-to/use-direct-upload-with-continuous-integration/)

1. Create the property’s Pages project and record its project name and production URL. Set up a GitHub environment named `<slug>-production` with a deployment branch rule for `main`. Store the Cloudflare account ID as the environment variable `CLOUDFLARE_ACCOUNT_ID` and a Pages Write token for that account as the environment secret `CLOUDFLARE_API_TOKEN`.
2. Use [the Woodcrest workflow](.github/workflows/deploy-woodcrest.yml) as the model for `.github/workflows/deploy-<slug>.yml`. Set the project name, environment, production URL, concurrency group, build command, and upload directory for the new property. Keep the `main` push trigger, the `main` guard for manual runs, and Wrangler’s lookup of the Cloudflare production branch. For the shared starter, run `python3 shared/location-history/build_history.py <slug>` and upload `sites/<slug>/dist/`. For a ready-to-publish static site, upload its `public/`.
3. Put the workflow file and the actual build inputs in its `push.paths` list. For the shared starter, include `sites/<slug>/site.json`, `sites/<slug>/pages/**`, `sites/<slug>/assets/**`, and `sites/<slug>/_redirects`, plus both `shared/location-history/build_history.py` and `shared/location-history/build.py`, the stylesheet, and the navigation scripts it uses. For a site with its own builder, watch its source, build script, and public assets. Keep the list limited to deployment inputs so research and unrelated property edits skip the workflow. [GitHub Actions path filters](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore)
4. After merging the workflow to `main`, verify that GitHub Actions deploys to the property’s Cloudflare production URL. Check its public pages, bookmarked History entries, and representative assets.

## Existing deployments

- Hill Street uses Cloudflare’s Git integration. It publishes `sites/hill-street/public/` from `main` and watches `sites/hill-street/public/*`. [Cloudflare build watch paths](https://developers.cloudflare.com/pages/configuration/build-watch-paths/)
- Woodcrest uses GitHub Actions and Cloudflare Direct Upload. Its [publishing notes](sites/woodcrest/README.md) cover the triggers and both of its public URLs.
