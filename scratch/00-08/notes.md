# Phase 00, Lesson 08 — Editor Setup

## Extensions Verified
- **Windows VS Code (`1.151.1`):** Installed `ms-vscode-remote.remote-ssh` (`0.128.0`, with `remote-ssh-edit` and `remote-explorer`), `eamodio.gitlens` (`19.8.0`), alongside existing `ms-vscode-remote.remote-wsl`.
- **WSL Remote Server (`Ubuntu-24.04`):** Verified `ms-python.python`, `ms-python.vscode-pylance`, `ms-python.debugpy`, `ms-toolsai.jupyter` (+ keymap, renderers, cell-tags, slideshow), `charliermarsh.ruff`, and added `eamodio.gitlens` (`19.8.0`).
- **Formatter Hygiene:** Intentionally skipped `ms-python.black-formatter` to keep `charliermarsh.ruff` as the single Black-compatible Python formatter and linter.

## Settings & Workspace Configuration
- Merged universal AI settings into Windows User `settings.json`: `python.analysis.typeCheckingMode: "basic"`, `autoImportCompletions`, `inlayHints.functionReturnTypes`, `notebook.output.scrolling`, `notebook.output.textLineLimit: 500`, `terminal.integrated.scrollback: 10000`, and `gitlens.codeLens.enabled: false`.
- Created gitignored repo-scoped `.vscode/settings.json` pinning `${workspaceFolder}/.venv/bin/python`, Python rulers `[88, 120]`, and `files.exclude` / `search.exclude` rules.

## Verification Results
- **Exercise 3 (Pylance + Format-on-Save):** Tested with `scratch/00-08/editor_check.py` in VS Code Remote-WSL. Ruff reordered imports (`math` before `sys`) and formatted spacing on save; fixed intentional `"3"` type mismatch to `3` and confirmed runtime output `3 6.0 6.0`.
- **Exercise 4 (Remote SSH):** `Remote-SSH` extension and `OpenSSH_9.6p1` verified locally; live remote host connection deferred until a remote GPU VM is provisioned.
