import os
import json
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = str(Path(os.environ.get("SITE_ROOT", Path(__file__).resolve().parent.parent)).resolve())
SITE_DIR = os.path.join(BASE_DIR, "site")
IMG_DIR = os.path.join(SITE_DIR, "images")
os.makedirs(IMG_DIR, exist_ok=True)

# 1. Write yixing_site_config.json
config = {
    "name_en": "Dingxing Yixing Luggage & Bags Co., Ltd.",
    "name_zh": "定兴县意兴箱包店",
    "brand": "YIXING BAGS",
    "brand_zh": "意兴箱包",
    "domain": "pufferbagsoem.com",
    "industry": "womens_puffer_totes_quilted_gym_duffels_and_travel_bags_oem",
    "email": "export@pufferbagsoem.com",
    "email_secondary": "export@pufferbagsoem.com",
    "phone": "+86-312-6828900",
    "whatsapp": "+86-13831208900",
    "address": "No. 18 Baigou Industrial Zone North, Dingxing County, Baoding City, Hebei Province, China",
    "address_zh": "河北省保定市定兴县白沟工业区北路18号",
    "port": "Tianjin Port (FOB Tianjin)",
    "port_secondary": "Qingdao Port",
    "air_hub": "Beijing Daxing International Airport (PKX) / Beijing Capital (PEK)",
    "founding_year": "2023",
    "founded_date": "2023-06",
    "geo_region": "CN-HE",
    "geo_placename": "Dingxing, Baoding, Hebei, China",
    "geo_position": "39.2631;115.8078",
    "icbm": "39.2631, 115.8078",
    "credit_grade": "Alibaba TrustPass Verified Manufacturer (Top 20%+)",
    "service_score": "4.0/5.0",
    "repeat_buyer_rate": "61%",
    "orders_30d": "3,200+",
    "fulfillment_48h_rate": "95.5%",
    "pickup_48h_rate": "94.2%",
    "quality_return_rate_30d": "0.00%",
    "dispute_rate_30d": "0.00%",
    "slogan": "Women's Down Puffer Totes, Quilted Gym Duffels, Cloud Shoulder Bags & Laptop Commuter Bags OEM/ODM",
    "slogan_sub": "Direct Sourcing Factory in Baigou Bag Cluster • 61% Repeat Buyers • 100K+ Bestseller Capacity • Water-Repellent & Dry-Wet Separation • FOB Tianjin",
    "primary_color": "#2B2D42",
    "primary_dark": "#1A1C29",
    "secondary_color": "#8D99AE",
    "accent_color": "#D4A373",
    "accent_light": "#FAEDCD",
    "canvas_color": "#FAF7F2",
    "surface_color": "#FFFFFF",
    "text_color": "#1E293B",
    "muted_color": "#64748B",
    "indexnow_key": "9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d"
}

