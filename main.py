import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.makedirs("/output", exist_ok=True)
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"), "/output/entry.png")
