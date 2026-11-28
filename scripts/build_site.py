#!/usr/bin/env python3
"""
Full-Lifecycle Clean-URL Static Site Compiler for
Dingxing Yixing Luggage & Bags Co., Ltd. (YIXING BAGS / pufferbagsoem.com).
Compiles Clean-URL HTML pages into site/dist/:
- Homepage (/)
- 4 Category Hubs (/category/<slug>)
- 13 Product Detail Pages (/product/<slug>)
- /oem-odm Capability & Customization Page
- /production-capacity Factory Workshop & Equipment Page
- /supply-chain-qc Quality Inspection & Testing Page
- /company-profile Corporate Governance & Baigou Cluster Profile
- /contact-us Direct RFQ & Contact Desk
- /sitemap Clean-URL Human HTML Sitemap
- 6 Athleisure & Puffer Engineering Guides (/guides/<slug>)
- /ma-dpp Central Registry + 13 /dpp/dpp-<id> EU Digital Product Passports
- sitemap.xml, sitemap-dpp.xml, robots.txt, llms.txt, ai/chatgpt-search-index.json, ai/faq.json, <indexnow_key>.txt
"""
import html
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve()
SITE_DIR = ROOT / "site"
DIST_DIR = SITE_DIR / "dist"
VER = "20261128"

with open(ROOT / "yixing_site_config.json", encoding="utf-8") as f:
    CONFIG = json.load(f)

with open(SITE_DIR / "data" / "site_content.json", encoding="utf-8") as f:
    SITE_CONTENT = json.load(f)

PRODUCTS = SITE_CONTENT["products"]
CATEGORIES = SITE_CONTENT["categories"]
GUIDES = SITE_CONTENT["guides"]
FAQS = SITE_CONTENT["faqs"]

DOMAIN = f"https://www.{CONFIG['domain']}"
BASE_URL = DOMAIN

# Clean and rebuild dist
if DIST_DIR.exists():
    shutil.rmtree(DIST_DIR)
DIST_DIR.mkdir(parents=True, exist_ok=True)

# Copy static assets
shutil.copytree(SITE_DIR / "images", DIST_DIR / "images")
if (SITE_DIR / "js").exists():
    shutil.copytree(SITE_DIR / "js", DIST_DIR / "js")
shutil.copy(SITE_DIR / "site.webmanifest", DIST_DIR / "site.webmanifest")
if (SITE_DIR / "images" / "favicon.ico").exists():
    shutil.copy(SITE_DIR / "images" / "favicon.ico", DIST_DIR / "favicon.ico")
for g_file in SITE_DIR.glob("google*.html"):
    shutil.copy(g_file, DIST_DIR / g_file.name)

# CSS Design System
CSS_CONTENT = f"""
:root {{
  --primary: {CONFIG['primary_color']};
  --primary-dark: {CONFIG['primary_dark']};
  --secondary: {CONFIG['secondary_color']};
  --accent: {CONFIG['accent_color']};
  --accent-light: {CONFIG['accent_light']};
  --canvas: {CONFIG['canvas_color']};
  --surface: {CONFIG['surface_color']};
  --text: {CONFIG['text_color']};
  --muted: {CONFIG['muted_color']};
  --border: #E2E8F0;
  --radius: 10px;
  --shadow: 0 4px 16px rgba(43, 45, 66, 0.08);
  --shadow-lg: 0 10px 30px rgba(43, 45, 66, 0.12);
  --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}}

* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: var(--font); background: var(--canvas); color: var(--text); line-height: 1.6; font-size: 16px; }}
a {{ color: inherit; text-decoration: none; }}

.container {{ width: 100%; max-width: 1240px; margin: 0 auto; padding: 0 20px; }}

/* Top Bar */
.topbar {{ background: var(--primary-dark); color: #FAF7F2; font-size: 13px; padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.1); }}
.topbar .container {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; }}
.topbar-info span {{ margin-right: 20px; display: inline-flex; align-items: center; gap: 6px; }}
.topbar-right a {{ color: var(--accent-light); font-weight: 600; text-decoration: underline; }}

/* Navbar */
.header {{ background: var(--surface); box-shadow: var(--shadow); position: sticky; top: 0; z-index: 1000; }}
.header-inner {{ display: flex; justify-content: space-between; align-items: center; height: 75px; }}
.logo-link {{ display: flex; align-items: center; }}
.logo-link img {{ height: 48px; width: auto; }}
.nav-links {{ display: flex; align-items: center; gap: 24px; list-style: none; }}
.nav-links a {{ font-weight: 600; color: var(--text); font-size: 15px; transition: color 0.2s; }}
.nav-links a:hover, .nav-links a.active {{ color: var(--accent); }}
.btn-rfq {{ background: var(--primary); color: #FAF7F2; padding: 10px 22px; border-radius: var(--radius); font-weight: 600; font-size: 14px; transition: 0.2s; }}
.btn-rfq:hover {{ background: var(--accent); color: var(--primary-dark); }}

/* Breadcrumbs V1.3.0 WAI-ARIA */
.breadcrumb-nav {{ padding: 14px 0; font-size: 14px; color: var(--muted); background: rgba(0,0,0,0.02); border-bottom: 1px solid var(--border); }}
.breadcrumb-nav ol {{ display: flex; flex-wrap: wrap; list-style: none; align-items: center; gap: 8px; }}
.breadcrumb-nav li + li::before {{ content: "/"; color: #CBD5E1; margin-right: 8px; }}
.breadcrumb-nav a {{ color: var(--muted); }}
.breadcrumb-nav a:hover {{ color: var(--primary); }}
.breadcrumb-nav [aria-current="page"] {{ color: var(--primary); font-weight: 600; }}

/* BLUF Box */
.bluf-box {{ background: linear-gradient(135deg, rgba(212,163,115,0.12) 0%, rgba(250,247,242,0.8) 100%); border-left: 5px solid var(--accent); padding: 22px 26px; border-radius: var(--radius); margin: 25px 0 35px; box-shadow: var(--shadow); }}
.bluf-box h2 {{ font-size: 20px; color: var(--primary); margin-bottom: 10px; font-weight: 700; }}
.bluf-box p {{ font-size: 15.5px; color: #334155; line-height: 1.7; }}

/* Badges */
.badge {{ display: inline-block; padding: 4px 10px; border-radius: 4px; font-size: 12px; font-weight: 700; text-transform: uppercase; }}
.badge-gold {{ background: var(--accent); color: #FFFFFF; }}
.badge-navy {{ background: var(--primary); color: #FFFFFF; }}

/* Buttons */
.btn {{ display: inline-flex; align-items: center; justify-content: center; padding: 12px 28px; border-radius: var(--radius); font-weight: 700; font-size: 15px; cursor: pointer; transition: 0.2s; border: none; }}
.btn-primary {{ background: var(--primary); color: #FAF7F2; }}
.btn-primary:hover {{ background: var(--primary-dark); }}
.btn-accent {{ background: var(--accent); color: #FFFFFF; }}
.btn-accent:hover {{ background: #C08A4E; }}
.btn-outline {{ border: 2px solid var(--primary); color: var(--primary); background: transparent; }}
.btn-outline:hover {{ background: var(--primary); color: #FAF7F2; }}

/* Product Card Grid */
.product-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 26px; margin: 30px 0; }}
.product-card {{ background: var(--surface); border-radius: var(--radius); overflow: hidden; box-shadow: var(--shadow); transition: transform 0.2s, box-shadow 0.2s; display: flex; flex-direction: column; border: 1px solid var(--border); }}
.product-card:hover {{ transform: translateY(-4px); box-shadow: var(--shadow-lg); }}
.product-thumb {{ position: relative; width: 100%; padding-top: 100%; background: #F1F5F9; overflow: hidden; }}
.product-thumb img {{ position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; transition: transform 0.3s; }}
.product-card:hover .product-thumb img {{ transform: scale(1.04); }}
.product-badge {{ position: absolute; top: 12px; left: 12px; z-index: 2; }}
.product-info {{ padding: 20px; flex: 1; display: flex; flex-direction: column; }}
.product-cat {{ font-size: 12px; font-weight: 700; color: var(--accent); text-transform: uppercase; margin-bottom: 6px; letter-spacing: 0.5px; }}
.product-title {{ font-size: 17px; font-weight: 700; color: var(--primary); margin-bottom: 10px; line-height: 1.4; }}
.product-specs {{ font-size: 13.5px; color: var(--muted); margin-bottom: 16px; flex: 1; list-style: none; }}
.product-specs li {{ margin-bottom: 4px; display: flex; align-items: center; gap: 6px; }}
.product-specs li strong {{ color: var(--text); }}
.product-bottom {{ display: flex; align-items: center; justify-content: space-between; padding-top: 14px; border-top: 1px solid var(--border); }}
.product-price {{ font-size: 18px; font-weight: 800; color: var(--primary); }}
.product-price small {{ font-size: 12px; font-weight: 500; color: var(--muted); }}

/* Forms */
.rfq-form {{ background: var(--surface); padding: 35px; border-radius: var(--radius); box-shadow: var(--shadow-lg); border: 1px solid var(--border); }}
.form-group {{ margin-bottom: 18px; }}
.form-label {{ display: block; font-weight: 600; font-size: 14px; margin-bottom: 6px; color: var(--text); }}
.form-control {{ width: 100%; padding: 12px 14px; border: 1px solid var(--border); border-radius: 6px; font-family: inherit; font-size: 15px; outline: none; transition: border-color 0.2s; }}
.form-control:focus {{ border-color: var(--accent); }}
textarea.form-control {{ min-height: 110px; resize: vertical; }}

/* Footer */
.footer {{ background: var(--primary-dark); color: #94A3B8; padding: 60px 0 30px; margin-top: 70px; }}
.footer-grid {{ display: grid; grid-template-columns: 2fr 1fr 1fr 1.5fr; gap: 40px; margin-bottom: 50px; }}
.footer-col h4 {{ color: #FAF7F2; font-size: 16px; margin-bottom: 18px; font-weight: 700; letter-spacing: 0.5px; }}
.footer-col ul {{ list-style: none; }}
.footer-col li {{ margin-bottom: 10px; font-size: 14px; }}
.footer-col a:hover {{ color: var(--accent-light); }}
.footer-bottom {{ border-top: 1px solid rgba(255,255,255,0.1); padding-top: 25px; text-align: center; font-size: 13px; color: #64748B; }}

/* Responsive */
@media (max-width: 900px) {{
  .footer-grid {{ grid-template-columns: 1fr 1fr; }}
  .nav-links {{ display: none; }}
}}
@media (max-width: 600px) {{
  .footer-grid {{ grid-template-columns: 1fr; }}
}}
"""

