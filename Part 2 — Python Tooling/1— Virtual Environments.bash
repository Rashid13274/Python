# ─────────────────────────────────────────────────────────────
# VIRTUAL ENVIRONMENTS
# A venv is an isolated Python installation for ONE project.
# Without it, all projects share the same packages → conflicts.
#
# Example problem without venv:
#   Project A needs Django 3.2
#   Project B needs Django 4.2
#   You can't install both globally → venv fixes this.
# ─────────────────────────────────────────────────────────────

# ── Create a virtual environment ──────────────────────────────
python -m venv venv           # creates a 'venv' folder in current dir

# ── Activate it ───────────────────────────────────────────────
venv\Scripts\activate         # Windows CMD / PowerShell
source venv/bin/activate      # Mac / Linux

# You'll see (venv) at the start of your terminal prompt.
# ALL pip installs now go INSIDE this folder, not globally.

# ── Install packages ──────────────────────────────────────────
pip install django fastapi aiohttp

# ── Save dependencies ─────────────────────────────────────────
pip freeze > requirements.txt       # snapshot of all installed packages

# ── Deactivate ────────────────────────────────────────────────
deactivate

# ── Recreate on another machine ───────────────────────────────
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt     # installs everything from the file