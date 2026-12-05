import os
import sys
sys.path.insert(0, os.path.abspath('../..'))

project = 'Palindrome Splitter'
author = 'Камаева Камила'
release = '1.0'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
]

html_theme = 'alabaster'
