# SB Tech Website

Source for [tech.sribharathi.com](https://tech.sribharathi.com) — SB Tech's corporate website, covering AI & enterprise software development services and live products.

## Stack

Static HTML5 site built on Bootstrap 5 and hosted on GitHub Pages. GitHub Pages uses Jekyll to insert shared HTML at build time, so visitors and search engines receive complete HTML documents.

## Structure

- `index.html`, `about/`, `services/`, `products/`, `contact/` — page content, one directory per clean URL
- `_includes/header.html`, `_includes/footer.html` — shared site header and footer
- `scripts/render_includes.py` — optional Python-only local preview builder
- `_config.yml` — Jekyll configuration for GitHub Pages
- `css/`, `js/`, `fonts/`, `images/`, `logo/` — site assets
- `sitemap.xml`, `robots.txt`, `404.html`, `CNAME` — GitHub Pages / SEO configuration
- `make-time/` and `services/artificial-intelligence-machine-learning/` — redirects for renamed site pages

### Editing the shared header or footer

Every content page and the 404 page use Jekyll includes:

```liquid
{% include header.html %}
{% include footer.html %}
```

Edit `_includes/header.html` or `_includes/footer.html` once and GitHub Pages will apply the change to every page during its next build.

### Local preview

Build the static output and serve it using Python:

```sh
python3 scripts/render_includes.py
python3 -m http.server --directory _site
```

Open `http://localhost:8000`. Re-run the builder after changes. Alternatively, if Jekyll is installed, use `jekyll serve`.

## Deployment

GitHub Pages should use **Deploy from a branch**, with `main` and `/ (root)` as the publishing source. GitHub Pages builds the Jekyll includes automatically when the branch changes, using the existing custom domain in `CNAME`. The generated `_site/` directory is only for local preview and is ignored by Git.

## Search engine optimization

- The canonical host is `https://tech.sribharathi.com/`. Keep HTTPS enabled on GitHub Pages.
- Every indexable page has a distinct title, description, canonical URL, crawl directives, social preview metadata and JSON-LD structured data.
- Update `sitemap.xml` when adding or removing a canonical page. Set its `lastmod` to the date of substantial content or structured-data changes. Keep redirects, error pages and source partials out of the sitemap.
- `robots.txt` exposes the sitemap and permits crawling of public pages, CSS, JavaScript and images. The favicon is served from `/favicon.png`.
- Keep service and product claims accurate and support them with real project examples. Add new relevant internal links when publishing new content.
- Keep the Coimbatore office name, address, telephone and website consistent with its verified [Google Business Profile](https://business.google.com/). Update the contact page and linked organization and office structured data if these details change.

### Google Search Console after deployment

1. Add the URL-prefix property `https://tech.sribharathi.com/` in [Google Search Console](https://search.google.com/search-console/).
2. Complete Google's actual ownership verification using DNS or the HTML verification file provided for the property.
3. Submit `https://tech.sribharathi.com/sitemap.xml` in the Sitemaps report.
4. Use URL Inspection to request indexing for the homepage and key service pages.
5. Review Page indexing, Performance, Core Web Vitals and structured-data reports as Google crawls the live site.

See [Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) for Google's SEO guidance.
