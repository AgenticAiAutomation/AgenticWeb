"""Landing pages (landing.py): render, schema validity, answer length, sitemap."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as site  # noqa: E402
import landing  # noqa: E402

client = site.app.test_client()


def _ld_blocks(html):
    return [json.loads(b) for b in
            re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]


def test_every_landing_page_renders_with_valid_jsonld():
    for slug, p in landing.PAGES.items():
        r = client.get(p["path"])
        assert r.status_code == 200, p["path"]
        html = r.get_data(as_text=True)
        assert "[object Object]" not in html and "{{" not in html
        blocks = _ld_blocks(html)
        assert len(blocks) >= 3, p["path"]
        types = {n["@type"] for b in blocks for n in b.get("@graph", [b])}
        assert {"Organization", "FAQPage", "BreadcrumbList", "WebPage"} <= types, (p["path"], types)
        assert p["answer"] in html
        assert html.count("<h1") == 1


def test_faq_answers_are_40_to_60_words():
    for slug, p in landing.PAGES.items():
        for f in p["faqs"]:
            n = len(f["a"].split())
            assert 40 <= n <= 60, (slug, f["q"], n)


def test_answer_blocks_are_quotable_length():
    for slug, p in landing.PAGES.items():
        assert 35 <= len(p["answer"].split()) <= 65, (slug, len(p["answer"].split()))


def test_titles_and_descriptions_fit_serp():
    for slug, p in landing.PAGES.items():
        assert len(p["title"]) <= 62, (slug, len(p["title"]))
        assert len(p["description"]) <= 165, (slug, len(p["description"]))


def test_sitemap_lists_landing_pages_with_real_dates():
    xml = client.get("/sitemap-core.xml").get_data(as_text=True)
    for p in landing.PAGES.values():
        assert f"{site.SITE['url']}{p['path']}</loc>" in xml
    assert re.search(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", xml)
    dates = dict(re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", xml))
    for path in ["/about", "/contact", "/privacy", "/terms"]:
        assert dates[site.SITE["url"] + path] == "2026-11-10", path


def test_redirects_are_single_301s():
    for src, dst in [("/gurugram", "/gurgaon"), ("/delhi", "/delhi-ncr")]:
        r = client.get(src)
        assert r.status_code == 301 and r.headers["Location"].endswith(dst)


def test_no_reviews_means_no_review_schema():
    if not landing.REVIEWS:
        for p in landing.PAGES.values():
            html = client.get(p["path"]).get_data(as_text=True)
            assert '"Review"' not in html and "AggregateRating" not in html


def test_homepage_shows_sizes_and_min_prices():
    for path in ["/services", "/"]:
        html = client.get(path).get_data(as_text=True)
        for s in landing.SIZES:
            assert s["price"] in html, path
        assert "2.5L" not in html and "15,000" not in html, path
    offers = [o for b in _ld_blocks(html) for n in b.get("@graph", [b])
              for o in n.get("hasOfferCatalog", {}).get("itemListElement", [])]
    assert len(offers) == 3
    assert all("price" not in o and o["priceSpecification"]["minPrice"] for o in offers)


def test_existing_pages_still_render():
    for path in ["/", "/services", "/about", "/contact", "/industries", "/uk",
                 "/uae", "/singapore", "/case-studies", "/portfolio",
                 "/robots.txt", "/llms.txt", "/sitemap.xml"]:
        assert client.get(path).status_code == 200, path
