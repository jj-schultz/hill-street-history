# 5572 Claremont Avenue history

## Scope
- Research 5572 Claremont Avenue, Oakland, California: the present house, earlier buildings on the parcel, the land, and historically documented people connected to it. No historical cutoff has been requested.
- Use the shared location-history starter and existing Hill Street visual design. Source pages are in `pages/`; reviewed public assets in `assets/`; working evidence and leads in `research/`.
- Keep parcel evidence distinct from neighborhood context. Start with APN 14-1258-57 (014-1258-057-00); corroborate it with official mapping before treating boundaries or older lot references as settled.
- Publish supported claims with nearby citations. Attribute later real estate listings when they supply a construction date. Keep unresolved leads, conflicting records, and unsuccessful searches in research notes.
- Cover historical residents from dated records. Do not infer occupancy from ownership or a directory entry alone, or identify present-day private residents from people-search aggregators.
- Every History post must contain a meaningful dated and attributed image. Prefer primary records, historical maps, and photographs. Never use generated imagery as historical evidence.
- Before each publication, run `.agents/skills/history-narrative-review/SKILL.md` across the full History page; verify chronology, captions, sources, and stable anchors. Review all six built pages.

## Publishing
- Build from the repository root: `python3 shared/location-history/build.py 5572-claremont`.
- Publish only `sites/5572-claremont/dist/` to the dedicated Cloudflare Pages Direct Upload project `5572-claremont-history`.
- Keep research material outside the published output. Preserve unrelated local changes.
- The user requests a Cloudflare website update at least once every 30 minutes while research is active. Record each verified release in `research/RESEARCH.md`; publish new reviewed findings as available. Keep progress statements truthful and dated.
