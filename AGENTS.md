# AGENTS.md - Multi-Agent Operating Instructions

This skill is compatible with **Codex CLI**, **Claude Code**, and **Antigravity**.

## Operating Guidelines
- **Zero Template Leakage & Form Isolation**: Always read domain and email (`sales@pufferbagsoem.com`) dynamically from `templates/site_config.json` / `site/data/site_content.json`. Never hardcode inquiry emails in JS or Python backends, never include phone/WhatsApp fields, and never borrow emails from other client projects.
- **Clean URLs**: Never output `.html` extensions in canonical URLs, sitemaps, or navigation links.
- **Benchmark Target**: Always maintain 100/100 score on `scripts/verify_security_and_benchmark.py`.
- **Image Quality**: Ensure all commercial product images have zero Chinese characters overlaying product details.
- **Credential Hygiene**: Always supply `DEPLOY_HOST`, `DEPLOY_PORT`, `DEPLOY_USER`, `DEPLOY_PASS`, `DEPLOY_PATH`, `API_PORT`, and `CLOUDFLARE_API_TOKEN` via environment variables at runtime; never commit secrets or local home directory paths.
