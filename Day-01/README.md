# Day 01 - Set Up Python, Git and a Virtual Environment

## Objective
Prepare a local Python development environment, verify Git is available, and create an isolated Python virtual environment for future internship tasks.

## 1. Check Python
Open the VS Code terminal or Command Prompt and run:

```bash
python --version
```

On Windows, if `python` is not recognised, try:

```bash
py --version
```

Install Python from https://www.python.org/downloads/ if it is not installed. On Windows, enable the option to add Python to PATH during installation.

## 2. Check Git
Run:

```bash
git --version
```

If Git is not installed, install it from https://git-scm.com/downloads and reopen the terminal.

Optional: configure the name and email used in your Git commits:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Replace the example values with your own Git identity.

## 3. Create a project folder and virtual environment
Create or open your project folder, then run:

```bash
python -m venv .venv
```

If your Windows system uses the `py` launcher instead:

```bash
py -m venv .venv
```

## 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

**Git Bash on Windows:**

```bash
source .venv/Scripts/activate
```

When activated, the terminal normally shows `(.venv)` before the prompt.

If PowerShell blocks activation, use Command Prompt or follow the Python documentation for PowerShell activation policy guidance. Do not change system-wide security settings just to activate the environment.

## 5. Verify the setup
With the virtual environment activated, run:

```bash
python --version
git --version
python setup_check.py
```

The verification script in this folder checks the Python interpreter, whether a virtual environment is active, and whether Git can be run.

## 6. Deactivate the environment
When finished, run:

```bash
deactivate
```

## Important notes
- Use a separate virtual environment for each project.
- Install project packages only after activating its environment, for example: `python -m pip install package-name`.
- Do not upload the `.venv` folder to GitHub. It is already excluded by the repository's `.gitignore`.
- Never commit passwords, API keys, access tokens, or confidential internship material.

## Task evidence
After completing the setup on your computer, record your Python version, Git version, and verification output here.

**Status:** Instructions and verification script prepared. Local setup completion should be confirmed by running the steps above.