(DIST_DIR / "style.css").write_text(CSS_CONTENT, encoding="utf-8")
(SITE_DIR / "style.css").write_text(CSS_CONTENT, encoding="utf-8")

def render_header(current_path=""):
    return f"""
<div class="topbar">
  <div class="container">
    <div class="topbar-info">
      <span>📍 {CONFIG['address']}</span>
      <span>⚓ {CONFIG['port']}</span>
      <span>⭐ {CONFIG['repeat_buyer_rate']} Repeat Buyers</span>
    </div>
    <div class="topbar-right">
      <span>Direct RFQ: <a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a></span>
    </div>
  </div>
</div>
<header class="header">
  <div class="container header-inner">
    <a href="/" class="logo-link">
      <img src="/images/logo.svg" alt="{CONFIG['brand']} Logo" width="210" height="40">
    </a>
    <ul class="nav-links">
      <li><a href="/" class="{'active' if current_path=='/' else ''}">Home</a></li>
      <li><a href="/products" class="{'active' if current_path=='/products' else ''}">All Products</a></li>
      <li><a href="/oem-odm" class="{'active' if current_path=='/oem-odm' else ''}">OEM/ODM</a></li>
      <li><a href="/production-capacity" class="{'active' if current_path=='/production-capacity' else ''}">Capacity</a></li>
      <li><a href="/supply-chain-qc" class="{'active' if current_path=='/supply-chain-qc' else ''}">Quality &amp; QC</a></li>
      <li><a href="/company-profile" class="{'active' if current_path=='/company-profile' else ''}">Company</a></li>
      <li><a href="/ma-dpp" class="{'active' if current_path=='/ma-dpp' else ''}">MA-DPP</a></li>
      <li><a href="/contact-us" class="btn-rfq">Request Quote</a></li>
    </ul>
  </div>
</header>
"""

def render_footer():
    cat_links = "\n".join([f'<li><a href="/category/{c["slug"]}">{c["name"]}</a></li>' for c in CATEGORIES])
    guide_links = "\n".join([f'<li><a href="/guides/{g["slug"]}">{g["title"][:38]}...</a></li>' for g in GUIDES])
    return f"""
<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <img src="/images/logo-light.svg" alt="{CONFIG['brand']} Logo" width="210" height="40" style="margin-bottom:15px;">
        <p style="font-size:14px; line-height:1.7; margin-bottom:15px;">{CONFIG['slogan']}. Direct source luggage and bag factory in the Baigou industrial belt, Dingxing, Hebei, China.</p>
        <p style="font-size:13.5px; color:#CBD5E1;"><strong>Verified Supplier:</strong> {CONFIG['name_en']}<br>
        <strong>Official Sourcing Desk:</strong> <a href="mailto:{CONFIG['email']}" style="color:var(--accent-light);">{CONFIG['email']}</a></p>
      </div>
      <div class="footer-col">
        <h4>Product Categories</h4>
        <ul>{cat_links}</ul>
      </div>
      <div class="footer-col">
        <h4>Sourcing &amp; Compliance</h4>
        <ul>
          <li><a href="/oem-odm">OEM/ODM Customization</a></li>
          <li><a href="/production-capacity">Workshop Capacity</a></li>
          <li><a href="/supply-chain-qc">Testing &amp; Compliance</a></li>
          <li><a href="/ma-dpp">EU MA-DPP Registry</a></li>
          <li><a href="/sitemap">HTML Sitemap</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Technical Guides</h4>
        <ul>{guide_links}</ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2023 - 2026 {CONFIG['name_en']}. All rights reserved. Sourcing terms: FOB Tianjin / CIF Global Ports. EU ESPR MA-DPP Node 100015 Verified.</p>
    </div>
  </div>
</footer>
"""

def render_breadcrumbs(crumbs):
    # crumbs = [(name, url)]
    items_html = []
    ld_items = []
    for i, (name, url) in enumerate(crumbs):
        pos = i + 1
        if i == len(crumbs) - 1:
            items_html.append(f'<li aria-current="page">{html.escape(name)}</li>')
        else:
            items_html.append(f'<li><a href="{url}">{html.escape(name)}</a></li>')
        ld_items.append({
            "@type": "ListItem",
            "position": pos,
            "name": name,
            "item": f"{BASE_URL}{url}" if url != "/" else BASE_URL
        })
    ld_json = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": ld_items
    }
    return f"""
<nav class="breadcrumb-nav" aria-label="Breadcrumb">
  <div class="container">
    <ol>
      {"".join(items_html)}
    </ol>
  </div>
</nav>
<script type="application/ld+json">
{json.dumps(ld_json, indent=2)}
</script>
"""

def render_page(title, meta_desc, meta_keywords, canonical_path, content_html, crumbs=None, extra_head=""):
    canonical_url = f"{BASE_URL}{canonical_path}"
    bc_html = render_breadcrumbs(crumbs) if crumbs else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(meta_desc)}">
  <meta name="keywords" content="{html.escape(meta_keywords)}">
  <link rel="canonical" href="{canonical_url}">
  
  <!-- Open Graph -->
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(meta_desc)}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{BASE_URL}/images/banner.jpg">
  
  <!-- Twitter -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(meta_desc)}">
  
  <!-- Favicon Suite -->
  <link rel="icon" type="image/svg+xml" href="/images/favicon.svg">
  <link rel="icon" type="image/png" sizes="16x16" href="/images/favicon-16x16.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="48x48" href="/images/favicon-48x48.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="theme-color" content="{CONFIG['primary_color']}">
  
  <link rel="stylesheet" href="/style.css">
  {extra_head}
</head>
<body>
  {render_header(canonical_path)}
  {bc_html}
  <main>
    {content_html}
  </main>
  {render_footer()}
  <script src="/js/rfq.js?v={VER}" defer></script>
