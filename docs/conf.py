# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "VAI OIC Knowledge Base"
copyright = "2026, Van Andel Institute Optical Imaging Core"
author = "Van Andel Institute Optical Imaging Core"

version = ""
release = ""

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx_inline_tabs",
    "sphinx_design",
    "sphinxcontrib.images",
]

# File extensions to parse
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

# General configuration
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output
html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]

html_css_files = [
    "https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,600;0,700;1,500&family=Open+Sans:wght@400;600;700&display=swap",
    "custom.css",
]

# Use the full URL only when building in CI/production, otherwise stay local
import os

BASE_SITE_URL = os.environ.get("BASE_SITE_URL", "/")

html_theme_options = {
    "github_url": "https://github.com/vaioic/",
    "use_edit_page_button": False,
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "navbar_start": ["navbar-logo"],
    "show_version_warning_banner": False,
    "secondary_sidebar_items": {
        "**": ["page-toc"],
        "index": [],
        "contact-us": [],
    },
    # Keeps navigation bounded within the active sidebar section
    "collapse_navigation": False,
    # Shows only the active section's inner pages
    "navigation_depth": 5,
    "show_nav_level": 1,
    "show_prev_next": True,
    "footer_start": ["copyright"],
    "footer_end": [],
    "logo": {
        "link": BASE_SITE_URL,
        "image_light": "logo.png",
        "image_dark": "logo.png",
    },
}

html_favicon = "_static/favicon.svg"

html_sidebars = {
    "index": [],
    "contact-us": [],
}

html_context = {
    "github_user": "vaioic",
    "github_repo": "vaioic.github.io",
    "github_version": "main",
    "doc_path": "docs",
}

nb_execution_mode = "off"


import posixpath


def _resolve_target_pagename(current_pagename: str, target_link: str) -> str:
    """Resolve a Sphinx prev/next link target into a normalized pagename."""
    clean_link = target_link.split("#", 1)[0].split("?", 1)[0]
    if not clean_link:
        return ""

    base_dir = posixpath.dirname(current_pagename)
    resolved = posixpath.normpath(posixpath.join(base_dir, clean_link))

    # Strip known HTML/directory suffixes if present
    for suffix in (".html", ".htm", ".xhtml"):
        if resolved.endswith(suffix):
            resolved = resolved[: -len(suffix)]
            break

    if resolved.endswith("/index"):
        resolved = resolved[:-6]
    elif resolved == "index":
        resolved = "index"

    return resolved.lstrip("./")


def _section_prefix(pagename: str) -> str | None:
    """Return the top-level section key for grouping prev/next navigation."""
    parts = [p for p in pagename.split("/") if p and p != "."]
    if len(parts) >= 2 and parts[0] == "software":
        return f"{parts[0]}/{parts[1]}"
    return None


def _keep_prev_next_within_section(app, pagename, templatename, context, doctree):
    """Disable prev/next on the root landing page and keep sub-sections isolated."""
    if pagename == "index":
        context["prev"] = None
        context["next"] = None
        return

    current_section = _section_prefix(pagename)
    if not current_section:
        return

    for key in ("prev", "next"):
        target = context.get(key)
        if not target or not target.get("link"):
            continue

        target_pagename = _resolve_target_pagename(pagename, target["link"])
        if _section_prefix(target_pagename) != current_section:
            context[key] = None


def setup(app):
    """Register Sphinx event hooks."""
    app.connect("html-page-context", _keep_prev_next_within_section)
