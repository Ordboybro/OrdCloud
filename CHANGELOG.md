# Changelog

All notable changes to OrdCloud are documented in this file.

The project follows a release-oriented changelog. Entries under Unreleased describe source changes, not a published installer.

## Unreleased — current main

- Preserve existing files until quota validation and copying have succeeded during uploads.
- Reject replacement of a directory or symbolic link with an uploaded file.
- Support creating folders directly at the storage root.
- Add regression tests for successful replacement, quota rejection, copy failure and directory preservation.

## [0.9.0] — 2026-08-23

### Added

- Atomic file-copy workflow: files are copied to a temporary file and only become visible at the final destination after a successful copy.
- Automatic temporary-file cleanup when a copy operation fails.
- Additional automated tests for atomic copy behavior, cleanup, invalid names and temporary-file collisions.

### Improved

- Destination preparation for copy and move operations is centralized in one storage-layer helper.
- Item-name validation is centralized instead of being duplicated across folder creation and rename operations.
- Destination symlink checks are stricter before storage mutations.
- README preview now uses `screenshots/1.png` directly.
- Release version updated to `0.9.0`.

### Removed

- Obsolete `screenshots/current.png` preview file.

## [0.8.0] — 2026-08-23

### Added

- Prominent screenshot preview in the README so visitors can see the application before cloning it.
- `CHANGELOG.md` for tracking release-level changes.
- `CONTRIBUTING.md` with a practical development workflow.
- Application organization domain metadata.
- User-facing handling for unexpected uncaught GUI exceptions; the traceback is still printed to the console for debugging.

### Improved

- README rewritten around the current architecture and feature set.
- Installation, update and quality-check instructions clarified.
- Project documentation now distinguishes the local-first desktop edition from the future cloud/backend edition.
- Release version updated to `0.8.0`.

## [0.7.0]

### Added

- Local sandboxed file storage.
- File creation, upload, copy, cut/move, rename and deletion workflows.
- Favorites and recent files.
- Background debounced search.
- Storage quota and cached analytics.
- Dashboard, explorer, navigation and compact/list views.
- Keyboard shortcuts.
- Settings and lightweight UI transitions.
- Automated tests and GitHub Actions quality checks.
