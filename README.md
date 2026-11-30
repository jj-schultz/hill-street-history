# Location history archives

This private repository supports independent property history sites. Each property keeps its web files and research in `sites/<slug>/`. Shared presentation and build code live in `shared/location-history/`.

| Property | Web files | Research |
| --- | --- | --- |
| [15–21 Hill Street](https://hill-street-history.pages.dev/) | [`sites/hill-street/public/`](sites/hill-street/public/) | [`sites/hill-street/research/`](sites/hill-street/research/) |
| [Woodcrest Drive](https://woodcrest-drive-history.pages.dev/) | [`sites/woodcrest/public/`](sites/woodcrest/public/) | [`sites/woodcrest/research/`](sites/woodcrest/research/) |

Hill Street and Woodcrest keep ready-to-publish HTML and assets in `public/`. Woodcrest also keeps its page source in `content/` and rebuilds with `python3 sites/woodcrest/build.py`. A new property can use the shared starter to generate its own `dist/` inside its property directory.

## Start a property

Copy `shared/location-history/starter/` to `sites/<slug>/`. Use a lowercase slug with letters, numbers, and hyphens. Set the site title and description in `site.json`, then add evidence-led content to the six HTML fragments in `pages/`. Put reviewed images and other public files in `assets/`. Use `/assets/` URLs in the pages and place any Cloudflare redirects in the property's `_redirects` file.

Keep the research scope in the property's `AGENTS.md` and working material in `research/`, starting with `research/RESEARCH.md`. The shared builder publishes the HTML pages, shared presentation, approved assets, and redirects. Use the ignored `.local/` directory for any separate publishing checkouts.

From the repository root, build one property with:

```sh
python3 shared/location-history/build.py <slug>
```

The output is `sites/<slug>/dist/`. Preview it with a static server to check the six pages and sources. A server with Cloudflare Pages routing also resolves extensionless URLs, redirects, and the custom 404.

## Cloudflare Pages

| Project | Production branch | Build root | Build command | Output | Build watch paths |
| --- | --- | --- | --- | --- | --- |
| Hill Street | `main` | Repository root | None | `sites/hill-street/public` | `sites/hill-street/public/*` |
| New property | `main` | Repository root | `python3 shared/location-history/build.py <slug>` | `sites/<slug>/dist` | `sites/<slug>/site.json`, `sites/<slug>/pages/*`, `sites/<slug>/assets/*`, `sites/<slug>/_redirects`, `shared/location-history/*` |

Woodcrest uses [GitHub Actions](.github/workflows/deploy-woodcrest.yml) to deploy to its existing Cloudflare Direct Upload project on `main`. Its [publishing notes](sites/woodcrest/README.md) cover triggers and both public URLs.

Create a separate Pages project for each new property, connect it to this private repository, and apply the matching settings. Enable automatic production deployments. For new projects set automatic preview branches to **None** so draft branches are reviewed locally. The watch paths are relative to the repository and only affect ordinary push-triggered builds. [Cloudflare monorepo setup](https://developers.cloudflare.com/pages/configuration/monorepos/) · [Cloudflare build watch paths](https://developers.cloudflare.com/pages/configuration/build-watch-paths/)

The default Git integration limit is five Pages projects per repository, including Hill Street. At the limit, new properties use their own Direct Upload Pages projects. A GitHub Actions workflow triggered on `main` can select affected property folders, build each one, and run Wrangler with its own project name and output directory. Keep the Cloudflare credentials in GitHub secrets. The existing Pages projects keep their current source connections. [Cloudflare Direct Upload with CI](https://developers.cloudflare.com/pages/how-to/use-direct-upload-with-continuous-integration/)

For a standalone local property, deploy only its reviewed static output to its Direct Upload project. Use a preview branch first, then upload the same output to the production branch after checking the pages and assets. [Cloudflare Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/)
