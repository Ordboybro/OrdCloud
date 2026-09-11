# ☁️ OrdCloud

> **A polished local-first cloud-drive style file manager for Windows, built with Python and PySide6.**

[![CI](https://github.com/Ordboybro/OrdCloud/actions/workflows/ci.yml/badge.svg)](https://github.com/Ordboybro/OrdCloud/actions/workflows/ci.yml)

OrdCloud is a desktop file manager designed to feel like a modern cloud drive while keeping files **local and private**. It combines a dark cloud-style interface with real filesystem operations, a sandboxed storage area, search, favorites, recent files, drag & drop, keyboard shortcuts and cached storage analytics.

**Development status:** `v1.0 foundation`  
**Platform:** Windows  
**Language:** Russian  
**Architecture:** local-first desktop application

> There is currently no GitHub Release published for OrdCloud; the version label above describes the project stage, not a downloadable release.

---

## 👀 Preview

You do not need to clone the project blindly — this is how OrdCloud looks:

![OrdCloud interface](screenshots/1.png)

> The screenshot is stored directly in the repository. The application itself performs real local filesystem operations; the image is not a mock web page.

---

## ✨ What OrdCloud can do

### 📁 File management

- Create folders
- Upload files
- Drag & drop files into the application
- Copy / paste
- Cut / move
- Rename files and folders
- Delete through the Windows Recycle Bin
- Open files with the system default application
- Add and remove favorites
- Track recent files
- Navigate backward and forward
- Refresh the current view

### 🔎 Search and navigation

- Recursive background search
- Debounced search input
- Stale asynchronous search results are ignored
- Breadcrumb navigation
- Sidebar categories for documents, images, videos, music and archives
- List and compact views

### 📊 Storage analytics

- Configurable local storage quota
- Used/free storage calculations
- File and directory counts
- Category statistics
- Short-lived shared filesystem snapshots to avoid unnecessary rescans
- Automatic statistics-cache invalidation after mutating operations

### 🛡️ Safer storage operations

- Sandboxed paths that cannot escape `data/storage`
- Storage-root deletion and renaming are blocked
- Invalid and path-traversal names are rejected
- Symlinks are rejected for storage mutations and accounting/search
- Existing destinations are never silently overwritten
- Storage quota is checked before external files are added
- File copies use a temporary file and atomic final replacement
- Failed copy operations clean up their temporary file instead of leaving partial data behind

### 🖥️ Desktop UX

- Dark cloud-drive inspired interface
- Dashboard with quick access
- Recent files table
- Storage analytics panel
- Context menus
- Tooltips and hover states
- Keyboard shortcuts
- Lightweight transitions
- Settings dialog
- Russian UI
- High-DPI aware Qt setup

---

## 🛡️ Privacy

OrdCloud is intentionally **local-first**.

- No account is required.
- No cloud API or external server is required.
- Application-managed files stay inside the local `data/storage` sandbox.
- No internet synchronization is performed.
- Task-like filesystem work such as search runs outside the Qt UI thread where appropriate.
- Unexpected uncaught GUI errors are shown to the user and the full traceback remains available in the console for debugging.

> **Important:** OrdCloud is currently a local file manager with a cloud-drive style interface. It is **not yet a real internet cloud storage service** and does not synchronize files between devices.

---

## 🧱 Architecture

OrdCloud uses a small modular architecture rather than placing all application logic in one window class.

```text
                  ┌─────────────────┐
                  │   PySide6 UI    │
                  └────────┬────────┘
                           │
                  ┌────────▼────────┐
                  │  MainWindow /   │
                  │   UI Actions    │
                  └────────┬────────┘
                           │
             ┌─────────────┴─────────────┐
             │                           │
      ┌──────▼──────┐             ┌──────▼──────┐
      │   Storage   │             │    Search   │
      │    layer    │             │    worker   │
      └──────┬──────┘             └─────────────┘
             │
      ┌──────▼──────┐
      │ data/storage│
      └─────────────┘
```

### Main layers

- `ui/` — PySide6 widgets and presentation logic.
- `modules/ui_actions.py` — user actions and application workflows.
- `modules/storage.py` — sandboxed filesystem operations, quotas and statistics.
- `modules/search_worker.py` — asynchronous recursive search.
- `modules/settings.py`, `favorites.py`, `recent.py` — local application state.
- `tests/` — automated checks for storage behavior.

---

## 🛠️ Tech stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Application language |
| PySide6 / Qt | Desktop UI |
| Send2Trash | Safe deletion to Recycle Bin |
| unittest | Automated tests |
| GitHub Actions | CI quality checks |

---

## 🚀 Installation

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/Ordboybro/OrdCloud.git
cd OrdCloud

python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

If PowerShell does not allow script activation, activation is not required:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

### Update an existing local copy

If you already cloned OrdCloud before:

```powershell
cd "C:\Users\Localroot\Desktop\Projects\OrdCloud"
git status
git pull --ff-only origin main
```

Then run the application again:

```powershell
.venv\Scripts\python.exe main.py
```

If `git status` shows your own uncommitted changes, do not blindly pull over them. Commit, stash or inspect those changes first.

---

## ⌨️ Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl+F` | Focus search |
| `Ctrl+N` | New folder |
| `Ctrl+U` | Upload files |
| `Ctrl+C` | Copy |
| `Ctrl+X` | Cut / move |
| `Ctrl+V` | Paste |
| `F2` | Rename |
| `Delete` | Move to Recycle Bin |
| `Alt+←` | Back |
| `Alt+→` | Forward |
| `F5` | Refresh |
| `Escape` | Clear selection |

---

## 🧪 Quality checks

Run the compiler check:

```powershell
python -m compileall -q main.py config.py modules ui tests
```

Run the test suite:

```powershell
python -m unittest discover -s tests -v
```

Run the application:

```powershell
python main.py
```

GitHub Actions automatically performs the project's quality checks on relevant code changes.

For contribution guidelines, see [`CONTRIBUTING.md`](CONTRIBUTING.md). Release history is tracked in [`CHANGELOG.md`](CHANGELOG.md).

---

## 📂 Project structure

```text
OrdCloud/
├── .github/
│   └── workflows/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── modules/
│   ├── clipboard.py
│   ├── favorites.py
│   ├── file_model.py
│   ├── file_operations.py
│   ├── recent.py
│   ├── search_worker.py
│   ├── settings.py
│   ├── storage.py
│   ├── storage_service.py
│   └── ui_actions.py
├── ui/
│   ├── dashboard.py
│   ├── explorer.py
│   ├── file_row.py
│   ├── file_type_icon.py
│   ├── left_menu.py
│   ├── main_window.py
│   ├── navigation.py
│   ├── right_sidebar.py
│   ├── status_bar.py
│   └── top_toolbar.py
├── resources/
│   ├── icons/
│   └── style.qss
├── screenshots/
│   └── 1.png
└── tests/
```

---

## 🗺️ Roadmap

### v1.0 — Desktop foundation

- [x] Modern cloud-drive UI
- [x] Local sandboxed storage
- [x] File management
- [x] Search
- [x] Favorites and recent files
- [x] Storage analytics
- [x] Settings
- [x] Keyboard shortcuts
- [x] Automated tests and CI
- [x] Release documentation and visible project preview
- [x] Hardened copy workflow with temporary-file cleanup

### v2.0 — Cloud edition

The future cloud edition can add a real backend without throwing away the desktop architecture:

```text
OrdCloud Desktop
       │ HTTPS
       ▼
   FastAPI API
       │
       ├── PostgreSQL
       │
       └── Object Storage
```

Possible future capabilities:

- Accounts and authentication
- Secure synchronization between devices
- Remote object storage
- Share links and permissions
- Upload/download progress
- File versioning
- Web client
- Mobile client

---

## 📄 License

OrdCloud is distributed under the MIT License. See [`LICENSE`](LICENSE).

---

## 👤 Author

**Ordboybro**

Built as a portfolio project to practice Python, PySide6, filesystem architecture, testing, Git/GitHub and software engineering.
