import os
import shutil

# Writes the entry image to /output/entry.png.
# Standard library only. Deterministic: copies the same file every run.
os.makedirs("/output", exist_ok=True)
shutil.copyfile("entry-source.png", "/output/entry.png")
