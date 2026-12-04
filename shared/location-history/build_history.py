"""Build a property with Home, History and About views.

The original entry point keeps its six-page layout for existing properties.
New properties use this entry point to keep all stories in one History feed.
"""

import build as builder


def main():
    # The renderer and input reader share this page catalog. Select the unified
    # catalog in this process without changing the legacy entry point's defaults.
    builder.PAGES = {
        slug: builder.PAGES[slug] for slug in ("index", "history", "about")
    }
    builder.__doc__ = __doc__
    builder.main()


if __name__ == "__main__":
    main()
