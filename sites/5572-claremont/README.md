# 5572 Claremont Avenue

An illustrated research archive for the building, land, and people of 5572 Claremont Avenue, Oakland, California.

Live: https://5572-claremont-history.pages.dev/

Edit `pages/`, `site.json`, and approved `assets/`. Keep working evidence in `research/`. Build from the repository root with `python3 shared/location-history/build.py 5572-claremont`. Only `dist/` is published. Run the full History narrative review before every release.

Cloudflare Pages Direct Upload project: `5572-claremont-history`, account `842fb8bd4fed400543ab1e5f1cf5b011`. First reviewed edition was uploaded and verified through the dashboard on December 3, 2026.

`.github/workflows/deploy-5572-claremont.yml` builds and uploads changes from `main`. It uses the `5572-claremont-production` GitHub environment, which permits deployments only from `main`. The environment contains `CLOUDFLARE_ACCOUNT_ID` and the encrypted `CLOUDFLARE_API_TOKEN` secret.

The token grants Cloudflare Pages Edit access to the account and expires December 3, 2027. Cloudflare scopes this permission across the account's Pages projects. The token value stays outside the repository.

The [GitHub Actions deployment](https://github.com/jj-schultz/hill-street-history/actions/runs/47244383501) passed after credential setup on December 3, 2026. Cloudflare production deployment `507d32f2-b55b-4c7c-928a-6559f1ab8939` published commit `a5611e0` with 94 files. The live History page contains 32 illustrated events, including the red-outlined 1878 atlas.

Cloudflare dashboard Direct Upload remains a manual fallback. Both publication methods upload only the reviewed contents of `dist/`, without research files.

The recurring research automation stopped after the user cleared the goal. No recurring research or publication task is active.
