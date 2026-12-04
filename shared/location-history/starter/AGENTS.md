# Property history

- Record the property, geographic extent, research questions, and historical cutoff here before researching.
- Keep dated source citations, conflicting evidence, and open leads in `research/RESEARCH.md`. Check nearby landmarks and parcel boundaries before attributing a record to this property.
- Publish evidence-led stories. Keep History chronological, connect each entry to the preceding story, and explain causes where the sources establish them. Give images a meaningful caption, date, and source link.
- Before any release that publishes History, run the repository's `history-narrative-review` skill on the full page. If `main` triggers the release, finish the review before you push or merge to `main`.
- Put all culture, residents, trivia, land and building-detail posts in the chronological History view. Use Home, History and About navigation only; do not create separate Culture, Residents or Trivia tabs. Merge overlapping material and give every History post an image.
- Build with `python3 shared/location-history/build_history.py <slug>`. Review all three pages and their links before a release. Keep unpublished documents and working notes in `research/`.
- Give this property its own Cloudflare Pages Direct Upload project and GitHub Actions workflow. Deploy from `main` when its site files or shared build dependencies change. Follow the setup and first-deploy checks in the repository `README.md`.
