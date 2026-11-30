# Woodcrest Drive history

The property archive covers 7259 Woodcrest Drive in the Town of Crescent, Wisconsin, through December 31, 1979.

- `content/woodcrest.json` holds the history entries, source links, and captions.
- `public/` holds the six built pages and their assets. The build uses the shared stylesheet and navigation scripts in `../../shared/location-history/`.
- `research/RESEARCH.md` holds the working evidence and open leads. `AGENTS.md` sets the editorial scope.

Run `python3 sites/woodcrest/build.py` from the repository root after editing the page source. Keep every History entry in `history_order` exactly once and in reading order. Preserve dates, captions, evidence qualifications, and bookmarks.

## Publishing

Cloudflare Pages serves [woodcrest-drive-history.pages.dev](https://woodcrest-drive-history.pages.dev/). Use Direct Upload with the reviewed contents of `sites/woodcrest/public/`.

ChatGPT Sites serves [woodcrest-drive-history.luxemuffin2.chatgpt.site](https://woodcrest-drive-history.luxemuffin2.chatgpt.site/). The separate Sites publishing checkout was preserved locally at `.local/woodcrest-history-site/`. It retains the hosting manifest and the original source history. For a ChatGPT Sites release, synchronize the reviewed public files into that checkout’s `dist/` and publish through the existing Sites project. Use this property directory for future content edits.
