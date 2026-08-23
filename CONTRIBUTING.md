# Contributing to OrdCloud

Thanks for taking an interest in the project.

OrdCloud is a local-first PySide6 desktop application, so changes should preserve three things: filesystem safety, responsive UI behavior and clear module boundaries.

## Development setup

```powershell
git clone https://github.com/Ordboybro/OrdCloud.git
cd OrdCloud
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, use the virtual environment interpreter directly:

```powershell
.venv\Scripts\python.exe main.py
```

## Before committing

Run the compiler check:

```powershell
python -m compileall -q main.py config.py modules ui tests
```

Run tests:

```powershell
python -m unittest discover -s tests -v
```

Then review your changes:

```powershell
git status
git diff
```

## Project guidelines

### Filesystem operations

- Keep operations constrained to the OrdCloud storage root.
- Do not introduce path traversal or unrestricted filesystem access.
- Do not silently overwrite existing files.
- Preserve quota checks where data enters the storage.
- Treat symlinks carefully and do not bypass existing storage safety checks.

### UI

- Keep long-running work off the Qt UI thread.
- Avoid blocking filesystem scans in paint/update paths.
- Preserve keyboard navigation and visible focus states.
- Prefer reusable UI modules over putting unrelated logic into `MainWindow`.

### Data compatibility

- Avoid breaking existing settings/favorites/recent data without a migration path.
- Do not store private user data in the repository.
- Keep generated runtime data out of Git unless it is intentionally committed as an example asset.

## Pull requests

A good change should include:

1. A clear description of the problem and solution.
2. Tests when behavior in the storage layer changes.
3. Updated documentation when installation, architecture or visible functionality changes.
4. Screenshots for meaningful UI changes when practical.
