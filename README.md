# VIVIT Group — Website v2

Static site (HTML/CSS/JS, no CDN, fonts vendored). Arabic RTL default + English toggle. All motion is code (no video needed).

## Deploy
Upload the contents to a GitHub repo → Vercel Import → Deploy → add domain.

## Edit
- Texts: `data-ar` / `data-en` attributes in `index.html`.
- Colors: CSS variables at top of `assets/style.css`.
- AI images: save as `assets/gen/<slot>.webp` (slot names in `GPT-PROMPTS.md`). Missing files fall back to built-in gradient art.
- Real reels: put MP4s as `assets/reels/reel-1.mp4 … reel-8.mp4` (muted loop, vertical 9:16).

## Placeholders to replace before launch
- WhatsApp number (`wa.me/201000000000`) and email (`hello@vivit-group.com`) — NOT confirmed.
- Phone numbers for Egypt/KSA in footer (not added yet).
- Live links for HoosBee, Lighthouse, Mis Five (only TNG and Bin Siddiq are linked).
- Stats (50+ clients, 12+ industries, 5+ years, 25.1K followers) are from the earlier designs; confirm.
- All gradient images until the GPT images are added.

## Motion sources (from VIVIT's own reels, rebuilt as code)
- Elevator "Welcome" LED → site loader
- Newspaper "Are you VIVIT?" → flip headline section
- Lamps (slow vs fast) → "Better choice" section
- Apple tree → "Make your brand special" growing tree (SVG)
- Hanging logo pendulum → "We got you" section
Client reels (13) are in `assets/reels/` (compressed, muted, 12s loops, lazy-loaded).

## v3 — magazine look + SEO/GEO/AEO
- Visual system: flat editorial posters (red/cream/navy/mustard), images from the 300-prompt UI kit in `assets/k/`.
- `tools/build_seo.py` regenerates ~1,160 static SEO pages (EN at `/<path>`, `/en/<path>` rewrite; AR at `/ar/<path>`) plus `sitemap*.xml`, `robots.txt`, `llms.txt` from `tools/seo-source.txt`. Each page: title, meta, canonical, hreflang, H1, body, FAQ, JSON-LD (Organization, FAQPage, BreadcrumbList), related links.
- Real contact data now taken from the SEO source: +20 115 680 2222, info@vivit-group.com, Westgate Business Hub CI-316. Still unconfirmed: homepage stats (50+ clients, 25.1K), live links.
