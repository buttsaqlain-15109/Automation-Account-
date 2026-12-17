"""Regenerate every extra page into pages/. Run: python3 content-work/sitegen/build_all.py"""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import OUT
shutil.rmtree(OUT, ignore_errors=True)
import regions, publications, services, guides
made = regions.build() + publications.build() + services.build() + guides.build()
print(len(made), 'pages')
