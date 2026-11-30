"""Build one property's six-page static history site."""

import argparse
import json
import re
import shutil
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory

SHARED = Path(__file__).resolve().parent
PAGES = {
    "index": "Home",
    "history": "History",
    "residents": "Residents",
    "culture": "Culture",
    "trivia": "Trivia",
    "about": "About",
}


def render_page(site, slug, content):
    title = escape(site["title"])
    description = escape(site["description"], quote=True)
    navigation = []
    for page, label in PAGES.items():
        href = "/" if page == "index" else f"/{page}"
        current = ' aria-current="page"' if page == slug else ""
        navigation.append(f'<a href="{href}"{current}>{label}</a>')

    page_title = PAGES.get(slug, "Page not found")
    page_class = ' class="feed-page"' if slug == "history" else ""
    archive_script = '<script src="/archive.js" defer></script>' if slug == "history" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{description}">
  <title>{page_title} · {title}</title>
  <link rel="stylesheet" href="/style.css">
  {archive_script}
</head>
<body id="top"{page_class}>
  <header class="mast">
    <a href="/" class="wordmark">{title}</a>
    <nav class="archive-views" aria-label="Archive views">
      {"".join(navigation)}
    </nav>
  </header>
  <script src="/masthead.js"></script>
  {content}
  <footer><a href="/" class="wordmark">{title}</a></footer>
</body>
</html>
"""


def build_site(site_dir):
    # Copy only public inputs explicitly selected by the site's layout.
    assets = site_dir / "assets"
    output = site_dir / "dist"
    inputs = [site_dir / "site.json", site_dir / "pages", assets, site_dir / "_redirects"]
    inputs.extend(site_dir.glob("pages/*.html"))
    inputs.extend(assets.rglob("*"))
    if site_dir.is_symlink() or output.is_symlink() or any(p.is_symlink() for p in inputs):
        raise ValueError("Site paths must not contain symbolic links.")
    if output.exists() and not output.is_dir():
        raise ValueError(f"Output path is not a directory: {output}")

    site = json.loads((site_dir / "site.json").read_text(encoding="utf-8"))
    if not isinstance(site, dict) or any(
        not isinstance(site.get(key), str) or not site[key].strip()
        for key in ("title", "description")
    ):
        raise ValueError("site.json needs a nonempty title and description.")
    pages = {
        slug: (site_dir / "pages" / f"{slug}.html").read_text(encoding="utf-8").strip()
        for slug in PAGES
    }
    pages["404"] = '<main><header class="page-intro"><h1>Page not found</h1></header></main>'

    with TemporaryDirectory(prefix=".build-", dir=site_dir) as work:
        staging = Path(work) / "dist"
        staging.mkdir()
        for slug, body in pages.items():
            (staging / f"{slug}.html").write_text(render_page(site, slug, body), encoding="utf-8")
        for name in ("style.css", "masthead.js", "archive.js"):
            shutil.copyfile(SHARED / name, staging / name)
        if assets.is_dir():
            shutil.copytree(assets, staging / "assets")
        redirects = site_dir / "_redirects"
        if redirects.is_file():
            shutil.copyfile(redirects, staging / redirects.name)
        if output.exists():
            shutil.rmtree(output)
        staging.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="property directory name under sites/")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
        parser.error("use a lowercase site slug with letters, numbers, and hyphens")
    site_dir = SHARED.parents[1] / "sites" / args.slug
    try:
        build_site(site_dir)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not build {args.slug}: {error}\n")
    print(f"Built {args.slug} at {site_dir / 'dist'}")


if __name__ == "__main__":
    main()
