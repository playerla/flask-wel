# Sphinx configuration. Full logic lives in the source; this file
# only wires autodoc to it and reads the version from pyproject.toml,
# so each branch/tag documents its own release (dev-sse: 0.3.0.dev3).
import os
import sys
import tomllib

sys.path.insert(0, os.path.abspath('../../flask_wel'))

project = 'flask-wel'
copyright = '2019, playerla'
author = 'playerla'

with open(os.path.abspath('../../pyproject.toml'), 'rb') as f:
    release = tomllib.load(f)['project']['version']

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
]

exclude_patterns = []

html_theme = 'sphinx_rtd_theme'
root_doc = 'index'
