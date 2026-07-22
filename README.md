# My Blog Django Project

## Preview

![Project Preview](preview.png)

## Demo Video

Watch the project demo here: [Demo Video](https://drive.google.com/file/d/1xJhInlhX-_0fJLptnCzFOTXUGD1-Kj2d/view?usp=sharing)

This repository contains a Django blog application built inside the `mysite` project directory.

## What this project includes

- Django project configured with `mysite.settings`
- One app: `blog`
- PostgreSQL database backend via `django.db.backends.postgresql`
- Environment configuration using `python-decouple` and a `.env` file
- Markdown rendering for post content via `django-markdownify`
- Sitemap generation and RSS feed support
- Media uploads for post images

## Main features implemented

### Blog content management
- `Category` model for organizing posts
- `Post` model with:
  - title, slug, author, body, image, category
  - publish date, created/updated timestamps
  - draft/published status using `TextChoices`
- `Comment` model with name, email, body, created/updated timestamps, and active flag

### CRUD-style content flows
- Post list view with pagination (3 posts per page)
- Post detail view with full content display and image rendering
- Post category filtering using category slug URLs
- Search through published posts by title and body
- Comment submission form on post detail pages
- Admin interface for managing categories, posts, and comments

### Sharing and discoverability
- Post share page that builds the canonical post URL
- Share page renders social share options including email/WhatsApp/LinkedIn/copy-link behavior
- RSS feed via `blog.feeds.LatestPostsFeed`
- Sitemap generation via `blog.sitemaps.PostSitemap`

### Admin and backend support
- Custom admin registration for `Category`, `Post`, and `Comment`
- Admin list display, search, filters, and slug auto-population
- `django.contrib.sitemaps` integration
- `django.contrib.postgres` enabled for search support

## URL structure

- `/blog/` - main post listing
- `/blog/category/<category_slug>/` - posts filtered by category
- `/blog/<slug>/` - post detail page
- `/blog/search/` - search results page
- `/blog/<post_id>/comment/` - comment submission endpoint
- `/blog/<post_id>/share/` - post share page
- `/blog/feed/` - RSS feed
- `/sitemap.xml` - sitemap

## Templates and UI

The UI is built with templates under `blog/templates/blog/`.

Key templates:
- `base.html` - shared layout and navigation
- `post/list.html` - post listing page
- `post/detail.html` - individual post page with comments and similar posts
- `post/search_results.html` - search results page
- `post/share.html` - share page with generated post URL
- `post/comment.html` - comment confirmation / submission page

## Static and media files

- Static CSS and assets are served from `blog/static/`
- Uploaded post images are stored in `media/posts/YYYY/MM/DD/`
- Media serving is enabled in development when `DEBUG = True`

## Notes

- The secret key, database credentials, email credentials, and other private values are configured via `.env` and should remain private.
- There is a placeholder `blog/tests.py`, but no tests are implemented yet.
- Copy `.env.example` to `.env` and fill in your own values to run this locally.


## Running the project

1. Activate the Python virtual environment in `env/`
2. Install dependencies (if you do not already have them):
   ```bash
   pip install django==6.0.2 psycopg psycopg2-binary python-decouple markdownify
   ```
3. Ensure `.env` contains the required database and email settings
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```
6. Open the app at `http://127.0.0.1:8000/blog/`

## Summary of your work

You have built a Django blogging app with:
- post publishing and category organization
- paginated post listings
- markdown-based post rendering
- comments on posts
- a share page for generating social sharing links
- administrative management for blog content