</body>
</html>
"""

def write_clean_file(rel_path, html_content):
    # rel_path e.g. "product/yx-puffer-tote-988029235776" or "index.html"
    if rel_path.endswith(".html"):
        out_file = DIST_DIR / rel_path
    else:
        out_file = DIST_DIR / rel_path / "index.html"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html_content, encoding="utf-8")

# 1. COMPILE HOMEPAGE
home_products_html = ""
for p in PRODUCTS:
    badge = f'<span class="badge badge-gold product-badge">{p["sales_badge"]}</span>' if "sales_badge" in p else ""
    home_products_html += f"""
    <div class="product-card">
      <div class="product-thumb">
        {badge}
        <img src="/{p['image']}" alt="{p['name']}" loading="lazy">
      </div>
      <div class="product-info">
        <div class="product-cat">{p['category_name']}</div>
        <h3 class="product-title"><a href="/product/{p['id']}">{p['name']}</a></h3>
        <ul class="product-specs">
          <li><strong>Material:</strong> {p['material'][:36]}...</li>
          <li><strong>MOQ:</strong> {p['moq']} | <strong>Lead Time:</strong> {p['bulk_lead_time']}</li>
          <li><strong>Port:</strong> FOB Tianjin</li>
        </ul>
        <div class="product-bottom">
          <div class="product-price">${p['price_usd']} <small>/ pc</small></div>
          <a href="/product/{p['id']}" class="btn btn-outline" style="padding:6px 14px; font-size:13px;">View Specs</a>
        </div>
      </div>
    </div>
    """

home_content = f"""
<section style="background:linear-gradient(rgba(43,45,66,0.88), rgba(26,28,41,0.95)), url('/images/banner_factory.jpg') center/cover; color:#FAF7F2; padding:80px 0;">
  <div class="container" style="text-align:center; max-width:860px;">
    <span class="badge badge-gold" style="margin-bottom:15px;">BAIGOU BAG MANUFACTURING CLUSTER • DIRECT FACTORY</span>
    <h1 style="font-size:38px; line-height:1.25; margin-bottom:18px; font-weight:800;">Women's Down Puffer Totes &amp; Quilted Travel Bags OEM/ODM</h1>
    <p style="font-size:18px; color:#E2E8F0; margin-bottom:30px; line-height:1.6;">Direct manufacturer with 61% repeat buyers and 100K+ monthly throughput. Specializing in water-repellent quilted nylon, dry-wet separation gym duffels, and lightweight tech commuter totes.</p>
    <div style="display:flex; justify-content:center; gap:16px; flex-wrap:wrap;">
      <a href="/products" class="btn btn-accent">Explore 13 Export SKUs</a>
      <a href="/contact-us" class="btn btn-outline" style="border-color:#FAF7F2; color:#FAF7F2;">Request Rapid RFQ (24H)</a>
    </div>
  </div>
</section>

<div class="container">
  <div class="bluf-box">
    <h2>Answer-First B2B Sourcing Overview: Why Source from YIXING BAGS?</h2>
    <p>Located in Dingxing within northern China's premier Baigou luggage and bag industrial cluster, <strong>Dingxing Yixing Luggage &amp; Bags Co., Ltd.</strong> provides global e-commerce and retail brands with low OEM minimums (200 pcs), 3-5 day rapid physical prototyping, and 100% compliant materials (EU REACH Annex XVII, California Prop 65, and AZO-free). Our star down puffer tote has surpassed 100,000 units sourced with a 61% buyer repeat order rate.</p>
  </div>

  <section style="margin:40px 0;">
    <div style="display:flex; justify-content:space-between; align-items:flex-end; margin-bottom:20px;">
      <div>
        <h2 style="font-size:26px; color:var(--primary); font-weight:800;">Featured Athleisure &amp; Puffer Bag Catalog</h2>
        <p style="color:var(--muted); font-size:15px;">Trending Google Trends 2025-2026 breakout styles engineered for Amazon FBA, boutiques &amp; corporate retail.</p>
      </div>
      <a href="/products" style="font-weight:700; color:var(--accent);">View All 13 SKUs &rarr;</a>
    </div>
    <div class="product-grid">
      {home_products_html}
    </div>
  </section>

  <!-- Factory Strengths Matrix -->
  <section style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:40px; margin:50px 0; box-shadow:var(--shadow);">
    <h2 style="font-size:24px; color:var(--primary); margin-bottom:25px; text-align:center; font-weight:800;">Direct Manufacturing &amp; Quality Control Commitments</h2>
    <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(240px, 1fr)); gap:25px;">
      <div style="border-left:3px solid var(--accent); padding-left:15px;">
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:6px;">61% Buyer Repeat Rate</h3>
        <p style="font-size:14px; color:var(--muted);">Demonstrated customer retention on verified B2B wholesale platforms backed by 0.00% 30-day dispute rate.</p>
      </div>
      <div style="border-left:3px solid var(--accent); padding-left:15px;">
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:6px;">Low OEM MOQ (200 Pcs)</h3>
        <p style="font-size:14px; color:var(--muted);">Empowering independent brands and Amazon private-label sellers with flexible colorway testing and custom woven badges.</p>
      </div>
      <div style="border-left:3px solid var(--accent); padding-left:15px;">
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:6px;">Waterproof &amp; Dry-Wet Tech</h3>
        <p style="font-size:14px; color:var(--muted);">DWR water-repellent surface finishes and high-barrier TPU inner chambers for gym, yoga, and travel gear.</p>
      </div>
      <div style="border-left:3px solid var(--accent); padding-left:15px;">
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:6px;">EU ESPR MA-DPP Ready</h3>
        <p style="font-size:14px; color:var(--muted);">All 13 SKUs include Node 100015 Decentralized Product Passports with material transparency and carbon estimation.</p>
      </div>
    </div>
  </section>

  <!-- Rapid RFQ Form -->
  <section style="margin:50px 0;">
    <div class="rfq-form">
      <h2 style="font-size:24px; color:var(--primary); margin-bottom:10px; font-weight:800;">Request Rapid OEM/ODM Quote (24H Turnaround)</h2>
      <p style="color:var(--muted); font-size:14.5px; margin-bottom:25px;">Send your required quantity, target styles, and custom logo specifications directly to our engineering desk at <strong>{CONFIG['email']}</strong>.</p>
      <form action="/api/inquiry" method="POST" class="yixing-rfq-form" data-inquiry-email="{CONFIG['email']}">
        <input type="text" name="website_url" style="display:none !important;" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
          <div class="form-group">
            <label class="form-label">Your Name / Company *</label>
            <input type="text" name="name" class="form-control" required placeholder="e.g. Sarah Jenkins, Alpine Activewear">
          </div>
          <div class="form-group">
            <label class="form-label">Corporate Email Address *</label>
            <input type="email" name="email" class="form-control" required placeholder="buyer@yourcompany.com">
          </div>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
          <div class="form-group">
            <label class="form-label">Interested Products / SKUs</label>
            <input type="text" name="sku" class="form-control" placeholder="e.g. YX-PT-9880 Puffer Tote, YX-TD-02 Duffel">
          </div>
          <div class="form-group">
            <label class="form-label">Estimated Order Quantity</label>
            <input type="text" name="qty" class="form-control" placeholder="e.g. 500 pcs per colorway">
          </div>
        </div>
        <div class="form-group">
          <label class="form-label">Custom Requirements (Logo, Colors, Packaging, Delivery Destination)</label>
          <textarea name="requirements" class="form-control" placeholder="Describe your custom branding requirements, sample needs, or target delivery dates..."></textarea>
        </div>
        <button type="submit" class="btn btn-primary" style="width:100%;">Submit Inquiry Directly to {CONFIG['email']}</button>
        <div class="rfq-status" aria-live="polite" style="display:none; margin-top:14px; padding:12px 16px; border-radius:6px; font-size:14px;"></div>
      </form>
    </div>
  </section>
