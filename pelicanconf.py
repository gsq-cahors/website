"""Pelican configuration — GSQ site, ported from Bolt 4/5 + Solid State theme."""

AUTHOR = "Groupe Spéléologique du Quercy"
SITENAME = "Groupe Spéléologique du Quercy"   # from bolt config.yaml general/sitename
PAYOFF = "Le club Cadurciens des passionnés des cavités lotoises"  # general/payoff

# --- Copyright period shown in the footer (theme/templates/_footer.html) ----
COPYRIGHT_YEARS = "2022-2027"

PATH = "content"
THEME = "theme"

# Dev builds (plain `pelican`) use per-page relative URLs (../, ../../) so
# output/index.html can be opened straight from the filesystem. Publishing
# (publishconf.py) overrides this to False for absolute URLs.
RELATIVE_URLS = True

TIMEZONE = "Europe/Paris"
DEFAULT_LANG = "fr"

# --- Background photos ------------------------------------------------------
# Paths are relative to content/images/. Unset = theme default
# (generated placeholder for banner / page header, flat background color
# for body and footer). Per-page `Image` metadata still overrides the page header.
BANNER_BACKGROUND = "massar_bg.jpg"       # home page banner
PAGE_HEADER_BACKGROUND = "massar_bg.jpg"  # page headers without `Image`
FOOTER_BACKGROUND = "bg-footer.jpg"       # background of the footer band

# --- URLs: clean directory URLs everywhere -------------------------------
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
ARTICLE_URL = "{slug}/"
ARTICLE_SAVE_AS = "{slug}/index.html"

# --- The paginated listing "Toutes les publications" ---------------------
# Pelican's direct-template index renders all articles, paginated.
# We move it off "/" so the home page (a hidden page, template: home) owns the root.
INDEX_SAVE_AS = "publications/index.html"
INDEX_URL = "publications/"
DEFAULT_PAGINATION = 9
# Clean URLs for the listing pages: /publications/, /publications/2/, ...
# (Pelican's defaults would produce publications/index2.html.)
PAGINATION_PATTERNS = [
    (1, "{base_name}/", "{base_name}/index.html"),
    (2, "{base_name}/{number}/", "{base_name}/{number}/index.html"),
]

# --- Keep the output clean: no archives/tags/authors/feeds ---------------
DIRECT_TEMPLATES = ["index"]
FEED_ALL_ATOM = None
FEED_ALL_RSS = None
CATEGORY_FEED_ATOM = None
CATEGORY_FEED_RSS = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
TAG_FEED_ATOM = None
TAG_FEED_RSS = None
TRANSLATION_FEED_ATOM = None
TRANSLATION_FEED_RSS = None

# No per-author / per-category pages, and don't infer a category from
# content/articles/ (the site has no taxonomy).
USE_FOLDER_AS_CATEGORY = False
AUTHOR_SAVE_AS = ""
AUTHOR_URL = ""
CATEGORY_SAVE_AS = ""
CATEGORY_URL = ""

# --- Navigation (the "Menu" panel), matching the old bolt menu.yaml -------
DISPLAY_PAGES_ON_MENU = False
# Links not starting with "/" or "http" get prefixed with the page's SITEURL,
# so they stay reachable from file:// previews too (publishconf.py overrides
# this list with absolute URLs for the published site).
MENUITEMS = [
    ("Accueil", "index.html"),
    ("Espace membres", "https://cloud.groupe-speleo-quercy.fr/"),
    ("Nous contacter", "#footer"),
]

# --- Helpers --------------------------------------------------------------


def _gallery_list(value):
    """Parse Gallery metadata: one image per line, 'path | optional caption'.

    Paths are relative to content/images/. Multi-line metadata reaches the
    template as a list of strings (one per indented line).
    """
    if not value:
        return []
    lines = value if isinstance(value, list) else str(value).splitlines()
    images = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        path, _, caption = line.partition("|")
        images.append({"filename": path.strip(), "alt": caption.strip()})
    return images


JINJA_FILTERS = {"gallery_list": _gallery_list}
