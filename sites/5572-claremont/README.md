# 5572 Claremont Avenue

An illustrated research archive for the building, land, and people of 5572 Claremont Avenue, Oakland, California.

Live: https://5572-claremont-history.pages.dev/

Edit `pages/`, `site.json`, and approved `assets/`. Keep working evidence in `research/`. Build from the repository root with `python3 shared/location-history/build.py 5572-claremont`. Only `dist/` is published. Run the full History narrative review before every release.

Cloudflare Pages Direct Upload project: `5572-claremont-history`, account `842fb8bd4fed400543ab1e5f1cf5b011`. First reviewed edition was uploaded and verified through the dashboard on December 3, 2026.

`.github/workflows/deploy-5572-claremont.yml` builds and uploads changes from `main`. It uses the `5572-claremont-production` GitHub environment. The environment needs `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN` (account Pages Edit permission). Automated delivery is pending credential setup and a successful Actions verification; do not treat the workflow's existence as proof of deployment.

Until CLI and Actions publishing are configured, use Cloudflare's existing authenticated dashboard session: open the Pages project, create a production deployment, and upload a ZIP of the contents of the reviewed `dist/` directory (no enclosing directory and no research files). Verify the live URL after deployment.

The active Codex heartbeat requests research and publication every 30 minutes. Record actual releases in `research/RESEARCH.md`; scheduler activity alone is not verification.
