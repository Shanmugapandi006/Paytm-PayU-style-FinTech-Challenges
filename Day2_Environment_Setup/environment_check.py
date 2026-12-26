"""Day 2: report the Python environment available on this computer."""

import platform
import shutil
import sys

print("PAYTM FINTECH - ENVIRONMENT CHECK")
print("---------------------------------")
print("Python version:", sys.version.split()[0])
print("Python executable:", sys.executable)
print("Operating system:", platform.platform())

git_path = shutil.which("git")
print("Git executable:", git_path if git_path else "Git was not found on PATH")

try:
    import notebook
    print("Jupyter Notebook: installed")
except ImportError:
    print("Jupyter Notebook: not detected in this Python environment")

try:
    import jupyterlab
    print("JupyterLab: installed")
except ImportError:
    print("JupyterLab: not detected in this Python environment")

print("\nThis check reports what is available; it does not install software.")
