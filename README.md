# SB Tech Website

Source for [tech.sribharathi.com](https://tech.sribharathi.com) — SB Tech's corporate website, covering AI & enterprise software development services and live products.

## Stack

Static HTML5 site built on Bootstrap 5, hosted on GitHub Pages. No server-side code and no build step is required to serve the site — every page is plain, already-rendered HTML, so it works identically on GitHub Pages and with a bare local server (`python -m http.server`).

## Structure

- `index.html`, `about/`, `services/`, `products/`, `contact/` — page content, one directory per clean URL
- `_includes/header.html`, `_includes/footer.html` — the **source of truth** for the shared site header (nav) and footer
- `scripts/render_includes.py` — propagates `_includes/*.html` into every page (see below)
- `css/`, `js/`, `fonts/`, `images/`, `logo/` — site assets
- `sitemap.xml`, `robots.txt`, `404.html`, `.nojekyll`, `CNAME` — GitHub Pages / SEO configuration
- `make-time/` and `services/artificial-intelligence-machine-learning/` — redirects for renamed site pages

### Editing the shared header or footer

Each page has the header/footer content inlined between marker comments:

```html
<!-- include:header.html -->
...current header markup, kept in sync automatically...
<!-- /include:header.html -->
```

To change the header or footer everywhere:

1. Edit `_includes/header.html` or `_includes/footer.html` — never edit the markup between the markers directly in a page, it'll just get overwritten.
2. Run `python scripts/render_includes.py` from the repo root. It re-inlines the partial into every page listed in the script.
3. Commit both the `_includes/` change and the updated pages.

## Deployment

Pushing to `main` publishes directly via GitHub Pages using the `CNAME` file for the custom domain — the committed HTML is served as-is.

## Search engine optimization

- The canonical host is `https://tech.sribharathi.com/`. Keep HTTPS enabled on GitHub Pages.
- Every indexable page has a distinct title, description, canonical URL, crawl directives, social preview metadata and JSON-LD structured data.
- Update `sitemap.xml` when adding or removing a canonical page. Set its `lastmod` to the date of substantial content or structured-data changes. Keep redirects, error pages and source partials out of the sitemap.
- `robots.txt` exposes the sitemap and permits crawling of public pages, CSS, JavaScript and images. The favicon is served from `/favicon.png`.
- Keep service and product claims accurate and support them with real project examples. Add new relevant internal links when publishing new content.

### Google Search Console after deployment

1. Add the URL-prefix property `https://tech.sribharathi.com/` in [Google Search Console](https://search.google.com/search-console/).
2. Complete Google's actual ownership verification using DNS or the HTML verification file provided for the property.
3. Submit `https://tech.sribharathi.com/sitemap.xml` in the Sitemaps report.
4. Use URL Inspection to request indexing for the homepage and key service pages.
5. Review Page indexing, Performance, Core Web Vitals and structured-data reports as Google crawls the live site.

See [Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) for Google's SEO guidance.
