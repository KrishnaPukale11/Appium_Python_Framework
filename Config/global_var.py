import os
import platform

if platform.system() == "Windows":
    path_divider = "\\"
else:
    path_divider = "/"

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
SCREENSHOT_PATH = os.path.join(ROOT_DIR, f"Artefacts{path_divider}Screenshots")