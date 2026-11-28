# AGENTS.md - Multi-Agent Operating Instructions

This skill is compatible with **Codex CLI**, **Claude Code**, and **Antigravity**.

## Operating Guidelines
- **Zero Template Leakage**: Always use `templates/site_config.json` for domain and email (`export@pufferbagsoem.com`). Never hardcode or borrow emails from other client projects.
- **Clean URLs**: Never output `.html` extensions in canonical URLs, sitemaps, or navigation links.
- **Benchmark Target**: Always maintain 100/100 score on `scripts/verify_security_and_benchmark.py`.
- **Image Quality**: Ensure all commercial product images have zero Chinese characters overlaying product details.