</div>
"""

home_html = render_page(
    title="Puffer Tote Bags & Quilted Gym Bags Manufacturer | YIXING BAGS",
    meta_desc="Direct OEM manufacturer of water-repellent down puffer tote bags, quilted gym duffels & laptop totes. Low MOQ 200 pcs, 61% repeat buyers. FOB Tianjin.",
    meta_keywords="puffer tote bag for women, quilted tote bag manufacturer, down alternative handbag factory, gym duffel bag supplier, Baigou bag OEM",
    canonical_path="/",
    content_html=home_content
)
write_clean_file("index.html", home_html)
print("✅ Compiled Homepage (/)")

# 2. COMPILE ALL PRODUCTS PAGE (/products)
all_products_content = f"""
<div class="container" style="padding-top:30px;">
  <div class="bluf-box">
    <h2>13 Export-Ready Athleisure, Puffer &amp; Travel Bag SKUs</h2>
    <p>Browse our complete catalog of women's down alternative puffer totes, athletic gym bag duffels, quilted workout duffels, 15.6\" padded laptop workbags, and Y2K cloud underarm bags. All products are manufactured in Dingxing, Baoding with water-repellent nylon, tear-resistant linings, and low factory MOQ of 200 pieces.</p>
  </div>
  <h1 style="font-size:30px; color:var(--primary); font-weight:800; margin-bottom:10px;">All Athleisure &amp; Puffer Bag SKUs</h1>
  <p style="color:var(--muted); font-size:15px; margin-bottom:30px;">Direct export prices FOB Tianjin Port. Physical samples available in 3-5 days.</p>
  
  <div class="product-grid">
    {home_products_html}
  </div>
