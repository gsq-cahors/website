"""Publish configuration — imported by the default Makefile/Invoke tasks."""

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F401,F403

# The real site URL — overridden by the SITEURL env var when the GitHub
# Actions workflow builds (it passes the URL configured in the repo's
# Pages settings, so a custom domain works without touching this file).
SITEURL = os.environ.get("SITEURL", "https://gsq-cahors.github.io/website")

# The local-development menu items point at "/" (see pelicanconf.py) but
# GitHub Pages serves this site under the /website/ subpath, so the
# internal menu links must be prefixed with SITEURL for publishing.
MENUITEMS = [
    ("Accueil", SITEURL + "/"),
    ("Espace membres", "https://cloud.groupe-speleo-quercy.fr/"),
    ("Nous contacter", SITEURL + "/#footer"),
]

DELETE_OUTPUT_DIRECTORY = True

# Publish with absolute URLs (RELATIVE_URLS = True is the dev default in
# pelicanconf.py, for previewing output/ straight from the filesystem).
RELATIVE_URLS = False

# Feeds are disabled on this site (see pelicanconf.py)
