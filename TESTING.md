Testing
=======

Quick instructions for running the test suite locally.

PowerShell (Windows, with an activated venv):

```powershell
# Activate the venv (if not already active)
.\.venv\Scripts\Activate.ps1

# Install dependencies (if not already installed)
py -m pip install -r requirements.txt

# Set PYTHONPATH and run tests
$env:PYTHONPATH = '.'; pytest -q

# Alternatively, run pytest via the venv's Python interpreter
py -m pytest -q
```

Bash / macOS / WSL:

```bash
# Activate the venv
source .venv/bin/activate

# Install dependencies
python -m pip install -r requirements.txt

# Run tests
PYTHONPATH=. pytest -q
# or
python -m pytest -q
```

Note
----
If `pytest` has trouble importing the local `minigames` package, make sure you run the commands from the project root and set `PYTHONPATH` to `.` (see examples above). The commands above were verified in this environment.
