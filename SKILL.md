---
name: yixingbags-export-site-master
description: Full-lifecycle B2B women's down puffer totes, quilted workout duffels, 15.6" padded laptop commuter bags & Y2K cloud underarm bags export portal builder, ChatGPT Search Top-10 × Google Trends breakout compiler, MA-DPP Node 100015 registry, and Reddit CRED 2+1 flywheel engine for Dingxing Yixing Luggage & Bags Co., Ltd. (定兴县意兴箱包店 / pufferbagsoem.com).
metadata:
  author: cnproduct
  version: "1.1.0"
  date: "2026-11-28"
  benchmark_score: "100/100"
  espr_ma_dpp_node: "100015"
---

# YIXING BAGS Export Site Master

Full-lifecycle pixel-level B2B export website builder, trending catalog compiler, isolated `/api/inquiry` backend, and global SEO/GEO orchestrator for **Dingxing Yixing Luggage & Bags Co., Ltd.** (`定兴县意兴箱包店`), located in Dingxing within northern China's premier **Baigou luggage & bag industrial belt**.

## Enterprise Identity & Factsheet
- **Legal Entity**: Dingxing Yixing Luggage & Bags Co., Ltd. (定兴县意兴箱包店)
- **Brand Trademark**: YIXING BAGS (意兴箱包)
- **Target Export Domain**: `pufferbagsoem.com`
- **Official Sourcing Desk**: `sales@pufferbagsoem.com` (Zero phone numbers; zero template leakage rule enforced)
- **Departure Seaport**: Tianjin Container Port (FOB Tianjin)
- **Air Freight Gateways**: Beijing Daxing (PKX) / Beijing Capital (PEK)
- **Cluster Advantage**: Direct sourcing in Baigou belt with 61% repeat buyer retention and 100K+ monthly unit capacity
- **Compliance Baseline**: EU REACH Annex XVII, California Proposition 65, AZO-free (Zero unverified ISO/BSCI claims)

## Full 10-Stage Pipeline
1. **Catalog Ingestion & Audit**: Extract 1688 offers, isolate product identifiers, normalize HD product images.
2. **Text OCR & Localization**: Apple Vision OCR text detection + Codex Image Translation (`codex-image-latest edit` model `gpt-image-2.6-sunburst`) for zero-Chinese export photography.
3. **Brand Assets & Favicons**: Dual SVG wordmarks, 9-item multi-resolution PNG/ICO favicon suite, and `site.webmanifest`.
4. **RenWork 21-Module Knowledge Base**: Comprehensive governance from `00_kb_governance` to `20_learning_metrics`.
5. **ChatGPT Search & Google Trends SEO**:
   - High-Intent Title Pattern: `[Trending Product] OEM/ODM | YIXING BAGS` (< 65 chars).
   - Google Trends Breakout Keywords: `puffer tote bag for women`, `quilted tote bag`, `down alternative handbag`, `lightweight gym duffel bag`, `cloud bag`.
   - Exact 145-160 character meta descriptions summarizing materials, MOQ (200 pcs), lead time, and FOB Tianjin.
6. **Clean-URL Architecture**: 100% directory-based routing (`/product/<slug>`, `/category/<slug>`) with zero `.html` in canonicals.
7. **Answer-First BLUF Containers**: Structured H2 questions and direct answers optimized for AI Answer Engines (ChatGPT Search, Perplexity, Gemini).
8. **EU ESPR MA-DPP Passports**: Node 100015 Decentralized Product Passports with material composition and carbon lifecycle metrics.
9. **Isolated Inquiry API & Zero-Template-Leakage Gate**: Honeypot-protected `/api/inquiry` backend (`scripts/server.py`) dynamically loading `sales@pufferbagsoem.com` from config (no hardcoded emails, no phone fields) + pre-flight security scan (`scripts/verify_security_and_benchmark.py`).
10. **Production Deployment & Search Indexing**: Env-driven Paramiko SSH/Nginx deployment (`scripts/deploy_production_sync.py`), IndexNow broadcast (`scripts/run_indexnow_push.py`), and automated Google Search Console (GSC) verification & sitemap submission (`scripts/gsc_submit_sitemaps.js`).

## Quick Start
```bash
# 1. Generate brand assets & favicons
python3 scripts/generate_brand_assets.py

# 2. Compile Clean-URL static portal (dist/)
python3 scripts/build_site.py

# 3. Verify security gate & 100-pt benchmark
python3 scripts/verify_security_and_benchmark.py

# 4. Deploy to production (reads DEPLOY_* from env) & push IndexNow
python3 scripts/deploy_production_sync.py
python3 scripts/run_indexnow_push.py
```