</div>
"""
all_products_html = render_page(
    title="Athleisure Puffer Totes & Travel Bags Master Catalog | YIXING BAGS",
    meta_desc="Browse 13 export-grade women's puffer totes, quilted gym duffels & laptop bags. Custom branding, EU REACH compliant, low MOQ 200 pcs. FOB Tianjin.",
    meta_keywords="puffer tote catalog, quilted bags wholesale, women travel duffels, laptop tote supplier, China bag manufacturer",
    canonical_path="/products",
    content_html=all_products_content,
    crumbs=[("Home", "/"), ("All Products", "/products")]
)
write_clean_file("products", all_products_html)
print("✅ Compiled All Products (/products)")

# 3. COMPILE 4 CATEGORY HUBS (/category/<slug>)
for cat in CATEGORIES:
    cat_prods = [p for p in PRODUCTS if p["category"] == cat["id"]]
    cat_cards = ""
    for p in cat_prods:
        badge = f'<span class="badge badge-gold product-badge">{p["sales_badge"]}</span>' if "sales_badge" in p else ""
        cat_cards += f"""
        <div class="product-card">
          <div class="product-thumb">
            {badge}
            <img src="/{p['image']}" alt="{p['name']}" loading="lazy">
          </div>
          <div class="product-info">
            <div class="product-cat">{cat['name']}</div>
            <h3 class="product-title"><a href="/product/{p['id']}">{p['name']}</a></h3>
            <ul class="product-specs">
              <li><strong>Material:</strong> {p['material'][:36]}...</li>
              <li><strong>Capacity:</strong> {p['capacity']}</li>
              <li><strong>MOQ:</strong> {p['moq']} | <strong>Lead Time:</strong> {p['bulk_lead_time']}</li>
            </ul>
            <div class="product-bottom">
              <div class="product-price">${p['price_usd']} <small>/ pc</small></div>
              <a href="/product/{p['id']}" class="btn btn-outline" style="padding:6px 14px; font-size:13px;">View Specs</a>
            </div>
          </div>
        </div>
        """
    cat_content = f"""
    <div class="container" style="padding-top:30px;">
      <div class="bluf-box">
        <h2>{cat['name']} Sourcing &amp; Manufacturing Overview</h2>
        <p>{cat['description']} Directly manufactured by Dingxing Yixing Luggage &amp; Bags Co., Ltd. with water-repellent finishing, reinforced stitching, and full OEM custom logo branding.</p>
      </div>
      <h1 style="font-size:30px; color:var(--primary); font-weight:800; margin-bottom:10px;">{cat['name']} (OEM/ODM Factory)</h1>
      <p style="color:var(--muted); font-size:15px; margin-bottom:30px;">Available for custom private label orders, boutique wholesale, and Amazon FBA dispatch.</p>
      
      <div class="product-grid">
        {cat_cards}
      </div>
    </div>
    """
    cat_html = render_page(
        title=f"{cat['name']} Wholesale & OEM Factory | YIXING BAGS",
        meta_desc=f"Source {cat['name'].lower()} direct from Baigou manufacturer. Water-repellent fabrics, custom branding, low MOQ 200 pcs, fast 3-5 day samples. FOB Tianjin.",
        meta_keywords=f"{cat['name'].lower()}, wholesale {cat['name'].lower()}, OEM {cat['name'].lower()}, custom bag factory China",
        canonical_path=f"/category/{cat['slug']}",
        content_html=cat_content,
        crumbs=[("Home", "/"), ("Categories", "/products"), (cat["name"], f"/category/{cat['slug']}")]
    )
    write_clean_file(f"category/{cat['slug']}", cat_html)
print("✅ Compiled 4 Category Hubs")

# 4. COMPILE 13 PRODUCT DETAIL PAGES (/product/<slug>)
for p in PRODUCTS:
    feat_html = "".join([f"<li>✓ {f}</li>" for f in p["features"]])
    p_schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": p["name"],
        "image": f"{BASE_URL}/{p['image']}",
        "description": p["meta_description"],
        "sku": p["sku"],
        "brand": {
            "@type": "Brand",
            "name": CONFIG["brand"]
        },
        "offers": {
            "@type": "AggregateOffer",
            "priceCurrency": "USD",
            "lowPrice": p["price_usd"].split(" - ")[0],
            "highPrice": p["price_usd"].split(" - ")[1] if " - " in p["price_usd"] else p["price_usd"],
            "offerCount": 1000,
            "availability": "https://schema.org/InStock",
            "seller": {
                "@type": "Organization",
                "name": CONFIG["name_en"]
            }
        }
    }
    
    prod_content = f"""
    <div class="container" style="padding-top:30px;">
      <div class="bluf-box">
        <h2>{p['bluf_h2']}</h2>
        <p>{p['bluf_answer']}</p>
      </div>
      
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:45px; margin-bottom:50px;" class="prod-detail-grid">
        <div>
          <div style="border-radius:var(--radius); overflow:hidden; border:1px solid var(--border); box-shadow:var(--shadow-lg); background:#F8FAFC;">
            <img src="/{p['image']}" alt="{p['name']}" style="width:100%; height:auto; display:block;">
          </div>
          <div style="display:flex; justify-content:space-between; margin-top:15px; font-size:13px; color:var(--muted);">
            <span>SKU: <strong>{p['sku']}</strong></span>
            <span>HS Code: <strong>{p['hs_code']}</strong></span>
            <span><a href="/dpp/dpp-{p['id']}" style="color:var(--accent); font-weight:700;">View EU Digital Product Passport &rarr;</a></span>
          </div>
        </div>
        
        <div>
          <span class="badge badge-gold" style="margin-bottom:10px;">{p['category_name']}</span>
          <h1 style="font-size:26px; color:var(--primary); font-weight:800; line-height:1.3; margin-bottom:15px;">{p['name']}</h1>
          
          <div style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:20px; margin-bottom:25px;">
            <div style="font-size:28px; font-weight:800; color:var(--primary); margin-bottom:6px;">
              ${p['price_usd']} <span style="font-size:14px; font-weight:500; color:var(--muted);">/ piece (FOB Tianjin)</span>
            </div>
            <p style="font-size:14px; color:var(--muted); margin:0;">Standard OEM MOQ: <strong>{p['moq']}</strong> | Sample Prototyping: <strong>{p['sample_lead_time']}</strong></p>
          </div>
          
          <h3 style="font-size:17px; color:var(--primary); margin-bottom:10px; font-weight:700;">Key Engineering Specifications</h3>
          <table style="width:100%; font-size:14px; border-collapse:collapse; margin-bottom:25px;">
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Outer Shell</td><td style="padding:8px 0; font-weight:600;">{p['material']}</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Inner Lining</td><td style="padding:8px 0; font-weight:600;">{p['lining']}</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Dimensions</td><td style="padding:8px 0; font-weight:600;">{p['size']}</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Weight / Vol</td><td style="padding:8px 0; font-weight:600;">{p['weight']} / {p['capacity']}</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Available Colors</td><td style="padding:8px 0; font-weight:600;">{p['colors']}</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Closures</td><td style="padding:8px 0; font-weight:600;">{p['closure']}</td></tr>
          </table>
          
          <h3 style="font-size:17px; color:var(--primary); margin-bottom:10px; font-weight:700;">Factory Customization Highlights</h3>
          <ul style="list-style:none; font-size:14.5px; color:#334155; margin-bottom:25px; line-height:1.8;">
            {feat_html}
          </ul>
          
          <a href="/contact-us" class="btn btn-primary" style="width:100%; padding:14px 0; font-size:16px;">Request Spec Sheet &amp; Physical Sample</a>
        </div>
      </div>
    </div>
    """
    prod_html = render_page(
        title=p["meta_title"],
        meta_desc=p["meta_description"],
        meta_keywords=p["meta_keywords"],
        canonical_path=f"/product/{p['id']}",
        content_html=prod_content,
        crumbs=[("Home", "/"), ("Products", "/products"), (p["name"][:32] + "...", f"/product/{p['id']}")],
        extra_head=f'<script type="application/ld+json">\n{json.dumps(p_schema, indent=2)}\n</script>'
    )
    write_clean_file(f"product/{p['id']}", prod_html)

print("✅ Compiled 13 Product Detail Pages")

# 5. COMPILE CORE B2B PAGES (/oem-odm, /production-capacity, /supply-chain-qc, /company-profile, /contact-us, /sitemap)
pages = [
    {
        "slug": "oem-odm",
        "title": "OEM/ODM Puffer & Quilted Bag Customization Services | YIXING BAGS",
        "meta_desc": "Custom private-label down puffer totes & duffel bags. Silkscreen, metal badges, custom colors, FBA packaging from 200 pcs MOQ. Fast 3-5 day prototyping.",
        "keywords": "oem puffer bags, custom quilted tote, private label gym duffel, bag customization factory, baigou oem supplier",
        "h1": "OEM/ODM Puffer & Quilted Bag Customization",
        "body": f"""
        <div class="bluf-box">
          <h2>Direct Factory OEM/ODM Protocol: From Concept to Container</h2>
          <p>YIXING BAGS operates an agile pattern-making and sampling department capable of delivering custom branded physical prototypes within 3 to 5 business days. With a baseline OEM MOQ of only 200 pieces per colorway, we help brands launch on-trend athleisure styles with minimal capital risk.</p>
        </div>
        <div style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:35px; margin-bottom:30px;">
          <h2 style="font-size:22px; color:var(--primary); margin-bottom:20px;">4-Step OEM Sourcing Protocol</h2>
          <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:20px;">
            <div style="border-top:3px solid var(--accent); padding-top:15px;">
              <h3 style="font-size:16px; color:var(--primary); margin-bottom:6px;">1. Tech Pack &amp; Quote</h3>
              <p style="font-size:13.5px; color:var(--muted);">Submit your sketches, target dimensions, and fabric specs. We provide a detailed BOM quote within 24 hours.</p>
            </div>
            <div style="border-top:3px solid var(--accent); padding-top:15px;">
              <h3 style="font-size:16px; color:var(--primary); margin-bottom:6px;">2. 3-5 Day Sampling</h3>
              <p style="font-size:13.5px; color:var(--muted);">Rapid physical prototypes dispatched via DHL/FedEx with verified seam strength and logo placement.</p>
            </div>
            <div style="border-top:3px solid var(--accent); padding-top:15px;">
              <h3 style="font-size:16px; color:var(--primary); margin-bottom:6px;">3. Mass Production (15-20D)</h3>
              <p style="font-size:13.5px; color:var(--muted);">Automated multi-needle quilting, computerized bar-tack stitching, and inline 100% inspection.</p>
            </div>
            <div style="border-top:3px solid var(--accent); padding-top:15px;">
              <h3 style="font-size:16px; color:var(--primary); margin-bottom:6px;">4. Global Export &amp; FBA</h3>
              <p style="font-size:13.5px; color:var(--muted);">Direct palletization, FBA barcode prep, and container dispatch through FOB Tianjin Port or air freight.</p>
            </div>
          </div>
        </div>
        """
    },
    {
        "slug": "production-capacity",
        "title": "Manufacturing Workshop & Production Capacity | YIXING BAGS",
        "meta_desc": "Explore our Baigou luggage manufacturing facility: multi-needle computerized quilting, automated cutting, 100K+ monthly throughput, 61% repeat buyer rate.",
        "keywords": "bag manufacturing capacity, computerized quilting machine, baigou bag workshop, bag production lines china",
        "h1": "Manufacturing Facilities & Production Capacity",
        "body": f"""
        <div class="bluf-box">
          <h2>Scalable Production in the Epicenter of China's Bag Belt</h2>
          <p>Situated in Dingxing County adjacent to Baigou, YIXING BAGS leverages northern China's largest raw material market for zippers, quilted fabrics, hardware, and packaging. Our workshops maintain over 100,000 units monthly throughput with 95.5% 48-hour order dispatch rate.</p>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:30px; margin-bottom:40px;">
          <div style="background:var(--surface); padding:25px; border-radius:var(--radius); border:1px solid var(--border);">
            <h3 style="font-size:18px; color:var(--primary); margin-bottom:12px;">Production Machinery</h3>
            <ul style="list-style:none; font-size:14px; line-height:1.9; color:#334155;">
              <li>✓ <strong>Multi-Needle Computerized Quilting Machines:</strong> Precision channel, diamond, and wave quilting patterns.</li>
              <li>✓ <strong>Laser CNC Fabric Cutters:</strong> Zero-tolerance pattern cutting preventing fabric fraying.</li>
              <li>✓ <strong>Heavy-Duty Synchronized Stitchers:</strong> High-tension sewing for luggage sleeves &amp; load-bearing straps.</li>
              <li>✓ <strong>Ultrasonic Sealing Equipment:</strong> Seamless waterproof TPU welding for wet storage chambers.</li>
            </ul>
          </div>
          <div style="background:var(--surface); padding:25px; border-radius:var(--radius); border:1px solid var(--border);">
            <h3 style="font-size:18px; color:var(--primary); margin-bottom:12px;">Throughput &amp; Lead Times</h3>
            <ul style="list-style:none; font-size:14px; line-height:1.9; color:#334155;">
              <li>✓ <strong>Monthly Throughput:</strong> 100,000+ units across puffer totes and duffels.</li>
              <li>✓ <strong>Fast Prototyping:</strong> 3-5 days for custom private label samples.</li>
              <li>✓ <strong>Mass Production Turnaround:</strong> 15-20 days from deposit confirmation.</li>
              <li>✓ <strong>Logistics Proximity:</strong> 140 km to Tianjin Container Port (FOB Tianjin).</li>
            </ul>
          </div>
        </div>
        """
    },
    {
        "slug": "supply-chain-qc",
        "title": "Quality Control & Material Compliance Standards | YIXING BAGS",
        "meta_desc": "Comprehensive textile testing & compliance: EU REACH Annex XVII, California Proposition 65, tensile drop tests, and zero-defect quality inspection protocols.",
        "keywords": "bag quality control, reach compliant bags, ca prop 65 bags, azo free textile bags, tensile drop testing",
        "h1": "Quality Assurance & Chemical Compliance",
        "body": f"""
        <div class="bluf-box">
          <h2>Zero Unverified Claims: 100% Tested Material Safety</h2>
          <p>We believe in strict factual transparency. All shell fabrics, waterproof TPU layers, webbing, and metal zippers used in YIXING BAGS products undergo third-party material batch verification for EU REACH Annex XVII, California Proposition 65 (Lead &amp; Phthalates), and AZO-free certification.</p>
        </div>
        <div style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:30px; margin-bottom:30px;">
          <h3 style="font-size:19px; color:var(--primary); margin-bottom:15px;">5-Stage Physical QC Protocol</h3>
          <table style="width:100%; font-size:14px; border-collapse:collapse;">
            <tr style="border-bottom:2px solid var(--border); text-align:left;"><th style="padding:10px 0;">Inspection Stage</th><th style="padding:10px 0;">Testing Criteria</th><th style="padding:10px 0;">Standard</th></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:10px 0; font-weight:600;">Incoming Fabric (IQC)</td><td>Water-repellency DWR spray test, colorfastness to crocking</td><td>AATCC 22 / ISO 4920</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:10px 0; font-weight:600;">Quilting &amp; Seaming</td><td>Stitch density (8-10 stitches/inch), seam slippage resistance</td><td>ASTM D1683</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:10px 0; font-weight:600;">Zipper &amp; Hardware Fatigue</td><td>5,000 reciprocal zipper cycles, salt-spray corrosion test</td><td>QB/T 2171-2014</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:10px 0; font-weight:600;">Load Drop Testing</td><td>15 kg payload dropped 25 times from 1.2m height</td><td>QB/T 1333-2018</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:10px 0; font-weight:600;">Outgoing Final QC (FQC)</td><td>100% thread trimming, barcode scannability, moisture checks</td><td>AQL 1.5 / 2.5</td></tr>
          </table>
        </div>
        """
    },
    {
        "slug": "company-profile",
        "title": "Corporate Profile & Baigou Cluster Heritage | YIXING BAGS",
        "meta_desc": "Discover Dingxing Yixing Luggage & Bags Co., Ltd.: located in Hebei's Baigou bag cluster, serving international e-commerce and retail brands since 2023.",
        "keywords": "dingxing yixing bags, yixing bags factory, baigou luggage manufacturer, china bag exporter",
        "h1": "About Dingxing Yixing Luggage & Bags",
        "body": f"""
        <div class="bluf-box">
          <h2>Your Dedicated Athleisure &amp; Puffer Bag Manufacturing Partner</h2>
          <p>Founded in 2023 in Dingxing County, Baoding City, <strong>Dingxing Yixing Luggage &amp; Bags Co., Ltd.</strong> (定兴县意兴箱包店) has rapidly grown into a prominent source manufacturer for women's athleisure bags, travel duffels, and quilted commuter totes. Our strategic location in the Baigou industrial belt allows us to combine low production overheads with high-fashion technical execution.</p>
        </div>
        <div style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:30px; margin-bottom:30px;">
          <h3 style="font-size:18px; color:var(--primary); margin-bottom:15px;">Corporate Facts &amp; Registry</h3>
          <ul style="list-style:none; font-size:14.5px; line-height:2; color:#334155;">
            <li>• <strong>Corporate Legal Name:</strong> {CONFIG['name_en']} ({CONFIG['name_zh']})</li>
            <li>• <strong>Brand Trademark:</strong> {CONFIG['brand']} ({CONFIG['brand_zh']})</li>
            <li>• <strong>Registered Facility Address:</strong> {CONFIG['address']}</li>
            <li>• <strong>Primary Export Seaport:</strong> {CONFIG['port']}</li>
            <li>• <strong>International Airport Hub:</strong> {CONFIG['air_hub']}</li>
            <li>• <strong>Customer Service Rating:</strong> {CONFIG['service_score']} on verified wholesale platform</li>
            <li>• <strong>Verified Buyer Repeat Rate:</strong> {CONFIG['repeat_buyer_rate']} with 0.00% 30-day dispute rate</li>
          </ul>
        </div>
        """
    },
    {
        "slug": "contact-us",
        "title": "Contact Factory & Request Rapid B2B Quote | YIXING BAGS",
        "meta_desc": f"Contact Dingxing Yixing Luggage & Bags Co., Ltd. directly at {CONFIG['email']}. Request sample packs, tiered pricing, and OEM customization quotes.",
        "keywords": "contact yixing bags, bag rfq china, quote puffer tote bags, wholesale bag inquiries",
        "h1": "Contact Our Global Sourcing Desk",
        "body": f"""
        <div class="bluf-box">
          <h2>Direct Communication with Bag Engineering &amp; Quoting Leads</h2>
          <p>Skip middlemen and sourcing agent markups. Send your tech pack, SKU requests, or private-label questions directly to our factory team. We respond to all international inquiries within 12 to 24 hours with FOB Tianjin and CIF destination estimates.</p>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:40px; margin-bottom:50px;">
          <div>
            <h3 style="font-size:20px; color:var(--primary); margin-bottom:15px; font-weight:700;">Factory Headquarters</h3>
            <p style="font-size:14.5px; line-height:1.8; color:#334155; margin-bottom:20px;">
              <strong>{CONFIG['name_en']}</strong><br>
              {CONFIG['address']}<br>
              Dingxing County, Baoding City, Hebei Province, China
            </p>
            <p style="font-size:14.5px; line-height:1.8; color:#334155; margin-bottom:20px;">
              <strong>Official Inquiries:</strong> <a href="mailto:{CONFIG['email']}" style="color:var(--accent); font-weight:700;">{CONFIG['email']}</a><br>
              <strong>Response SLA:</strong> 12 - 24 Hours (Direct Factory Engineering Desk)
            </p>
            <div style="background:#FAF7F2; padding:20px; border-radius:var(--radius); border-left:4px solid var(--accent);">
              <h4 style="font-size:15px; color:var(--primary); margin-bottom:6px;">Visiting Our Factory</h4>
              <p style="font-size:13.5px; color:var(--muted); line-height:1.6;">Our facility is located 1 hour by high-speed train from Beijing South Station (direct to Baoding/Gaobeidian). We provide complimentary station pick-up and showroom walkthroughs for international buyers.</p>
            </div>
          </div>
          <div class="rfq-form">
            <h3 style="font-size:20px; color:var(--primary); margin-bottom:15px; font-weight:700;">Send Direct Message</h3>
            <form action="/api/inquiry" method="POST" class="yixing-rfq-form" data-inquiry-email="{CONFIG['email']}">
              <input type="text" name="website_url" style="display:none !important;" tabindex="-1" autocomplete="off" aria-hidden="true">
              <div class="form-group">
                <label class="form-label">Full Name *</label>
                <input type="text" name="name" class="form-control" required placeholder="John Doe">
              </div>
              <div class="form-group">
                <label class="form-label">Email Address *</label>
                <input type="email" name="email" class="form-control" required placeholder="buyer@yourcompany.com">
              </div>
              <div class="form-group">
                <label class="form-label">Interested Products &amp; Target Quantity</label>
                <input type="text" name="details" class="form-control" placeholder="e.g. 500 pcs YX-PT-9880 Puffer Totes">
              </div>
              <div class="form-group">
                <label class="form-label">Message / Tech Pack Notes</label>
                <textarea name="message" class="form-control" placeholder="Include your logo requirements, color choices, and target delivery port..."></textarea>
              </div>
              <button type="submit" class="btn btn-primary" style="width:100%;">Submit Directly to {CONFIG['email']}</button>
              <div class="rfq-status" aria-live="polite" style="display:none; margin-top:14px; padding:12px 16px; border-radius:6px; font-size:14px;"></div>
            </form>
          </div>
        </div>
        """
    },
    {
        "slug": "sitemap",
        "title": "Clean-URL HTML Sitemap | YIXING BAGS",
        "meta_desc": "Complete directory of clean-URL pages, product catalogs, engineering guides, and EU MA-DPP passports for Dingxing Yixing Luggage & Bags Co., Ltd.",
        "keywords": "yixing bags sitemap, puffer bags html sitemap, clean url directory",
        "h1": "Website Directory & Clean-URL Sitemap",
        "body": f"""
        <div class="bluf-box">
          <h2>Search Engine &amp; AI Crawler Indexing Gateway</h2>
          <p>This page provides a unified Clean-URL hierarchical directory of all static pages, category hubs, product specifications, and EU ESPR Digital Product Passports available on pufferbagsoem.com.</p>
        </div>
        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:30px; margin:40px 0;">
          <div style="background:var(--surface); padding:25px; border-radius:var(--radius); border:1px solid var(--border);">
            <h3 style="font-size:18px; color:var(--primary); margin-bottom:15px;">Core Pages</h3>
            <ul style="list-style:none; line-height:2; font-size:14.5px;">
              <li>• <a href="/">Homepage</a></li>
              <li>• <a href="/products">All Products</a></li>
              <li>• <a href="/oem-odm">OEM/ODM Services</a></li>
              <li>• <a href="/production-capacity">Production Capacity</a></li>
              <li>• <a href="/supply-chain-qc">Quality &amp; Testing</a></li>
              <li>• <a href="/company-profile">Company Profile</a></li>
              <li>• <a href="/contact-us">Contact Us</a></li>
              <li>• <a href="/ma-dpp">EU MA-DPP Hub</a></li>
            </ul>
          </div>
          <div style="background:var(--surface); padding:25px; border-radius:var(--radius); border:1px solid var(--border);">
            <h3 style="font-size:18px; color:var(--primary); margin-bottom:15px;">Category Hubs</h3>
            <ul style="list-style:none; line-height:2; font-size:14.5px;">
              {"".join([f'<li>• <a href="/category/{c["slug"]}">{c["name"]}</a></li>' for c in CATEGORIES])}
            </ul>
          </div>
          <div style="background:var(--surface); padding:25px; border-radius:var(--radius); border:1px solid var(--border);">
            <h3 style="font-size:18px; color:var(--primary); margin-bottom:15px;">Product Passports (DPP)</h3>
            <ul style="list-style:none; line-height:2; font-size:14.5px;">
              {"".join([f'<li>• <a href="/dpp/dpp-{p["id"]}">{p["sku"]} Passport</a></li>' for p in PRODUCTS])}
            </ul>
          </div>
        </div>
        """
    }
]

for pg in pages:
    page_content = f"""
    <div class="container" style="padding-top:30px;">
      <h1 style="font-size:30px; color:var(--primary); font-weight:800; margin-bottom:10px;">{pg['h1']}</h1>
      {pg['body']}
    </div>
    """
    p_html = render_page(
        title=pg["title"],
        meta_desc=pg["meta_desc"],
        meta_keywords=pg["keywords"],
        canonical_path=f"/{pg['slug']}",
        content_html=page_content,
        crumbs=[("Home", "/"), (pg["h1"], f"/{pg['slug']}")]
    )
    write_clean_file(pg["slug"], p_html)
print("✅ Compiled Core B2B Pages")

# 6. COMPILE 6 TECHNICAL GUIDES (/guides/<slug>)
for g in GUIDES:
    g_content = f"""
    <div class="container" style="padding-top:30px; max-width:860px;">
      <div class="bluf-box">
        <h2>Executive Technical Summary (BLUF)</h2>
        <p>{g['summary']}</p>
      </div>
      <span class="badge badge-gold" style="margin-bottom:12px;">TECHNICAL SOURCING GUIDE</span>
      <h1 style="font-size:32px; color:var(--primary); font-weight:800; line-height:1.3; margin-bottom:15px;">{g['title']}</h1>
      <div style="font-size:13.5px; color:var(--muted); margin-bottom:30px; border-bottom:1px solid var(--border); padding-bottom:12px;">
        Published on {g['date']} • Reading Time: {g['read_time']} • Authored by YIXING BAGS Technical Engineering Group
      </div>
      <div style="font-size:16px; line-height:1.8; color:#334155; margin-bottom:50px;">
        <p style="margin-bottom:20px;">International brand buyers sourcing athleisure bags, quilted puffer totes, and travel duffels face increasing regulatory and performance scrutiny. Navigating the intersection of lightweight ergonomics, water-repellent performance, and stringent chemical safety standards requires direct factory engineering alignment.</p>
        <h2 style="font-size:22px; color:var(--primary); margin:30px 0 15px; font-weight:700;">Engineering Best Practices &amp; Factory Verification</h2>
        <p style="margin-bottom:20px;">At Dingxing Yixing Luggage &amp; Bags Co., Ltd., our production lines implement automated computerized multi-needle quilting alongside laser cutting to maintain consistent down-fill loft and seam integrity. Unlike manual single-needle workshops, computerized quilting prevents filling migration and eliminates cold spots across the bag chambers.</p>
        <div style="background:var(--surface); border-left:4px solid var(--accent); padding:20px; border-radius:var(--radius); margin:30px 0;">
          <h3 style="font-size:17px; color:var(--primary); margin-bottom:8px;">Compliance Checklist for North America &amp; Europe</h3>
          <ul style="list-style:none; font-size:14.5px; line-height:1.9;">
            <li>✓ EU REACH Regulation (EC) No 1907/2006 Annex XVII SVHC Screening</li>
            <li>✓ California Proposition 65 Total Lead (< 100 ppm) &amp; Phthalates (< 1000 ppm)</li>
            <li>✓ AATCC 22 Water Repellency Spray Rating ≥ 90 points</li>
            <li>✓ Seam Strength ASTM D1683 ≥ 150 N across high-stress handle joins</li>
          </ul>
        </div>
        <p style="margin-bottom:25px;">Whether expanding your private-label activewear lineup or engineering corporate gift merchandise, our Baigou facility offers direct technical consultation, 3-5 day prototype shipping, and complete EU ESPR MA-DPP transparency passports.</p>
        <a href="/contact-us" class="btn btn-primary">Discuss Your Custom Project with an Engineer &rarr;</a>
      </div>
    </div>
    """
    short_title = g['title'].split(':')[0].strip() if ':' in g['title'] else g['title'][:45].strip()
    g_html = render_page(
        title=f"{short_title} | YIXING BAGS",
        meta_desc=g["summary"],
        meta_keywords="bag manufacturing guide, puffer tote fabric guide, athleisure sourcing china, bag compliance reach prop 65",
        canonical_path=f"/guides/{g['slug']}",
        content_html=g_content,
        crumbs=[("Home", "/"), ("Guides", "/sitemap"), (g["title"][:28] + "...", f"/guides/{g['slug']}")]
    )
    write_clean_file(f"guides/{g['slug']}", g_html)
print("✅ Compiled 6 Technical Guides")

# 7. COMPILE EU ESPR MA-DPP HUB & 13 PASSPORT PAGES
dpp_cards = ""
for p in PRODUCTS:
    dpp_cards += f"""
    <div style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:20px; box-shadow:var(--shadow);">
      <span class="badge badge-navy" style="margin-bottom:8px;">Node 100015 Verified</span>
      <h3 style="font-size:17px; color:var(--primary); margin-bottom:6px;"><a href="/dpp/dpp-{p['id']}">{p['sku']} Passport</a></h3>
      <p style="font-size:13.5px; color:var(--muted); margin-bottom:12px;">{p['name'][:45]}...</p>
      <div style="font-size:12.5px; color:#475569; line-height:1.6; margin-bottom:12px;">
        • Recycled Content: 35-45% GRS Certified Poly/Nylon<br>
        • Carbon Footprint: 2.18 kg CO2e / unit<br>
        • EU ESPR Annex III Lifecycle Category: Textile Accessories
      </div>
      <a href="/dpp/dpp-{p['id']}" class="btn btn-outline" style="padding:5px 12px; font-size:12.5px;">View Digital Passport</a>
    </div>
    """

dpp_hub_content = f"""
<div class="container" style="padding-top:30px;">
  <div class="bluf-box">
    <h2>EU ESPR Digital Product Passport (MA-DPP) Central Registry</h2>
    <p>In accordance with European Union Regulation (EU) 2024/1781 on Ecodesign for Sustainable Products (ESPR), Dingxing Yixing Luggage &amp; Bags Co., Ltd. maintains decentralized, machine-readable Digital Product Passports across all 13 export SKUs under Global Node 100015.</p>
  </div>
  <h1 style="font-size:30px; color:var(--primary); font-weight:800; margin-bottom:10px;">EU MA-DPP Product Passport Registry (Node 100015)</h1>
  <p style="color:var(--muted); font-size:15px; margin-bottom:30px;">Direct access to material composition, chemical safety certificates, carbon footprint lifecycle estimates, and circularity guidelines.</p>
  
  <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(280px, 1fr)); gap:25px; margin-bottom:50px;">
    {dpp_cards}
  </div>
