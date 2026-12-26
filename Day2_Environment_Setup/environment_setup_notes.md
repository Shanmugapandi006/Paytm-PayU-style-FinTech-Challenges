# Day 2 – Environment Setup and Verification

### Tools required by the challenge
- Python
- Jupyter Notebook
- Git
- A code editor such as Visual Studio Code

### Verification commands (Windows PowerShell)
```powershell
python --version
py --version
git --version
jupyter --version
```

If the `jupyter` command is not recognised, check whether Jupyter is installed in the selected Python environment. Do not write that it is installed until the command or Python import confirms it.

### Environment check script
Run:
```powershell
python Day2_Environment_Setup/environment_check.py
```

The script prints the Python version, executable path, operating system, Git availability and whether Notebook/JupyterLab packages can be imported.

### Record your actual environment
Fill in these values after running the checks:

| Item | Actual result |
|---|---|
| Python version | Record from `python --version` |
| Git version | Record from `git --version` |
| Jupyter status | Record the actual result |
| Editor | Visual Studio Code (if used) |
| Operating system | Record the actual Windows version |

### Learning note
Verifying the environment before coding helps identify missing tools and prevents confusion between different Python installations.
