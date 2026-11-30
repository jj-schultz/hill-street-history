# Location history archives

- Start a Git-backed property under `sites/<slug>/`. Keep the project instructions at that directory’s root and its research files in `research/`. See `README.md` for the shared builder and Cloudflare setup.
- Give each new property its own Cloudflare Pages Direct Upload project. Use the Woodcrest workflow as the model for GitHub Actions. Deploy automatically from `main` when the property’s build inputs, public assets, shared dependencies, or workflow change.
- Follow the instructions in the selected property's folder. Keep any separate publishing checkouts in the ignored `.local/` directory.
- Publish only the selected property's reviewed static output. Keep working notes and unpublished source material outside that output.