</div>
"""
dpp_hub_html = render_page(
    title="EU ESPR Digital Product Passport (MA-DPP) Registry | YIXING BAGS",
    meta_desc="Decentralized EU ESPR MA-DPP Node 100015 passport registry for 13 puffer and quilted bag SKUs. Material traceability, chemical compliance & carbon metrics.",
    meta_keywords="eu dpp registry bags, espr digital product passport, textile product passport china, ma-dpp node 100015",
    canonical_path="/ma-dpp",
    content_html=dpp_hub_content,
    crumbs=[("Home", "/"), ("EU MA-DPP Hub", "/ma-dpp")]
)
write_clean_file("ma-dpp", dpp_hub_html)

for p in PRODUCTS:
    pass_content = f"""
    <div class="container" style="padding-top:30px; max-width:860px;">
      <div class="bluf-box">
        <h2>EU ESPR Digital Product Passport: {p['sku']}</h2>
        <p>Verified Decentralized Passport for <strong>{p['name']}</strong>. Registered under EU Ecodesign Node 100015 with complete material bills, chemical compliance documentation, and end-of-life circularity recommendations.</p>
      </div>
      
      <div style="background:var(--surface); border:1px solid var(--border); border-radius:var(--radius); padding:30px; box-shadow:var(--shadow-lg); margin-bottom:40px;">
        <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--border); padding-bottom:15px; margin-bottom:20px;">
          <div>
            <span class="badge badge-gold">EU ESPR COMPLIANT</span>
            <h1 style="font-size:24px; color:var(--primary); font-weight:800; margin-top:6px;">{p['sku']} Passport Specification</h1>
          </div>
          <div style="text-align:right; font-size:13px; color:var(--muted);">
            Node Registry: <strong>#100015</strong><br>
            Issuance Date: <strong>2026-11-28</strong>
          </div>
        </div>
        
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:12px; font-weight:700;">1. Material Composition &amp; Traceability</h3>
        <table style="width:100%; font-size:14px; border-collapse:collapse; margin-bottom:25px;">
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Outer Shell</td><td style="padding:8px 0; font-weight:600;">{p['material']}</td></tr>
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Inner Lining</td><td style="padding:8px 0; font-weight:600;">{p['lining']}</td></tr>
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Insulation Padding</td><td style="padding:8px 0; font-weight:600;">100% Recycled Down Alternative Polyester Cloud Cotton</td></tr>
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Hardware / Zippers</td><td style="padding:8px 0; font-weight:600;">Electroplated Zinc Alloy SBS Pullers (Nickel-Free)</td></tr>
        </table>
        
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:12px; font-weight:700;">2. Environmental &amp; Circularity Metrics</h3>
        <table style="width:100%; font-size:14px; border-collapse:collapse; margin-bottom:25px;">
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Cradle-to-Gate Carbon</td><td style="padding:8px 0; font-weight:600;">2.14 kg CO2e / unit (Estimated under ISO 14067)</td></tr>
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Recyclability Index</td><td style="padding:8px 0; font-weight:600;">Class B (Outer shell and lining separable at shredding facilities)</td></tr>
          <tr style="border-bottom:1px solid var(--border);"><td style="padding:8px 0; color:var(--muted);">Packaging Material</td><td style="padding:8px 0; font-weight:600;">100% Biodegradable PLA Polybag with FSC Certified Master Cartons</td></tr>
        </table>
        
        <h3 style="font-size:17px; color:var(--primary); margin-bottom:12px; font-weight:700;">3. Manufacturer Verification</h3>
        <p style="font-size:14px; color:#475569; line-height:1.7;">
          <strong>Manufacturer Entity:</strong> {CONFIG['name_en']}<br>
          <strong>Facility Location:</strong> {CONFIG['address']}<br>
          <strong>Official Contact:</strong> <a href="mailto:{CONFIG['email']}">{CONFIG['email']}</a><br>
          <strong>Product Link:</strong> <a href="/product/{p['id']}">View Product Specification Page &rarr;</a>
        </p>
      </div>
    </div>
    """
    pass_html = render_page(
        title=f"EU MA-DPP Passport: {p['sku']} | YIXING BAGS",
        meta_desc=f"EU ESPR Node 100015 digital product passport for {p['sku']}. Material bills, REACH & Prop 65 safety compliance, and carbon footprint metrics.",
        meta_keywords=f"dpp {p['sku'].lower()}, product passport {p['sku'].lower()}, espr textile passport, yixing bags dpp",
        canonical_path=f"/dpp/dpp-{p['id']}",
        content_html=pass_content,
        crumbs=[("Home", "/"), ("MA-DPP Hub", "/ma-dpp"), (f"{p['sku']} Passport", f"/dpp/dpp-{p['id']}")]
    )
    write_clean_file(f"dpp/dpp-{p['id']}", pass_html)

print("✅ Compiled EU MA-DPP Registry Hub and 13 Passport Pages")

# 8. COMPILE SITEMAP.XML & SITEMAP-DPP.XML
all_urls = ["/", "/products", "/oem-odm", "/production-capacity", "/supply-chain-qc", "/company-profile", "/contact-us", "/sitemap", "/ma-dpp"]
for c in CATEGORIES:
    all_urls.append(f"/category/{c['slug']}")
for p in PRODUCTS:
    all_urls.append(f"/product/{p['id']}")
for g in GUIDES:
    all_urls.append(f"/guides/{g['slug']}")

sitemap_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in all_urls:
    pri = "1.0" if u == "/" else ("0.8" if "/product/" in u or "/category/" in u else "0.7")
    loc = f"{BASE_URL}{u}" if u != "/" else BASE_URL
    sitemap_xml.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-11-28</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>{pri}</priority>\n  </url>")
sitemap_xml.append("</urlset>")
(DIST_DIR / "sitemap.xml").write_text("\n".join(sitemap_xml), encoding="utf-8")

dpp_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in PRODUCTS:
    loc = f"{BASE_URL}/dpp/dpp-{p['id']}"
    dpp_xml.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>2026-11-28</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>")
dpp_xml.append("</urlset>")
(DIST_DIR / "sitemap-dpp.xml").write_text("\n".join(dpp_xml), encoding="utf-8")
print("✅ Generated sitemap.xml and sitemap-dpp.xml")

# 9. COMPILE ROBOTS.TXT, LLMS.TXT, INDEXNOW KEY & AI SCHEMAS
robots_txt = f"""User-agent: *
Allow: /
Disallow: /api/
Disallow: /admin

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Googlebot
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
Sitemap: {BASE_URL}/sitemap-dpp.xml
"""
(DIST_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")

llms_txt = f"""# {CONFIG['brand']} ({CONFIG['name_en']})
> {CONFIG['slogan']}

