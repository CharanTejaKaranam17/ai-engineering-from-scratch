# Phase 00, Lesson 11 — Linux for AI

## System Audit
- Verified all 8 recommended Ubuntu packages are installed: `build-essential`, `git`, `curl`, `wget`, `tmux`, `htop`, `unzip`, and `python3-venv`.
- Skipped installing `openssh-server` locally to maintain zero idle background services.

## Verification & Exercise Results
- **Exercise 1 (Files & Permissions):** Created 3 empty files owned by `charan` in `~/linux-practice`, verified with `ls -la`, and removed the temporary folder. Built `scratch/00-11/check_perm.sh`, reproduced `Permission denied` (`-rw-r--r--`), fixed with `chmod +x` (`-rwxr-xr-x`), and confirmed execution.
- **Exercise 2 (`htop`):** Inspected top memory processes (`unattended-upgrade-shutdown` and `systemd-journald` at ~0.2% MEM).
- **Exercise 3 (`tmux` persistence):** Ran `sleep 300` (`PID 7306`) inside session `sleep-check`, detached (`Ctrl+B d`), verified live process with `tmux ls` and `ps aux`, reattached, and terminated cleanly with `tmux kill-session`.
- **Exercise 4 (Disk & Cache):** Confirmed `/dev/sdd` at `9.2G` used / `947G` available (`1%`). Largest `~/.cache` directories: `uv` (`1.7G`), `pip` (`16M`), `huggingface` (`6.2M`).
- **Exercise 5 (`rsync` incremental check):** Local 10 MB test transferred `10,488,425 bytes` (`1.00x` speedup) on Run 1 and skipped the unchanged file on Run 2, sending `66 bytes` (`134,432.82x` speedup).
