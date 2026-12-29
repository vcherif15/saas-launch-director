"""Shared paths for the 5 s starter tests. Each starter is a complete,
runnable film: copy its folder, change the words, palette and pictures,
keep the slot timings until the gates pass. Demo products, demo data."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from core import *; from shots import *
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'examples', 'chatgpt63', 'assets') + '/'
P = os.path.join(ROOT, 'props') + '/'
