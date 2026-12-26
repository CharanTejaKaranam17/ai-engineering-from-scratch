# Phase 00, Lesson 10 — Terminal & Shell

## Tooling & Shell Setup
- Verified pre-installed Ubuntu 24.04 CLI stack (`tmux 3.4`, `bc`, `rsync`, `ssh`, `scp`, `watch`, `pgrep`, `awk`, `grep`) and installed `htop 3.3.0`.
- Added a guarded `source` block in `~/.bashrc` loading `phases/00-setup-and-tooling/10-terminal-and-shell/code/shell_aliases.sh` with zero conflicts against `aiefs` / `aiefs-sync`.
- Verified `checkenv`: `Python 3.12.3`, `pip 26.3.1` (inside `.venv`), `PyTorch 2.16.0+cpu, CUDA False`.

## Verification & Exercise Results
- **Exercise 1 (`tmux`):** Started named session `practice` with 3 panes (`python3` counter, `watch -n1 date`, `htop`), detached (`Ctrl+B d`), confirmed persistence via `tmux ls` and `tmux attach -t practice`, then terminated cleanly with `tmux kill-session -t practice`.
- **Exercise 2 (Shell Aliases):** Confirmed `ta`, `tls`, `checkenv`, and `memhogs` load cleanly after `source ~/.bashrc`.
- **Exercise 3 (Piping & Redirects):** Generated 100-epoch `fake_train.log` and extracted 100 decreasing loss values (`1.0000` down to `.0100`) into `scratch/00-10/losses.txt` using `grep "loss:" | awk '{print $NF}'`.
- **Exercise 4 (SSH Config):** Configured `~/.ssh` (`700`) and `~/.ssh/config` (`600`) with `Host gpu` (`localhost`, `User charan`, `IdentityFile ~/.ssh/id_ed25519`); verified parsed config with `ssh -G gpu`.
