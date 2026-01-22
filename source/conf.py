# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "luals mve pdflatex"
copyright = "2026, Pieter Lexis"
author = "Pieter Lexis"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_lua_ls",
]
primary_domain = "lua"

templates_path = ["_templates"]
exclude_patterns = []

latex_elements = {
    "papersize": "a4paper",
}

latex_documents = [
    ("index", "luals.tex", "luals", "No one", "manual"),
]
