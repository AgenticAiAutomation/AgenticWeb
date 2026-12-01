# Landing pages: ERP/CRM, WhatsApp ERP, AI agents and Delhi NCR (Dec 2026)

Status: built and tested locally. **Not committed, not pushed, not deployed.**

## 1. What was added

| URL | Targets |
|---|---|
| `/services/custom-erp-crm-development` | custom ERP / CRM development cost India, Delhi NCR |
| `/services/whatsapp-erp-automation-suite` | WhatsApp ERP, WhatsApp CRM, payment and stock automation |
| `/services/ai-agents-rpa-automation` | AI agent development, n8n vs LangGraph, RPA, RAG |
| `/delhi-ncr` | AI automation company Delhi / Delhi NCR (hub + 7-point buyer checklist) |
| `/faridabad` | ERP / automation Faridabad (home base, manufacturing) |
| `/gurgaon` | AI automation Gurugram / Gurgaon |
| `/noida` | AI automation / custom software Noida |

Each page has an answer-first paragraph (35–65 words), a facts table, a
T-shirt sizing table (service pages), the 4-step signed-scope process, a
"wrong for you" note, 3–6 FAQs of 40–60 words, related links, and one JSON-LD
graph (WebPage + Speakable, BreadcrumbList, FAQPage, Service with a ₹ minPrice
Offer, or ProfessionalService with areaServed for the city pages).

## 2. Files

New:
- `landing.py`: all copy, facts and the JSON-LD builder (single source)
- `templates/landing.html`: one template for all seven pages
- `templates/partials/site_header.html`, `site_footer.html`: used only by landing.html
- `tools/build_llms_full.py`: regenerates `static/llms-full.txt` from the live routes
- `tests/test_landing.py`: 8 tests (render, schema, FAQ length, SERP length, sitemap, redirects, no fake reviews, existing pages)

Changed (additive only):
- `app.py`: 7 routes, 4 redirects (`/gurugram`, `/delhi`, `/services/custom-erp`, `/services/whatsapp-erp`), sitemap uses real `lastmod` instead of today's date, new URLs in sitemap-core
- `content.py`: 3 entries appended to `SERVICES_NAV`
- 13 templates (not the homepage): 3 footer service links + Delhi NCR city links in the "Serving" line
- `templates/services.html`: one "New:" link strip above the six services
- `static/assets/css/components.css`: rules scoped to `.page-landing` (no existing page affected)
- `static/llms.txt`: new intro, Key facts block, new services, Delhi NCR section
- `static/llms-full.txt`: regenerated (16k words, all 22 sitemap pages)

Homepage: visible UI unchanged; only JSON-LD gained founder + hasOfferCatalog.

Not changed: every existing URL, title, H1 and schema block; robots.txt (already allows GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended).

## 3. Tests

`python -m pytest -q tests` → 39 pass. The 2 failures in
`test_blog_playbook_v2.py` fail the same way before this change (they need the
blog source online).

## 4. Deploy

1. `git checkout -b landing-pages-dec26` → commit → push → merge to `main` (only when Jai says so)
2. On the VPS: `git pull`, `sudo systemctl restart agenticai`
3. Check: each of the 7 URLs returns 200; `/sitemap-core.xml` lists them; `/gurugram` 301s to `/gurgaon`
4. Validate one service page and one city page in Google's Rich Results Test
5. Search Console: submit `sitemap.xml`; request indexing for the 7 URLs. Ping IndexNow (key already in `static/`)

## 5. Business continuity, fallback, rollback

- **Blast radius:** new routes and one new template. Existing pages only gained links.
- **Fallback:** if a landing page errors, delete its route in `app.py`; the rest of the site is untouched.
- **Rollback:** `git revert <merge commit>` then `sudo systemctl restart agenticai`. The redirects go with it.
- **Content risk:** every claim is in `landing.py`. Fix the text there and restart; schema updates with it.

## 6. Changelog entry

```
[2026-12-01] Added 3 service pages (custom ERP/CRM from ₹35,000, WhatsApp ERP
  suite, AI agents & RPA) and 4 Delhi NCR pages (/delhi-ncr, /faridabad,
  /gurgaon, /noida), all from landing.py + templates/landing.html with
  generated JSON-LD (Service/Offer, ProfessionalService, FAQPage, Speakable).
  Footer links on 14 templates, services hub link strip, llms.txt key facts,
  llms-full.txt regenerator, sitemap real lastmod, 4 redirects, 8 tests.
  Deployed via: Flask routes on main.
  Rollback: git revert the merge commit, restart agenticai.
```

System register row (`agenticai-dashboard/docs/SYSTEM_REGISTER.md` §10):
`2026-12-01 | agenticaiautomation.co | +7 landing pages, llms.txt facts, sitemap lastmod | no new credentials | security: unchanged`

## 7. Owner answers applied (2026-12-01)

- Sizes: S ₹35,000 (20 working days, if owner inputs arrive), M ₹80,000, L ₹1,30,000, XL ₹3,00,000
- Crane-manufacturer ERP mention: approved
- Site visits across NCR for scoping: confirmed
- Named builds shown on pages (`landing.CLIENT_BUILDS`): Khushi Diagnostic Centre (Ahmedabad), EuroNex Automotive (Quebec), Lettstart Design, Haus Infra Engineering
- Founder published: `Person` node (`/#founder`) in landing pages and as `founder` in the Organization schema
- Frappe/ERPNext: not mentioned. ERP page now describes the tailored layer: works with existing ERP and Tally, vendor payments and invoices, daily WhatsApp/email action items, mobile insights

## 8. Resolved 2026-12-01 (second round)

- Founder: Jai Bhagwan, LinkedIn https://www.linkedin.com/in/jai-bhagwan-rpa/ (Person schema with sameAs + visible "Who you work with" line on all 7 pages)
- Diagnostic client: Khushi Diagnostic Centre, Ahmedabad (khushidiagnosticcentre.com), linked from the builds list
- Lettstart Design: confirmed independent client

## 9. Still open

1. Review quotes: drafts written for the 4 owners. Each goes live only after the owner replies "OK" to the exact wording (WhatsApp is fine); keep that reply as the record. Then add to `landing.REVIEWS`.
2. `/portfolio` still names "Kaushik Diagnostics". Confirm whether that is a different client or should read Khushi Diagnostic Centre.
