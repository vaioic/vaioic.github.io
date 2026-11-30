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

html_theme_options = {
    "github_url": "https://github.com/vaioic/",
    "use_edit_page_button": False,
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "navbar_start": ["navbar-logo"],
    "show_version_warning_banner": False,
    "secondary_sidebar_items": {
        "**": ["page-toc"],
        "index": [],
    },
    # Keeps navigation bounded within the active sidebar section
    "collapse_navigation": True,
    # Shows only the active section's inner pages
    "show_nav_level": 1,
    "show_prev_next": False,
    "footer_start": ["copyright"],
    "footer_end": [],
    "logo": {
        "link": "https://vaioic.github.io",
        "image_light": "logo.png",
        "image_dark": "logo.png",
    },
}


html_context = {
    "github_user": "vaioic",
    "github_repo": "vaioic.github.io",
    "github_version": "main",
    "doc_path": "docs",
}

nb_execution_mode = "off"