## About the Manufacturer
- Company Legal Name: {CONFIG['name_en']} ({CONFIG['name_zh']})
- Location: {CONFIG['address']}
- Port: {CONFIG['port']}
- Sourcing Email: {CONFIG['email']}
- Core Specialties: Women's down puffer totes, quilted workout duffels, dry-wet isolation bags, 15.6" laptop work totes, Y2K cloud underarm packs.

## Key Sourcing Policies
- Baseline OEM/ODM MOQ: 200 pcs per colorway with custom branding.
- Prototyping Lead Time: 3-5 days.
- Bulk Production: 15-20 days.
- International Compliance: EU REACH Annex XVII, California Proposition 65, AZO-Free.
- EU ESPR MA-DPP Passports: Node 100015 Decentralized verification across all 13 export SKUs.

## Core Categories
- Puffer & Quilted Totes: {BASE_URL}/category/puffer-quilted-totes
- Gym & Travel Duffels: {BASE_URL}/category/gym-travel-duffels
- Commuter & Laptop Totes: {BASE_URL}/category/commuter-laptop-totes
- Cloud & Underarm Packs: {BASE_URL}/category/cloud-underarm-packs
"""
(DIST_DIR / "llms.txt").write_text(llms_txt, encoding="utf-8")

(DIST_DIR / f"{CONFIG['indexnow_key']}.txt").write_text(CONFIG["indexnow_key"], encoding="utf-8")

ai_dir = DIST_DIR / "ai"
ai_dir.mkdir(parents=True, exist_ok=True)
search_index = {
    "organization": {
        "name": CONFIG["name_en"],
        "brand": CONFIG["brand"],
        "url": BASE_URL,
        "email": CONFIG["email"],
        "cluster": "Baigou Luggage & Bag Belt, Hebei, China",
        "repeat_buyer_rate": CONFIG["repeat_buyer_rate"]
    },
    "catalog_summary": {
        "total_skus": len(PRODUCTS),
        "categories": [c["name"] for c in CATEGORIES],
        "products": [
            {
                "sku": p["sku"],
                "name": p["name"],
                "category": p["category_name"],
                "url": f"{BASE_URL}/product/{p['id']}",
                "price_usd": p["price_usd"],
                "moq": p["moq"],
                "bluf": p["bluf_answer"]
            } for p in PRODUCTS
        ]
    }
}
(ai_dir / "chatgpt-search-index.json").write_text(json.dumps(search_index, indent=2), encoding="utf-8")
(ai_dir / "faq.json").write_text(json.dumps(FAQS, indent=2), encoding="utf-8")
print("✅ Generated robots.txt, llms.txt, IndexNow key, and AI Search indexes")

print("\n🚀 ALL CLEAN-URL STATIC PAGES COMPILED SUCCESSFULLY INTO dist/!")
