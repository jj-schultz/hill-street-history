# 1066 Via Baja

Build from repository root: `python3 shared/location-history/build.py 1066-via-baja`. Publish only `dist/` to `1066-via-baja-history` on Cloudflare Pages. Research evidence stays in `research/`.

Automatic deployment watches the property build inputs on main. It currently reuses the existing main-only `5572-claremont-production` credential environment, whose Pages token covers this Cloudflare account. Concurrency and Cloudflare project are specific to Via Baja.
