#!/usr/bin/env python3
"""Rebuild the whole site: articles, main pages, projects, optimised images, sitemaps and metadata."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = ('build.py', 'site_pages.py', 'main_pages.py', 'patch_theme.py', 'optimise.py', 'sitemaps.py', '../seo.py', 'audit.py')
for script in STEPS:
    print(f'\n==> {script}', flush=True)
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(HERE, script)])
    if r.returncode and script != 'audit.py':
        sys.exit(r.returncode)