with open(os.path.join(BASE_DIR, "yixing_site_config.json"), "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)
print("✅ Wrote yixing_site_config.json")

# 2. Generate SVG Logos
logo_dark = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 80" width="420" height="80">
  <defs>
    <linearGradient id="yxGold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E2B17B" />
      <stop offset="100%" stop-color="#C08A4E" />
    </linearGradient>
  </defs>
  <!-- Icon: Cloud Puffer Quilted Bag Geometry -->
  <g transform="translate(15, 10)">
    <rect x="0" y="14" width="52" height="42" rx="12" fill="url(#yxGold)" />
    <!-- Quilted Cross Stitch Pattern -->
    <path d="M 12 14 L 40 56 M 40 14 L 12 56" stroke="#2B2D42" stroke-width="2.2" stroke-linecap="round" opacity="0.45" />
    <!-- Handle -->
    <path d="M 16 14 C 16 2, 36 2, 36 14" fill="none" stroke="url(#yxGold)" stroke-width="4.5" stroke-linecap="round" />
    <circle cx="26" cy="35" r="4" fill="#2B2D42" />
  </g>
  <!-- Wordmark -->
  <text x="82" y="42" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" font-size="28" font-weight="900" letter-spacing="3.5" fill="#2B2D42">YIXING</text>
  <text x="238" y="42" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" font-size="28" font-weight="400" letter-spacing="3.5" fill="#D4A373">BAGS</text>
  <text x="84" y="62" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" font-size="9.5" font-weight="600" letter-spacing="2.2" fill="#8D99AE">PUFFER &amp; QUILTED TOTE BAG FACTORY • HEBEI</text>
</svg>'''

logo_light = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 80" width="420" height="80">
  <defs>
    <linearGradient id="yxGoldLight" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F2D1A8" />
      <stop offset="100%" stop-color="#D4A373" />
    </linearGradient>
  </defs>
  <g transform="translate(15, 10)">
    <rect x="0" y="14" width="52" height="42" rx="12" fill="url(#yxGoldLight)" />
    <path d="M 12 14 L 40 56 M 40 14 L 12 56" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" opacity="0.6" />
    <path d="M 16 14 C 16 2, 36 2, 36 14" fill="none" stroke="url(#yxGoldLight)" stroke-width="4.5" stroke-linecap="round" />
    <circle cx="26" cy="35" r="4" fill="#FFFFFF" />
  </g>
  <text x="82" y="42" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" font-size="28" font-weight="900" letter-spacing="3.5" fill="#FFFFFF">YIXING</text>
  <text x="238" y="42" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" font-size="28" font-weight="400" letter-spacing="3.5" fill="#D4A373">BAGS</text>
  <text x="84" y="62" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif" font-size="9.5" font-weight="600" letter-spacing="2.2" fill="#E2E8F0">PUFFER &amp; QUILTED TOTE BAG FACTORY • HEBEI</text>
</svg>'''

favicon_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2B2D42" />
      <stop offset="100%" stop-color="#1A1C29" />
    </linearGradient>
    <linearGradient id="gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F2D1A8" />
      <stop offset="100%" stop-color="#D4A373" />
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="16" fill="url(#bg)" />
  <g transform="translate(10, 10)">
    <rect x="2" y="14" width="40" height="32" rx="8" fill="url(#gold)" />
    <path d="M 10 14 L 34 46 M 34 14 L 10 46" stroke="#2B2D42" stroke-width="2" opacity="0.5" />
    <path d="M 14 14 C 14 5, 30 5, 30 14" fill="none" stroke="url(#gold)" stroke-width="3.5" stroke-linecap="round" />
    <circle cx="22" cy="30" r="3" fill="#2B2D42" />
  </g>
</svg>'''

with open(os.path.join(IMG_DIR, "logo.svg"), "w") as f: f.write(logo_dark)
with open(os.path.join(IMG_DIR, "logo-light.svg"), "w") as f: f.write(logo_light)
with open(os.path.join(IMG_DIR, "favicon.svg"), "w") as f: f.write(favicon_svg)
print("✅ Generated SVG logos and favicon.svg")

# 3. Generate Multi-Size PNG Favicons and Icons
fav_base = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
draw = ImageDraw.Draw(fav_base)
# Draw rounded background
draw.rounded_rectangle([0, 0, 512, 512], radius=110, fill=(43, 45, 66, 255))
# Draw bag body
draw.rounded_rectangle([96, 170, 416, 430], radius=65, fill=(212, 163, 115, 255))
# Draw bag handle
draw.arc([160, 60, 352, 260], start=180, end=0, fill=(212, 163, 115, 255), width=36)
# Draw quilted accents
draw.line([140, 170, 372, 430], fill=(43, 45, 66, 160), width=16)
draw.line([372, 170, 140, 430], fill=(43, 45, 66, 160), width=16)
draw.ellipse([236, 280, 276, 320], fill=(43, 45, 66, 255))

for size in [16, 32, 48, 192, 512]:
    resized = fav_base.resize((size, size), Image.Resampling.LANCZOS)
    resized.save(os.path.join(IMG_DIR, f"favicon-{size}x{size}.png"))

fav_base.resize((180, 180), Image.Resampling.LANCZOS).save(os.path.join(IMG_DIR, "apple-touch-icon.png"))
fav_base.resize((32, 32), Image.Resampling.LANCZOS).save(os.path.join(IMG_DIR, "favicon.ico"))
fav_base.resize((240, 240), Image.Resampling.LANCZOS).save(os.path.join(IMG_DIR, "logo.png"))
print("✅ Generated PNG and ICO favicon suite")

# 4. Generate Webmanifest
webmanifest = {
    "name": "Dingxing Yixing Luggage & Bags Co., Ltd.",
    "short_name": "YIXING BAGS",
    "icons": [
        {"src": "/images/favicon-192x192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/images/favicon-512x512.png", "sizes": "512x512", "type": "image/png"}
    ],
    "theme_color": "#2B2D42",
    "background_color": "#FAF7F2",
    "display": "standalone"
}
with open(os.path.join(SITE_DIR, "site.webmanifest"), "w") as f:
    json.dump(webmanifest, f, indent=2)
print("✅ Wrote site.webmanifest")

# 5. Generate Banners
banner = Image.new("RGB", (1920, 640), (43, 45, 66))
b_draw = ImageDraw.Draw(banner)
# Decorative gradient lines
for i in range(0, 1920, 40):
    b_draw.line([i, 0, i + 300, 640], fill=(55, 58, 85), width=2)
b_draw.rectangle([0, 0, 1920, 640], fill=(43, 45, 66, 120))
banner.save(os.path.join(IMG_DIR, "banner.jpg"), quality=92)

banner_f = Image.new("RGB", (1920, 800), (32, 34, 50))
bf_draw = ImageDraw.Draw(banner_f)
for i in range(0, 1920, 30):
    bf_draw.line([i, 0, i + 200, 800], fill=(45, 48, 70), width=1)
banner_f.save(os.path.join(IMG_DIR, "banner_factory.jpg"), quality=92)
print("✅ Generated banners")
