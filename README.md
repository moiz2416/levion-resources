# Levion Resources

Official website for Levion Resources, a business outsourcing and resource augmentation company.

Plain static HTML, CSS and JavaScript. There's no build step and no framework, so it runs on GitHub Pages, Netlify, Vercel, cPanel or any static host.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| About us | `about.html` |
| Services overview | `services.html` |
| 10 service divisions | `services/*.html` |
| Industries | `industries.html` |
| Resource augmentation & outsourcing | `resource-augmentation.html` |
| Contact | `contact.html` |
| Not found | `404.html` |
| Brand sheet (not linked, noindex) | `brand.html` |

## Brand

- **Logo:** two interlocking shapes: navy for the client's business, tangerine for the Levion resource that fits alongside it. They are the same form turned around and locked together with an even gap. The "Levion." wordmark is custom lettering built on Figtree. All logo files are in `assets/brand/` as outlined SVGs (no font needed) plus PNG exports, including a full-name lockup with "Resources" for documents.
- **Colour:** Navy `#0E213A`, Sand `#E8DCC5` and Tangerine `#F47B20`. Navy and tangerine are complementary, so tangerine is the accent wherever navy leads; sand is the warm neutral for section backgrounds and alternate page heroes. Tangerine is never used for small text on white or sand. See `brand.html`.
- **Type:** Archivo variable (SIL OFL), self-hosted in `assets/fonts/`. Headlines use the expanded width axis. The wordmark is built on Figtree (SIL OFL).

## Before launch

1. **Contact email.** `hello@levionresources.com` is a placeholder. Change it in `assets/js/main.js` (`LEVION_CONFIG.email`) and in `_build/content.py` (`EMAIL`).
2. **Contact form.** By default the form opens the visitor's email app with the message filled in. To receive submissions directly, set `formEndpoint` in `assets/js/main.js` to a form service URL (Formspree, Basin, a GoHighLevel inbound webhook, etc.). The form posts standard `FormData`.
3. **Photography.** Image slots show a branded placeholder until a photo exists. Drop licensed JPGs (about 1600px wide, roughly 5:4) into `assets/img/` with these names and they appear automatically:

   | File | Suggested shot |
   | --- | --- |
   | `about.jpg` | Remote professionals collaborating on a project |
   | `business-development.jpg` | Business development professional on a call, reviewing a pipeline |
   | `technology-crm-ai.jpg` | Specialist working on CRM dashboards or an automation across two monitors |
   | `customer-support.jpg` | Support specialist wearing a headset at a clean workstation |
   | `engineering-construction.jpg` | Estimator or drafter reviewing construction drawings and takeoffs |
   | `finance-accounting.jpg` | Bookkeeper reviewing reports and reconciliations |
   | `hr-recruitment.jpg` | Recruiter on a video interview or reviewing candidate profiles |
   | `creative-marketing.jpg` | Designer working on brand or print materials |
   | `website-ecommerce.jpg` | Developer or designer working on a website or store layout |
   | `business-operations.jpg` | Assistant managing a calendar, inbox and documents |
   | `data-analytics.jpg` | Analyst reviewing a BI dashboard |

4. **Social preview.** `og-image.png` is referenced with a relative path. Once the domain is live, change `og:image` to the full URL (e.g. `https://levionresources.com/og-image.png`) for the most reliable link previews.

## Deploying on GitHub Pages

Settings → Pages → Source: *Deploy from a branch* → `main` / `(root)`. All links are relative, so the site also works from a project URL such as `username.github.io/levion-resources/`.

## Editing content

Every page is generated from one content file, so service lists, copy and navigation stay consistent:

```bash
# edit _build/content.py, then from the repo root:
python3 _build/build_site.py .
```

Only Python 3 is needed. The `_build` folder isn't published on GitHub Pages. You can also edit the HTML directly, but your changes will be overwritten if the generator is run again.

## Motion

- Home hero: the resource plan bars draw in once on load (CSS).
- Home "Three ways to work": a pinned scroll sequence built with GSAP + ScrollTrigger (`assets/js/home.js`, GSAP vendored in `assets/js/vendor/`). Desktop only; on mobile or with reduced motion it falls back to a static layout.
- Content blocks fade in as they enter the viewport. Everything respects `prefers-reduced-motion`.

## Credits

- Archivo by Omnibus-Type, SIL Open Font License (`assets/fonts/OFL.txt`)
- GSAP and ScrollTrigger by GreenSock, free under the GSAP standard license
