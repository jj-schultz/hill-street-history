# Location history archives

- The user always approves downloading image and PDF assets. Download them as needed without asking for approval.
- For every map that shows the location, show a red outline of the lot or the house on the map.
- Start a Git-backed property under `sites/<slug>/`. Keep the project instructions at that directory’s root and its research files in `research/`. See `README.md` for the shared builder and Cloudflare setup.
- Give each new property its own Cloudflare Pages Direct Upload project. Use the Woodcrest workflow as the model for GitHub Actions. Deploy automatically from `main` when the property’s build inputs, public assets, shared dependencies, or workflow change.
- Follow the instructions in the selected property's folder. Keep any separate publishing checkouts in the ignored `.local/` directory.
- Every post on a property's History page must include an image.
- For all new property projects, combine culture, residents, trivia, land and building-detail posts in the chronological History view. Use Home, History and About navigation; do not create separate Culture, Residents or Trivia tabs. Merge overlapping material, retain source qualifications, and illustrate every History post. Use `python3 shared/location-history/build_history.py <slug>` for this three-page layout. When consolidating an existing property, preserve old bookmarks and redirect retired page URLs to History.
- Before any release that publishes a History page, run the [History narrative review](.agents/skills/history-narrative-review/SKILL.md) on the full page. If `main` triggers the release, finish the review before you push or merge to `main`.
- Publish only the selected property's reviewed static output. Keep working notes and unpublished source material outside that output.
