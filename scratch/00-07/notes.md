# Phase 00, Lesson 07 — Docker for AI

## Setup & Environment Hygiene
- Installed native Docker Engine (`29.10.2`) and Docker Compose plugin (`v5.8.1`) directly inside WSL 2 Ubuntu-24.04 (`systemd` active) from Docker's official `noble` APT repo.
- Skipped Docker Desktop on Windows and NVIDIA Container Toolkit (CPU-only host).
- Added user `charan` to the `docker` group and verified rootless CLI execution with `hello-world`.
- Set `docker.service`, `docker.socket`, and `containerd.service` to manual start after lesson completion for zero idle RAM overhead.

## Verification & Exercise Results
- **Exercise 1 (`ai-dev`):** Built official `Dockerfile` (`nvidia/cuda:12.4.1-devel-ubuntu22.04`); verified `PyTorch 2.6.0+cu124, CUDA: False` inside container with repo bind-mounted to `/workspace`.
- **Exercise 2 (Docker Compose + Qdrant):** Created CPU-only `scratch/00-07/docker-compose.yml` (`ai-dev` + `qdrant/qdrant:v1.12.5`), confirmed internal Compose DNS resolution via `curl http://qdrant:6333/collections` (`{"result":{"collections":[]},"status":"ok"}`), and tore down with `down -v`.
- **Exercise 3 (Flask + Port Mapping):** Resolved Ubuntu 22.04 `distutils`-installed `blinker 1.4` uninstall error using `--ignore-installed blinker` in `Dockerfile.flask` (`8.5s` cached rebuild). Verified `http://localhost:5000` returned `{"cuda":false,"status":"ok","torch":"2.6.0+cu124"}` with `-p 5000:5000`.
- **Exercise 4 (`devel` vs. `runtime`):** Swapped base image to `12.4.1-runtime-ubuntu22.04`; image size dropped from `21.6 GB` (`ai-dev`) to `14.3 GB` (`ai-dev-runtime`) — `7.3 GB` (`~34%`) smaller.
- **Disk Cleanup:** Pruned all multi-GB practice images and BuildKit cache after capturing measurements.
