# Phase 00: Setup & Tooling — Complete Fresh-Start Study Handbook

**Curriculum:** AI Engineering from Scratch  
**Target Fresh-Start Environment:** Clean WSL 2 Ubuntu 24.04 (CPU-only local machine) + Google Colab (free NVIDIA GPU)  
**Phase Status:** Solid (13 / 13 Lessons Complete) | **Date:** 2026-12-26

---

## Table of Contents
- [Layer 1: Course Map](#layer-1-course-map)
  - [Unified Phase Goal](#unified-phase-goal)
  - [Scope Boundaries](#scope-boundaries)
  - [Phase Roadmap](#phase-roadmap)
  - [Master Glossary](#master-glossary)
  - [Verified Local Baseline](#verified-local-baseline)
- [Layer 2: Fresh-Start Lesson Notes](#layer-2-fresh-start-lesson-notes)
  - [Lesson 01: Dev Environment](#phase-00-lesson-01-dev-environment)
  - [Lesson 02: Git & Collaboration](#phase-00-lesson-02-git--collaboration)
  - [Lesson 03: GPU Setup & Cloud](#phase-00-lesson-03-gpu-setup--cloud)
  - [Lesson 04: APIs & Keys](#phase-00-lesson-04-apis--keys)
  - [Lesson 05: Jupyter Notebooks](#phase-00-lesson-05-jupyter-notebooks)
  - [Lesson 06: Python Environments](#phase-00-lesson-06-python-environments)
  - [Lesson 07: Docker for AI](#phase-00-lesson-07-docker-for-ai)
  - [Lesson 08: Editor Setup](#phase-00-lesson-08-editor-setup)
  - [Lesson 09: Data Management](#phase-00-lesson-09-data-management)
  - [Lesson 10: Terminal & Shell](#phase-00-lesson-10-terminal--shell)
  - [Lesson 11: Linux for AI](#phase-00-lesson-11-linux-for-ai)
  - [Lesson 12: Debugging & Profiling](#phase-00-lesson-12-debugging--profiling)
  - [Lesson 13: Python for AI Engineering](#phase-00-lesson-13-python-for-ai-engineering)

---

# Layer 1: Course Map

## Unified Phase Goal
Build a reproducible, isolated, and cleanly instrumented AI engineering workspace on Linux so you can manage environments, move data, debug silent training failures, and run fast Python code without fighting tooling in later math and modeling phases. By the end of Phase 00, you can spin up a fresh project from scratch, keep secrets and artifacts out of Git, profile CPU/memory bottlenecks, and move smoothly between local WSL 2 CPU runs and remote/cloud GPUs.

## Scope Boundaries
To prevent tooling rabbit holes from stalling progress toward linear algebra, calculus, and neural networks, Phase 00 intentionally skips:
* **Local NVIDIA/CUDA driver & container-toolkit troubleshooting** on CPU-only laptops (offloaded to Google Colab until a local or cloud NVIDIA GPU is provisioned).
* **Production DevOps & orchestration:** Kubernetes, Terraform, CI/CD pipelines, multi-node distributed training, and cloud IAM/billing architecture.
* **Paid live LLM API calls:** Live paid Anthropic/OpenAI completions are deferred until Phase 11; Phase 00 verifies secret hygiene, mock execution, and error handling (`HTTP 401`) only.
* **Heavyweight IDE/desktop bloat:** Docker Desktop for Windows, redundant formatters alongside Ruff, and always-on background daemons (`docker.service`, `openssh-server`).
* **Deep Bash scripting or Unix history:** Only the daily shell, process, permission, and networking primitives required on a remote Linux GPU box.

## Phase Roadmap

| Lesson # | Topic | Core Goal | Status | Section Link |
|---|---|---|---|---|
| **01** | Dev Environment | Verify core runtimes (Python, Node, Git), clone the repository cleanly, and run your first local scripts. | Solid | [Lesson 01](#phase-00-lesson-01-dev-environment) |
| **02** | Git & Collaboration | Isolate personal progress on a dedicated branch and configure `.gitignore` to keep checkpoints, logs, and datasets out of Git. | Solid | [Lesson 02](#phase-00-lesson-02-git--collaboration) |
| **03** | GPU Setup & Cloud | Inspect local vs. cloud hardware, estimate fp16 VRAM model capacity, and benchmark CPU vs. GPU matrix multiplication. | Solid | [Lesson 03](#phase-00-lesson-03-gpu-setup--cloud) |
| **04** | APIs & Keys | Manage API credentials safely with `.env` files, compare SDK vs. raw HTTP calls, and handle authentication errors (`401`). | Solid | [Lesson 04](#phase-00-lesson-04-apis--keys) |
| **05** | Jupyter Notebooks | Run JupyterLab and VS Code notebooks cleanly on a project `.venv` kernel, benchmark with `%timeit`, and execute in Google Colab. | Solid | [Lesson 05](#phase-00-lesson-05-jupyter-notebooks) |
| **06** | Python Environments | Isolate dependencies per project with `uv`, pin reproducible stacks via `pyproject.toml`/`uv.lock`, and keep system Python clean. | Solid | [Lesson 06](#phase-00-lesson-06-python-environments) |
| **07** | Docker for AI | Containerize AI code natively in Linux, network services with Compose, map ports, and reduce image bloat (`devel` vs. `runtime`). | Solid | [Lesson 07](#phase-00-lesson-07-docker-for-ai) |
| **08** | Editor Setup | Configure VS Code Remote-WSL, Pylance type checking, Ruff format-on-save, GitLens, and Remote-SSH for remote GPU boxes. | Solid | [Lesson 08](#phase-00-lesson-08-editor-setup) |
| **09** | Data Management | Load and stream Hugging Face datasets without filling disk, benchmark CSV/JSON/Parquet sizes, and build seeded splits. | Solid | [Lesson 09](#phase-00-lesson-09-data-management) |
| **10** | Terminal & Shell | Filter training logs with pipes/redirects, run persistent multi-pane `tmux` sessions, wire up AI shell aliases, and configure SSH. | Solid | [Lesson 10](#phase-00-lesson-10-terminal--shell) |
| **11** | Linux for AI | Operate confidently on headless Ubuntu: filesystem layout, `chmod +x` permissions, `apt`, `htop`, disk/cache audits, and `rsync`. | Solid | [Lesson 11](#phase-00-lesson-11-linux-for-ai) |
| **12** | Debugging & Profiling | Catch silent AI bugs (shape mismatches, NaN loss, leakage) using hooks, `breakpoint()`, `cProfile`, `tracemalloc`, and TensorBoard. | Solid | [Lesson 12](#phase-00-lesson-12-debugging--profiling) |
| **13** | Python for AI Engineering | Master core course Python idioms, prevent mutable/generator traps, stream data with minimal RAM, and vectorize math with NumPy. | Solid | [Lesson 13](#phase-00-lesson-13-python-for-ai-engineering) |

## Master Glossary

| Term | Plain-Language Definition | Introduced |
|---|---|---|
| **Virtual Environment (`.venv`)** | An isolated directory holding a project's own Python interpreter and packages so projects never conflict with each other or the OS. | L01, L06 |
| **`.gitignore`** | A tracked config file telling Git which local artifacts (`.env`, `.venv/`, logs, model weights) to never commit. | L02 |
| **VRAM** | High-speed memory on a GPU that stores model weights, gradients, optimizer states, and activations during training or inference. | L03 |
| **FP32 / FP16** | Floating-point number formats using 4 bytes (32-bit) or 2 bytes (16-bit) per parameter, directly determining memory footprint and speed. | L03 |
| **Environment Variable / `.env`** | Key-value configuration injected at runtime from the OS or an untracked `.env` file so API keys stay out of source code. | L04 |
| **HTTP 401 (Unauthorized)** | The standard API error status returned when credentials are missing, malformed, or rejected by the server. | L04 |
| **Kernel (Jupyter)** | The stateful background Python process that executes notebook cells and holds variables in memory until restarted. | L05 |
| **Lockfile (`uv.lock`)** | A machine-generated manifest pinning exact resolved versions and hashes for every direct and transitive dependency. | L06 |
| **PEP 668 (`EXTERNALLY-MANAGED`)** | A Debian/Ubuntu safeguard that blocks global `pip` installs from overwriting OS-managed Python packages. | L06 |
| **Container Image vs. Container** | An image is a read-only filesystem blueprint (`Dockerfile` output); a container is a live, isolated running instance of that image. | L07 |
| **Bind Mount (`-v`)** | A live mapping between a host directory and a container path so code edits persist after the container stops. | L07 |
| **Static Type Checker (Pylance)** | An editor analysis engine that flags type mismatches and missing imports from type hints before you run the script. | L08 |
| **Parquet** | A compressed, columnar binary file format that stores tabular data smaller and loads faster than CSV or JSON. | L09 |
| **Streaming Dataset** | An iterable data pipeline that fetches examples over the network on demand instead of downloading the entire corpus to disk first. | L09 |
| **Data Leakage** | Contamination where test-set rows or test-set statistics (like mean/std) influence training, producing artificially inflated accuracy. | L09, L12, L13 |
| **Pipe (`\|`) & Redirects (`>`, `2>&1`)** | Shell operators that pass one command's stdout into another's stdin or route stdout and stderr into log files. | L10 |
| **`tmux` (Terminal Multiplexer)** | A tool that runs persistent multi-pane terminal sessions that survive SSH disconnects or closed windows (`detach` / `attach`). | L10, L11 |
| **SSH Port Forwarding (`-L`)** | An encrypted tunnel mapping a port on a remote GPU server (such as Jupyter `8888` or TensorBoard `6006`) to your local browser. | L10 |
| **Execute Bit (`chmod +x`)** | The Linux file permission flag required before the shell will run a script directly rather than throwing `Permission denied`. | L11 |
| **`rsync`** | A file-transfer tool that compares source and destination metadata/blocks and transfers only changed bytes across runs. | L11 |
| **`cProfile` & `tracemalloc`** | Python standard-library profilers measuring per-function execution time (`cProfile`) and Python-heap memory allocations (`tracemalloc`). | L12 |
| **Overfitting** | A failure mode where training loss keeps falling while validation loss begins climbing because the model memorizes noise. | L12 |
| **Generator (`yield`)** | A single-pass lazy iterator that produces one item or batch on demand, keeping memory constant regardless of dataset size. | L13 |
| **Closure** | An inner function that retains variables (such as training-split means and stds) from the outer function that created it. | L13 |
| **Dataclass (`@dataclass`)** | A Python decorator that auto-generates `__init__`, `__repr__`, and `__eq__` from typed fields (and immutability with `frozen=True`). | L13 |
| **Vectorization & Broadcasting** | Executing array math in compiled C/SIMD loops over contiguous memory while automatically aligning compatible array shapes without copies. | L13 |

## Verified Local Baseline
> **Verified Local Baseline (WSL 2 Ubuntu 24.04 CPU + Google Colab GPU)**
> * **Hardware:** Windows 11 + WSL 2 `Ubuntu-24.04` (`Ubuntu 24.04.5 LTS`, `CARAXES`, Intel Core i5-1235U, `15.7 GB` RAM, CPU-only) paired with Google Colab `NVIDIA Tesla T4` (`15,360 MiB` VRAM, CUDA `13.0`, Driver `580.82.07`).
> * **Toolchains & Environment:** Project `.venv` (`Python 3.12.3`) managed by `uv 0.14.0` with `pip 26.3.1` seeded inside `.venv` (`146` compatible packages via `uv pip check`, including `torch 2.16.0+cpu`, `numpy 2.5.5`, `pandas 3.1.2`, `scikit-learn 1.10.0`, `jupyterlab 4.7.0`, `anthropic 2.25.0`, `datasets 5.2.0`, `pyarrow 27.0.0`, `tensorboard 2.22.0`); Node `v22.24.0` via `fnm`; Rust `1.101.0`; Julia `1.13.5`; native WSL Docker Engine `29.10.2` + Compose `v5.8.1` set to manual start (`inactive` when idle).
> * **Repository Hygiene:** Upstream lesson files kept untouched; personal work isolated on `my-progress` across 12 atomic commits (`981fcf284`), clean working tree, zero active background `tmux` servers.
> * **Headline Benchmarks Verified Across Phase 00:**
>   * `5000x5000` fp32 matmul: Colab Tesla T4 `0.0878s` vs. local CPU `~0.916s` (`~10.5x` faster) and Colab vCPU `1.883s` (`21.5x` faster).
>   * Docker image sizing: `12.4.1-runtime` (`14.3 GB`) vs. `12.4.1-devel` (`21.6 GB`) — `7.3 GB` (`~34%`) smaller.
>   * Dataset format & streaming: MRPC Parquet `623,303 B` (`1.5x` smaller than CSV `915,219 B`); `allenai/c4` streamed `32,054` examples in `10s` with zero full-dataset download.
>   * `rsync` incremental transfer (10 MB file): `10,488,425 B` sent on Run 1 vs. `66 B` on Run 2 (`134,432.82x` speedup).
>   * Python streaming & NumPy vectorization: `stream_records` on `200,000` CSV rows cut peak RAM by `2,069.1x` (`48.40 KB` vs. `100.15 MB`); `1024x1024` `matvec` hit `548.3x` speedup in NumPy (`0.0657 ms` vs. `36.0078 ms`).

---

# Layer 2: Fresh-Start Lesson Notes

---

## Phase 00, Lesson 01: Dev Environment
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Assemble a clean, bottom-up AI engineering workstation on a fresh Linux/WSL 2 machine so every later math, deep learning, and systems lesson runs reliably from the repository root without dependency or PATH conflicts.
* **Testable Objectives:**
  * [ ] Explain the four-layer environment stack (system foundation, package managers, language runtimes, AI/ML libraries) and why troubleshooting walks downward from the failing layer.
  * [ ] Build a fresh Python 3.12+ virtual environment using `uv` and install core numerical libraries plus the hardware-appropriate PyTorch build (CPU-only, CUDA, or Apple MPS).
  * [ ] Install and verify the supporting multi-language toolchains used across the curriculum (`Node.js`/`pnpm`, `Rust`/`cargo`, and optional `Julia`).
  * [ ] Run the route-aware preflight script (`verify.py`) from the repository root and execute a "hello world" script across all four runtimes.

### 2. Mental Model (Plain-Language Core)
An AI development environment is a four-layer stack built strictly from the bottom up: **System Foundation** (OS, shell, Git, build tools, GPU drivers), **Package Managers** (`uv`, `pnpm`, `cargo`, `juliaup`), **Language Runtimes** (Python 3.11+, Node.js 20+, Rust, Julia), and **AI/ML Libraries** (PyTorch, NumPy, Matplotlib, Jupyter). Each layer depends on the layer beneath it; when `import torch` or a CLI command fails, the broken layer is almost always below the line that threw the error, so you diagnose downward. You also never install everything upfront—start with the minimal stack required for your active route and add later tools only when a lesson asks for them.

* **Analogy:** Setting up the four-layer stack is like building a four-story house—foundation slab (OS/drivers), plumbing and wiring conduits (package managers), structural framing (runtimes), and appliances (AI libraries). If an appliance won't power on, you check the breaker panel and wiring underneath before replacing the appliance.
* **Where the analogy breaks down:** Unlike physical stories of a house, you can run dozens of isolated "appliance rooms" (virtual environments) side by side on top of a single OS foundation without rebuilding the lower layers.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **Four-Layer Stack:** Ordered dependency hierarchy (`System -> Package Managers -> Runtimes -> AI Libraries`) installed bottom-up and debugged top-down.
* **Virtual Environment (`.venv`):** A project-local folder containing its own Python interpreter and `site-packages` so upgrading a library in one project never breaks another.
* **`uv`:** A Rust-based Python package manager and virtual environment tool (10–100x faster than `pip`) that manages Python versions, `.venv` creation, and package resolution in one binary.
* **CUDA vs. MPS vs. CPU-only PyTorch:** CUDA is NVIDIA's parallel computing platform for NVIDIA GPUs (Linux/Windows); MPS (Metal Performance Shaders) is Apple Silicon's GPU backend; CPU-only wheels (`--index-url https://download.pytorch.org/whl/cpu`) avoid multi-GB CUDA downloads on laptops without an NVIDIA GPU.
* **Route Preflight (`verify.py`):** A repository-root diagnostic script that probes only the tools needed for your chosen learning route (`[PASS]`, `[FAIL]`, `[LATER]`, exiting with code `1` on any required `[FAIL]`).

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04 — CPU-Only Local + Colab GPU)
Run all steps from a clean WSL 2 Ubuntu 24.04 shell (installing WSL 2 first from Windows PowerShell via `wsl --install -d Ubuntu-24.04` if starting on a brand-new Windows PC).

1. **Layer 1 — Install System Foundation Tools:**
   ```bash
   sudo apt update && sudo apt install -y build-essential git curl wget unzip python3-venv python3-dev
   ```
   *Verification:* `git --version && gcc --version && unzip -v | head -n 1` all resolve under `/usr/bin/`.

2. **Clone the Course Repository & Enter the Repo Root:**
   ```bash
   mkdir -p ~/projects && cd ~/projects
   git clone https://github.com/rohitg00/ai-engineering-from-scratch.git
   cd ai-engineering-from-scratch
   ```
   *(If you forked the repo on GitHub—covered in Lesson 02—clone your fork URL instead.)*
   *Verification:* `ls README.md phases/` confirms you are at the repository root.

3. **Layer 2 & 3 (Python) — Install `uv`, Python 3.12, and Create `.venv`:**
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   exec bash
   cd ~/projects/ai-engineering-from-scratch
   uv python install 3.12
   uv venv --python 3.12
   source .venv/bin/activate
   ```
   *Verification:* `which python3` prints `.../ai-engineering-from-scratch/.venv/bin/python3` (never `/usr/bin/python3`).

4. **Layer 4 (AI/ML Libraries) — Install Core Packages & Hardware-Matched PyTorch:**
   ```bash
   uv pip install numpy matplotlib jupyter
   ```
   Then choose the **single** PyTorch command matching your hardware:
   * **CPU-only Linux / WSL 2 (recommended for laptops without an NVIDIA GPU):**
     ```bash
     uv pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
     ```
   * **Linux / Windows with an NVIDIA GPU** (confirm driver CUDA via `nvidia-smi` first; PyTorch CUDA must be `<=` driver CUDA):
     ```bash
     uv pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
     ```
   * **macOS Apple Silicon (M1–M4):** Install the plain build (`uv pip install torch torchvision torchaudio`) for MPS support—never pass `--index-url .../cuXXX`.

   *Verification:*
   ```bash
   python3 -c "import sys, numpy as np, torch; print('Python:', sys.version.split()[0], '| NumPy:', np.__version__, '| Torch:', torch.__version__, '| CUDA:', torch.cuda.is_available(), '| MPS:', torch.backends.mps.is_available())"
   ```

5. **Supporting Runtimes (Optional Now, Required for Later Phases):**
   * **Node.js 22 + `pnpm` (Phases 13–17, TypeScript):**
     ```bash
     curl -fsSL https://fnm.vercel.app/install | bash
     exec bash
     fnm install 22 && fnm use 22
     npm install -g pnpm
     node -e "console.log('Node', process.version)"
     ```
   * **Rust + `cargo` (Phases 12, 15–17, systems/inference):**
     ```bash
     curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
     exec bash
     rustc --version && cargo --version
     ```
   * **Julia (Phase 1 math, optional):**
     ```bash
     curl -fsSL https://install.julialang.org | sh
     exec bash
     julia -e 'println("Julia ", VERSION)'
     ```
   *(Shell hygiene rule: after any installer edits `~/.bashrc`, run `exec bash` **before** re-activating `.venv` so stale `_OLD_VIRTUAL_PATH` snapshots do not hide newly installed Linux binaries or fall back to Windows `/mnt/c/...` paths.)*

6. **Run the Route Preflight from the Repository Root:**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   source .venv/bin/activate
   python3 phases/00-setup-and-tooling/01-dev-environment/code/verify.py --route beginner --show-later
   ```
   Optional multi-language verifier checks:
   ```bash
   npx --yes tsx phases/00-setup-and-tooling/01-dev-environment/code/verify.ts
   rustc phases/00-setup-and-tooling/01-dev-environment/code/main.rs -o /tmp/aiefs-lesson-main && /tmp/aiefs-lesson-main
   ```
   *Verification:* Required probes print `[PASS]` and `verify.py` exits with code `0`.

#### Worked Example: Four-Language Smoke Test (Exercise 3)
```bash
mkdir -p scratch/00-01
printf 'print("Hello from Python")\n' > scratch/00-01/hello.py
printf 'const msg: string = "Hello from TypeScript";\nconsole.log(msg);\n' > scratch/00-01/hello.ts
printf 'fn main() {\n    println!("Hello from Rust");\n}\n' > scratch/00-01/hello.rs
printf 'println("Hello from Julia")\n' > scratch/00-01/hello.jl

python3 scratch/00-01/hello.py
npx --yes tsx scratch/00-01/hello.ts
rustc scratch/00-01/hello.rs -o /tmp/hello_rs && /tmp/hello_rs && rm -f /tmp/hello_rs
julia scratch/00-01/hello.jl
```

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| `ModuleNotFoundError` right after installing packages | `.venv` is not active, or packages were installed globally into `/usr/bin/python` | Run `source .venv/bin/activate`, verify `which python3` points into `.venv/bin/`, then reinstall with `uv pip install` |
| `torch.cuda.is_available()` returns `False` on an NVIDIA machine | PyTorch's compiled CUDA version exceeds the host GPU driver's CUDA version | Compare `nvidia-smi` vs. `torch.version.cuda`; install a PyTorch wheel with CUDA `<=` driver CUDA |
| PyTorch install fails on macOS Apple Silicon | Passing Linux/Windows `--index-url .../cuXXX` wheels (no CUDA exists on macOS) | Install plain `uv pip install torch torchvision torchaudio` and check `torch.backends.mps.is_available()` |
| `Not installing fnm due to missing dependencies.` on Ubuntu/WSL 2 | `unzip` was not installed in Layer 1 | Run `sudo apt install -y unzip`, then re-run the `fnm` installer |
| `Cannot install under Rosetta 2` on Apple Silicon | Terminal is running under `i386` emulation while Homebrew is native `arm64` | Run `arch -arm64 brew install fnm` and wire `eval "$(fnm env --use-on-cd)"` into `~/.zshrc` |
| Newly installed Linux tool falls back to Windows `/mnt/c/...` in WSL 2 | Re-activating `.venv` inside a shell whose `~/.bashrc` was edited after initial activation | Run `exec bash` first to load updated `PATH`, then activate `.venv` |
| Lesson scripts fail with `No such file or directory` | Running commands from `~` or inside a lesson subfolder instead of the repository root | Always `cd` to the repository root (containing `README.md` and `phases/`) before running lesson commands |

### 4. Connections & Trade-offs
* **Builds on:** None (curriculum entry point).
* **Leads into:** Lesson 02 (Git & Collaboration), Lesson 03 (GPU Setup & Cloud), and Lesson 06 (Python Environments).

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **Course Runtimes** | **Python (`uv`)** — Phases 1–12 | **TypeScript (`pnpm`)** Phases 13–17; **Rust (`cargo`)** Phases 12, 15–17; **Julia (`Pkg`)** Phase 1 | Install Python + Git immediately; install Node, Rust, and Julia only when needed |
| **Preflight Scope** | `verify.py --route <name>` | Add `--show-later` flag | Use plain `--route` to avoid warning noise on day one; add `--show-later` to audit optional future runtimes |
| **PyTorch Wheel (CPU Laptop)** | `--index-url .../whl/cpu` | Default Linux PyPI wheel (bundles CUDA runtime) | Always use the CPU wheel on CPU-only laptops; offload GPU runs to Colab |

### 5. Active Recall
**Q1:** You run `python3 train.py` and hit `ModuleNotFoundError: No module named 'torch'` even though you just installed PyTorch. Using the four-layer stack mental model, what is the very first diagnostic command you run and why?
<details>
<summary>Show Answer</summary>
Run `which python3` (or `python3 -c "import sys; print(sys.executable)"`). Walking downward from the library layer to the runtime layer immediately reveals whether you are executing system `/usr/bin/python3` instead of `.venv/bin/python3`.
</details>

**Q2:** A teammate on an Apple Silicon Mac runs `uv pip install torch --index-url https://download.pytorch.org/whl/cu124`, which fails immediately. Why did it fail, what is the fix, and how do they verify GPU acceleration afterward?
<details>
<summary>Show Answer</summary>
NVIDIA CUDA wheels (`cu124`) are Linux/Windows-only and do not exist for macOS. Install the plain wheel (`uv pip install torch torchvision torchaudio`) and verify with `torch.backends.mps.is_available()` (`True`, while `torch.cuda.is_available()` is expected to be `False`).
</details>

**Q3:** Why does `verify.py` support `--route` flags instead of failing whenever any course runtime (Rust, Julia, Node, PyTorch) is missing?
<details>
<summary>Show Answer</summary>
Different routes require different starting tools (`beginner` requires only Python and Git; `ml-foundations` adds NumPy; `agent-skills` requires Python, Git, Node, and `npx`). Gating probes by route prevents learners from getting blocked on tools they will not need until many phases later.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — CPU-Only Host)**
> * **Host & OS:** Windows 11 + WSL 2 `Ubuntu 24.04.5 LTS` (`CARAXES`, Intel Core i5-1235U, `15.7 GB` RAM, CPU-only).
> * **Linux-Native Toolchains (zero `/mnt/c/...` fallbacks):** `git 2.43.0`, `gcc/g++ 13.3.0`, `make 4.3`, `unzip 6.0`, `uv 0.14.0`, Node `v22.24.0` + `npm 10.9.9` + `npx 10.9.9` + `pnpm 12.30.1` via `fnm`, `rustc 1.101.0` & `cargo 1.101.0`, and `julia 1.13.5`.
> * **Course `.venv` (`Python 3.12.3`):** `numpy 2.5.5` (`np.dot([1,2,3], [1,2,3]) == 14`), `matplotlib 3.11.2`, `jupyter 1.1.1` (`jupyterlab 4.7.0`, `notebook 7.7.0`, `ipykernel 7.4.0`), `torch 2.16.0+cpu`, `torchvision 0.29.2+cpu`, `torchaudio 2.11.1+cpu` (`CUDA: False`, `MPS: False`).
> * **Preflight & Multi-Language Checks:** `verify.py --route beginner --show-later` passed `11/11` (`2/2` required + `9/9` optional/later); `main.rs` passed `5/5` required + `3/3` optional; `verify.ts` passed `3/3` required.
> * **Artifacts:** `scratch/00-01/{hello.py, hello.ts, hello.rs, hello.jl}` verified across all 4 runtimes.

* **Fact-Check Flags:** Verify current PyTorch CUDA wheel tags at `pytorch.org` whenever setting up a fresh NVIDIA GPU host.
* **Open Questions:** When reaching Phase 12/13, confirm whether `tsx` should remain an on-demand `npx --yes tsx` invocation or be pinned inside a project-local `package.json`.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 02: Git & Collaboration
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Establish a clean, fork-based Git workflow that protects upstream curriculum files, isolates personal experiments on branches, keeps multi-gigabyte model artifacts out of version control, and lets you trace every change across 20 phases.
* **Testable Objectives:**
  * [ ] Configure Git identity, default branch, and Linux line-ending settings, then execute the daily `status` → `add` → `commit` → `push` loop.
  * [ ] Fork the course repository, wire `origin` (your fork) and `upstream` (read-only course repo), and isolate personal work on a dedicated `my-progress` branch.
  * [ ] Create and merge short-lived experiment branches without breaking `main`.
  * [ ] Configure and verify `.gitignore` rules that exclude model checkpoints (`.pt`, `.pth`, `.safetensors`) and large binaries.
  * [ ] Navigate repository history using `git log --oneline` (including path-filtered logs) and `git show --stat`.

### 2. Mental Model (Plain-Language Core)
Git moves changes across **four distinct zones**: your **Working Directory** (files on disk), the **Staging Area** (the exact snapshot you select with `git add`), your **Local Repo** (permanent commits recorded with `git commit`), and the **Remote** on GitHub (synced with `git push`, `git fetch`, and `git pull`). Underneath, Git history is a **Commit DAG** (Directed Acyclic Graph) where every commit points backward to its parent. A branch is simply a lightweight movable pointer to a commit, which is why creating a branch (`git checkout -b`) is instant and lets you test risky ideas while `main` stays untouched. For a course repo you do not own, you keep `main` as a clean mirror of `upstream/main` and do all personal work on your fork's `my-progress` branch.

* **Analogy:** Git works like a photo album of engineering blueprints where the **Staging Area** is the table where you lay out only the pages you want photographed, a **Commit** is snapping the photo, and a **Branch** is placing a sticky note on a photo so you can sketch an alternate design from that exact point without erasing the master blueprint.
* **Where the analogy breaks down:** Once a multi-gigabyte binary checkpoint is committed, deleting it in a later commit does **not** shrink the repository history because the earlier commit still holds it.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **Repository (Repo):** A project directory plus its complete `.git/` version history of every tracked snapshot.
* **Staging Area (Index):** The intermediate buffer populated by `git add` that decides exactly which changes enter your next commit.
* **Commit:** An immutable snapshot of your staged project state pointing to its parent commit(s), identified by a SHA-1 hash.
* **Branch & Merge:** A lightweight movable pointer to a commit; merging combines commits from another branch into your current branch.
* **Remote (`origin` vs. `upstream`):** `origin` points to your writable GitHub fork; `upstream` points to the original course repository (fetch-only).
* **`.gitignore`:** A tracked file listing glob patterns (`*.pt`, `*.pth`, `*.safetensors`, `.venv/`, `.env`) that Git refuses to track.

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
1. **Configure Global Git Identity, Default Branch, and Linux Line Endings:**
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   git config --global init.defaultBranch main
   git config --global core.autocrlf input
   ```
2. **Fork on GitHub, Clone Your Fork (`origin`), and Add Read-Only `upstream`:**
   ```bash
   mkdir -p ~/projects && cd ~/projects
   git clone https://github.com/YOUR-USERNAME/ai-engineering-from-scratch.git
   cd ai-engineering-from-scratch
   git remote add upstream https://github.com/rohitg00/ai-engineering-from-scratch.git
   git remote set-url --push upstream DISABLED
   git remote -v
   ```
3. **Create Your Personal Progress Branch (`my-progress`):**
   ```bash
   git checkout -b my-progress
   git push -u origin my-progress
   ```
4. **Verify `.gitignore` Excludes Model Checkpoints (Exercise 2):**
   ```bash
   git check-ignore -v model.pt checkpoint.pth weights.safetensors
   ```
5. **Run the Daily Workflow & Inspect History (Exercise 3):**
   ```bash
   git status -sb
   git add scratch/00-01/
   git commit -m "Complete Phase 00 lessons 01-02: hello worlds and checkpoint ignores"
   git push origin my-progress
   git log --oneline -n 10 -- phases/00-setup-and-tooling
   git show --stat HEAD
   ```
6. **Pull Future Course Updates Cleanly (Fork Sync Pattern):**
   ```bash
   git fetch upstream
   git checkout main && git merge --ff-only upstream/main && git push origin main
   git checkout my-progress && git merge --no-edit main && git push origin my-progress
   ```

#### Worked Example: Isolated Experiment Branch & Merge
```bash
git checkout -b experiment/new-optimizer
mkdir -p scratch/00-02
printf 'print("Testing AdamW lr=1e-3")\n' > scratch/00-02/exp.py
python3 scratch/00-02/exp.py
git add scratch/00-02/exp.py
git commit -m "Test AdamW optimizer experiment"
git checkout my-progress
git merge experiment/new-optimizer
git branch -d experiment/new-optimizer
```

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| `git push` fails with `Permission denied` / `403` | Cloned upstream directly instead of your own fork | Fork on GitHub, point `origin` to your fork, keep `upstream` fetch-only with push `DISABLED` |
| Repo balloons to gigabytes | Committed `.pt`, `.pth`, `.safetensors`, datasets, or `.venv/` | Verify with `git check-ignore -v` *before* `git add`; avoid blind `git add .` |
| Constant merge conflicts when syncing upstream | Edited files inside `phases/` instead of `scratch/` | Keep upstream `phases/` untouched; work in `scratch/` on `my-progress` |
| Untracked `*:OECustomProperty` files appear in WSL `git status` | Windows Explorer/Defender inspected WSL ext4 files via `\\wsl.localhost\...` | Delete sidecar files; avoid browsing WSL paths in Explorer, or ignore `*:OECustomProperty` in `.git/info/exclude` |
| Bash scripts fail with `\r` errors in WSL | Windows CRLF (`\r\n`) line endings mixed into a Linux repo | Set `git config --global core.autocrlf input` in WSL |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01 (Dev Environment).
* **Leads into:** Lesson 04 (APIs & Keys — ignoring `.env`) and Lesson 09 (Data Management — `.gitignore` vs. Git LFS vs. DVC).

| Decision | Option A | Option B | When to Choose |
|---|---|---|---|
| **Course Repo Setup** | **Fork (`origin`) + Read-Only `upstream`** | Direct clone of upstream | Always fork so your progress backs up to GitHub while pulling upstream updates cleanly |
| **Ignore Rules** | **Repo `.gitignore`** (tracked) | **`.git/info/exclude`** (machine-local) | Use `.gitignore` for universal ignores (`*.pt`, `.venv/`, `.env`); use `.git/info/exclude` for OS-specific artifacts |
| **Git Feature Scope** | **Core loop (`clone`, `add`, `commit`, `push`, `checkout -b`, `merge`, `log`)** | `rebase`, `cherry-pick`, `submodules` | Stick to the core loop for this curriculum |

### 5. Active Recall
**Q1:** Why is adding `*.pt`, `*.pth`, and `*.safetensors` to `.gitignore` necessary even if you plan to delete old checkpoint files later?
<details>
<summary>Show Answer</summary>
Git stores every committed snapshot permanently in its commit DAG. Even if you delete a committed checkpoint in a later commit, the earlier commit still holds the multi-GB binary blob, bloating the repo and breaking pushes.
</details>

**Q2:** You cloned `rohitg00/ai-engineering-from-scratch` directly, worked through three lessons on `main`, and now `git push` fails with a permission error. What is the clean fix?
<details>
<summary>Show Answer</summary>
Fork the repository on GitHub, rename the course remote to `upstream` (`git remote rename origin upstream` and `git remote set-url --push upstream DISABLED`), add your fork as `origin`, move your commits onto `my-progress` (`git checkout -b my-progress`), and push with `git push -u origin my-progress`.
</details>

**Q3:** How can you verify—without creating temporary files—that `.gitignore` actually ignores `.pt`, `.pth`, and `.safetensors`?
<details>
<summary>Show Answer</summary>
Run `git check-ignore -v test.pt test.pth test.safetensors`. It checks each path read-only and prints the exact `.gitignore` line number that matched.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — Clean Baseline)**
> * **Git Config (`~/.gitconfig`):** `user.name=CharanTejaKaranam17`, `init.defaultbranch=main`, `core.autocrlf=input`, Windows GCM `3.1.0`.
> * **Remotes & Branches:** `origin` → personal fork (`fetch`/`push`); `upstream` → `rohitg00/...` (`fetch`), `DISABLED` (`push`). `main` mirrored `upstream/main` at `354f8e746`; first commit `ed19a5dff` pushed to `origin/my-progress`.
> * **Checkpoint Ignore Check:** `.gitignore` matched `*.pt` (line 52), `*.pth` (line 53), and `*.safetensors` (line 55).
> * **Fork-Sync Automation (`aiefs-sync`):** Verified end-to-end clean-tree check, upstream fetch, `--ff-only` main update, and merge into `my-progress`.

* **Fact-Check Flags:** Confirm GitHub's current per-file push limit (100 MB) and free Git LFS quota (1 GB) if ever versioning binaries directly.
* **Open Questions:** If Windows Defender regenerates `*:OECustomProperty` sidecars, add `*:OECustomProperty` to `.git/info/exclude`.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 03: GPU Setup & Cloud
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Verify local and cloud compute backends, understand why GPUs dramatically accelerate deep learning workloads, measure real CPU-vs-GPU matrix multiplication speedups accurately, and estimate what model sizes fit in a GPU's VRAM.
* **Testable Objectives:**
  * [ ] Explain why GPUs outperform CPUs on neural network workloads and distinguish system RAM from GPU VRAM.
  * [ ] Verify GPU availability with `nvidia-smi` and PyTorch's device API (`torch.cuda.is_available()`, `torch.backends.mps.is_available()`), writing device-agnostic PyTorch code.
  * [ ] Configure Google Colab with a free NVIDIA T4 GPU and run an accurate, synchronized `5000 x 5000` matrix multiplication benchmark.
  * [ ] Estimate the maximum fp16 model parameter count for any GPU from its total VRAM while accounting for real-world headroom.

### 2. Mental Model (Plain-Language Core)
Neural network training is dominated by massive matrix multiplications made up of thousands of independent multiply-add operations. A CPU executes chunks sequentially on a small number of general-purpose cores, whereas a GPU streams thousands of parallel math operations at once across thousands of cores—turning an 8-hour CPU epoch into roughly 10 minutes on a T4. Because a GPU uses its own dedicated memory (**VRAM**) separate from system RAM, every tensor involved in an operation must live on the same device, and VRAM strictly caps the model size and batch size you can fit. Phases 1–3 run comfortably on CPU, while GPU-heavy lessons from Phase 4 onward can be offloaded to free Google Colab T4 instances or rented cloud GPUs.

* **Analogy:** A CPU is a few master chefs chopping ingredients one bowl at a time, while a GPU is a kitchen with thousands of line cooks each making one identical cut simultaneously—and **VRAM** is the counter space inside that kitchen.
* **Where the analogy breaks down:** GPU operations are **asynchronous** with respect to Python—your script hands an order to the GPU queue and immediately moves to the next line of Python before the GPU finishes computing, so timing a GPU call without `torch.cuda.synchronize()` measures queue-submission overhead instead of actual math time.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **CUDA:** NVIDIA's parallel computing platform and API that lets frameworks like PyTorch execute matrix math across thousands of NVIDIA GPU cores.
* **VRAM (Video RAM):** Dedicated high-speed memory physically on the GPU, separate from host system RAM, holding model weights, activations, gradients, and optimizer states.
* **fp16 (Half Precision):** A 16-bit floating-point format using **2 bytes per parameter** (half the memory of default 32-bit `float32`).
* **Tensor Core:** Specialized hardware units on modern NVIDIA GPUs designed for matrix multiply-accumulate operations (4–8x faster than regular CUDA cores).
* **Asynchronous Execution & `torch.cuda.synchronize()`:** Blocks the CPU until all queued GPU kernels finish—mandatory before and after timing a GPU block.
* **Device-Agnostic Pattern:** `device = torch.device("cuda" if torch.cuda.is_available() else "cpu")` with `.to(device)` on both model and batches.

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04 CPU-Only + Google Colab GPU)
Do **not** run plain `pip install torch torchvision torchaudio` on a CPU-only Linux/WSL 2 machine (that pulls multi-GB CUDA wheels).

1. **Verify Local Hardware & Run `gpu_check.py`:**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   source .venv/bin/activate
   command -v nvidia-smi || echo "nvidia-smi not found (expected on CPU-only host)"
   python3 phases/00-setup-and-tooling/03-gpu-setup-and-cloud/code/gpu_check.py
   ```
2. **Create & Run `scratch/00-03/benchmark.py` (Run Twice: Cold vs. Steady-State):**
   ```bash
   mkdir -p scratch/00-03
   cat << 'EOF' > scratch/00-03/benchmark.py
   import time
   import torch

   device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
   print(f"PyTorch: {torch.__version__} | Device: {device}")

   if torch.cuda.is_available():
       props = torch.cuda.get_device_properties(0)
       vram_bytes = props.total_memory
       vram_gb = vram_bytes / 1e9
       vram_gib = vram_bytes / (1024 ** 3)
       max_fp16_params_b = (vram_bytes / 2) / 1e9
       usable_fp16_params_b = max_fp16_params_b * 0.75
       print(f"GPU: {props.name}")
       print(f"VRAM: {vram_gb:.2f} GB ({vram_gib:.2f} GiB)")
       print(f"Theoretical fp16 max (2 bytes/param): ~{max_fp16_params_b:.2f}B params")
       print(f"Practical inference estimate (~75% usable): ~{usable_fp16_params_b:.2f}B params")

   size = 5000
   a_cpu = torch.randn(size, size)
   b_cpu = torch.randn(size, size)

   for run in (1, 2):
       start = time.perf_counter()
       c_cpu = a_cpu @ b_cpu
       cpu_time = time.perf_counter() - start
       print(f"[Run {run}] CPU ({size}x{size}): {cpu_time:.3f}s")

       if torch.cuda.is_available():
           a_gpu = a_cpu.to("cuda")
           b_gpu = b_cpu.to("cuda")
           torch.cuda.synchronize()
           start = time.perf_counter()
           c_gpu = a_gpu @ b_gpu
           torch.cuda.synchronize()
           gpu_time = time.perf_counter() - start
           print(f"[Run {run}] GPU ({size}x{size}): {gpu_time:.4f}s | Speedup: {cpu_time / gpu_time:.1f}x")
   EOF
   python3 scratch/00-03/benchmark.py
   ```
3. **Run Identical Script on Google Colab (Free T4 GPU):**
   * Open `colab.research.google.com` → **Runtime → Change runtime type → T4 GPU → Save**.
   * Cell 1: `!nvidia-smi` (verify GPU before trusting any benchmark).
   * Cell 2: Paste and run `scratch/00-03/benchmark.py`.
   * Disconnect via **Runtime → Disconnect and delete runtime** when done.

#### Worked Example: fp16 VRAM Capacity Math
* **24 GB GPU:** Theoretical max in fp16 is $\frac{24\text{ GB}}{2\text{ bytes/param}} = 12\text{B parameters}$ (keep ~25% headroom for CUDA context, activations, and KV cache).
* **Tesla T4 (`15.64 GB` / `15,360 MiB`):** Theoretical max $\frac{15.64 \times 10^9}{2} \approx 7.82\text{B}$ parameters; practical fp16 inference ($\sim 75\%$ usable) $\approx 5.86\text{B}$ parameters; full mixed-precision training typically $\sim 1\text{B}$ or smaller unless using LoRA/QLoRA.

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| GPU benchmark looks "1000x faster" (`0.0002s`) | Omitted `torch.cuda.synchronize()` before and after timing | Wrap timed GPU blocks with `torch.cuda.synchronize()` before `start` and before `end` |
| First GPU run is slower than expected | Cold-start CUDA/cuBLAS kernel initialization | Run a warm-up pass (Run 1) and report Run 2 |
| Colab reports `CUDA available: False` | Runtime stayed on CPU or silently reset | Always run `!nvidia-smi` in Cell 1 first |
| `RuntimeError: Expected all tensors to be on the same device` | Model on `cuda` while inputs stayed on `cpu` (or vice versa) | Move both `model.to(device)` and every batch `x.to(device)` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01 (Dev Environment) and Lesson 02 (Git).
* **Leads into:** Lesson 05 (Jupyter/Colab), Lesson 07 (Docker + NVIDIA Container Toolkit), and Lesson 12 (Debugging `check_devices()`).

| Option | Typical Cost | Setup Overhead | Best For | Key Constraint |
|---|---|---|---|---|
| **Local CPU (WSL 2)** | `$0` | Already installed (`+cpu`) | Phases 1–3, tests, data prep | Too slow for deep CNNs/LLMs |
| **Google Colab (T4)** | `$0` | None | Quick GPU experiments | Ephemeral disk; ~90 min inactivity timeout |
| **Local NVIDIA GPU** | `$0` ongoing | Driver + CUDA wheel | Daily training | Fixed VRAM |
| **Cloud GPU (Lambda/RunPod/Vast.ai)** | `~$0.20–$2.00/hr` | SSH + env/Docker | Multi-hour training | Hourly billing; must stop when idle |

### 5. Active Recall
**Q1:** When benchmarking `a_gpu @ b_gpu` in PyTorch, why are **both** a warm-up run and `torch.cuda.synchronize()` necessary?
<details>
<summary>Show Answer</summary>
`torch.cuda.synchronize()` blocks Python until asynchronous GPU kernels finish so you time actual compute rather than queue launch. A warm-up run excludes one-time CUDA/cuBLAS initialization overhead from Run 2's steady-state timing.
</details>

**Q2:** Will a 12B-parameter model in fp16 fit comfortably for inference on a 24 GB VRAM GPU?
<details>
<summary>Show Answer</summary>
No. At 2 bytes/parameter, weights alone consume all 24 GB, leaving zero headroom for CUDA context, activations, and KV cache. You need a smaller model (~9B or less) or quantization.
</details>

**Q3:** Your script works on CPU but crashes on Colab with `Expected all tensors to be on the same device`. How do you fix it?
<details>
<summary>Show Answer</summary>
Define `device = torch.device("cuda" if torch.cuda.is_available() else "cpu")`, move the model via `model.to(device)`, and move every batch via `inputs, targets = inputs.to(device), targets.to(device)`.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 CPU vs. Google Colab Tesla T4)**
> * **Local WSL 2:** PyTorch `2.16.0+cpu`, `CUDA: False`, `MPS: False`, `nvidia-smi` absent.
> * **Google Colab (`!nvidia-smi`):** `NVIDIA Tesla T4`, Driver `580.82.07`, CUDA `13.0`, `15360 MiB` (`15.64 GB` / `14.56 GiB`), PyTorch `2.14.1+cu130`.
> * **`5000 x 5000` fp32 Matmul Benchmark:** Local i5-1235U Run 1 `0.905s` (`0.994s`), Run 2 `0.916s` (`0.938s`); Colab vCPU Run 1 `2.018s`, Run 2 `1.883s`; Colab Tesla T4 Run 1 `0.1330s` (`15.2x` vs. Colab CPU), Run 2 **`0.0878s`** (**`21.5x`** vs. Colab CPU, **`~10.5x`** vs. local CPU).
> * **Tesla T4 fp16 Capacity:** `~7.82B` theoretical max; `~5.86B` practical inference (`~75%` usable).
> * **Artifacts:** `scratch/00-03/benchmark.py` and `notes.md` committed (`98a36df9d`).

* **Fact-Check Flags:** Confirm current Colab free-tier GPU quotas and cloud GPU hourly pricing when reaching Phase 4+.
* **Open Questions:** In Phase 4+, compare fp32 vs. `torch.amp.autocast` fp16/bf16 matmul throughput on a Colab T4.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 04: APIs & Keys
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Master the universal request/response pattern behind every AI API, enforce strict secret hygiene so credentials never leak into Git, compare SDK abstractions against raw HTTP calls, and diagnose standard API failure modes before Phases 11–16.
* **Testable Objectives:**
  * [ ] Store and load API keys safely using environment variables and a gitignored `.env` file.
  * [ ] Make an Anthropic Messages API request using both the Python SDK and standard-library raw HTTP (`urllib.request`), plus understand the zero-dependency TypeScript `fetch` equivalent.
  * [ ] Compare SDK objects against raw JSON payloads (including error responses) to debug integration issues.
  * [ ] Diagnose and fix common API errors: `401`, `403`, `429`, `400`, `5xx`, timeouts, and connection failures.

### 2. Mental Model (Plain-Language Core)
Every AI API follows the exact same four-part HTTP pattern: an **endpoint** (URL), an **API key** (authentication header), a **request body** (JSON specifying model, token limit, and messages), and a **response body** (JSON returning generated text, stop reason, and token usage). Official SDKs are convenience wrappers over that exact HTTP `POST` request. Secret hygiene relies on **runtime secret injection**: source code committed to Git only references the variable name (`os.environ["ANTHROPIC_API_KEY"]`), while the actual secret lives only in a gitignored `.env` file or shell environment.

* **Analogy:** Calling an AI API through an SDK is like ordering through a concierge desk that fills out and mails a standardized order form (raw HTTP) on your behalf—while keeping your credit card number (API key) locked in a separate wallet (`.env`).
* **Where the analogy breaks down:** When an SDK throws an opaque error, you can drop down to the raw HTTP request to inspect exact status codes, headers, and JSON payloads directly—and every request is metered down to individual input and output tokens.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **API Key & `.env` File:** Secret credential authenticating your account and billing; stored locally in a gitignored `.env` file, never in source code.
* **Token:** Billing and context unit—input and output tokens are counted separately.
* **Rate Limit (`HTTP 429`):** Server-enforced cap on requests/tokens per minute; pause and retry with exponential backoff.
* **Anthropic Auth Headers:** Requires `x-api-key` (not `Authorization: Bearer`) plus `anthropic-version: 2023-06-01` and `Content-Type: application/json`.

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
1. **Verify `.gitignore` Protects `.env`:**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   source .venv/bin/activate
   git check-ignore -v .env .env.local
   ```
2. **Install Python Packages Strictly Inside `.venv`:**
   ```bash
   uv pip install anthropic python-dotenv
   python3 -c "import anthropic, dotenv; print('anthropic:', anthropic.__version__)"
   ```
3. **Run TypeScript `MOCK` Mode (Zero Network, Zero External npm Deps):**
   ```bash
   npx --yes tsx phases/00-setup-and-tooling/04-apis-and-keys/code/first_api_call.ts
   ```
4. **Prove `.env` Loading, `.gitignore` Protection, and `HTTP 401` Parity (No Paid Key Needed):**
   ```bash
   printf 'ANTHROPIC_API_KEY="sk-ant-dotenv-test-key"\n' > .env
   git status -sb
   npx --yes tsx phases/00-setup-and-tooling/04-apis-and-keys/code/first_api_call.ts
   rm -v .env
   ```

#### Worked Example: SDK vs. Raw HTTP vs. TypeScript on Invalid Key (`HTTP 401`)
Passing `ANTHROPIC_API_KEY="sk-ant-fake-test-key"` confirms all three clients hit the exact same server error (`authentication_error` / `invalid x-api-key`) and only differ in how they wrap it:
1. **Anthropic Python SDK:** Raises `anthropic.AuthenticationError` (`HTTP 401`) with parsed dict `e.body`.
2. **Raw Python HTTP (`urllib.request`):** Raises `urllib.error.HTTPError` (`HTTP 401 Unauthorized`) with the raw JSON byte string.
3. **TypeScript (`fetch`):** Rejects with `anthropic 401` and the identical JSON error body.

#### Silent Bugs, Edge Cases & Traps

| Symptom / Status | Root Cause | Exact Fix |
|---|---|---|
| Hardcoded key leaked into Git | Pasted key into `.py`/`.ts` and pushed | Revoke/rotate key immediately; move secrets strictly to gitignored `.env` |
| `401 Unauthorized` | Key missing, typoed, or `.env` not loaded | Check prefix safely: `echo "$ANTHROPIC_API_KEY" \| head -c 10`; verify `load_dotenv()` |
| `401` on raw HTTP to Anthropic with valid key | Sent `Authorization: Bearer` instead of `x-api-key` | Pass `"x-api-key"` and `"anthropic-version": "2023-06-01"` |
| `429 Too Many Requests` | Hit rate limit | Wait and retry with exponential backoff |
| `400 Bad Request` | Malformed JSON body or misspelled model ID | Validate `model`, `max_tokens`, `messages` against raw schema |
| `500/502/503` or `Timeout` | Server issue or long response | Retry `5xx` after a pause; lower `max_tokens` or use streaming |
| Stale shell variable overrides `.env` | Shell `export` wins over `.env` in `load_dotenv()` | Run `unset ANTHROPIC_API_KEY` when testing `.env` changes |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01 (Dev Environment) and Lesson 02 (Git `.gitignore`).
* **Leads into:** Lesson 09 (`HF_TOKEN`) and Phases 11–16 (live LLM APIs and agents).

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **API Client** | **Official SDK (`anthropic`)** | **Raw HTTP (`urllib.request` / `fetch`)** | Use SDK for daily dev; drop to raw HTTP to debug opaque failures or write zero-dep scripts |
| **Secret Storage** | **Gitignored `.env`** | **Shell `export`** | Use `.env` for persistent local dev; use inline env vars for one-off overrides |

### 5. Active Recall
**Q1:** A raw `urllib.request` POST call to Anthropic's `/v1/messages` using `"Authorization": f"Bearer {api_key}"` returns `HTTP 401`. Why, and what two headers are required instead?
<details>
<summary>Show Answer</summary>
Anthropic does not use `Authorization: Bearer`. You must pass `"x-api-key": api_key` and `"anthropic-version": "2023-06-01"`.
</details>

**Q2:** Your agent loop hits `HTTP 429`. What does it mean and how should your code respond?
<details>
<summary>Show Answer</summary>
`HTTP 429` means **Too Many Requests** (rate limited). Wait and retry with exponential backoff or reduce request frequency.
</details>

**Q3:** How do you verify `ANTHROPIC_API_KEY` is set in your terminal without printing the full secret?
<details>
<summary>Show Answer</summary>
Run `echo "$ANTHROPIC_API_KEY" | head -c 10` to inspect only the non-sensitive prefix.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — Clean Baseline)**
> * **`.venv` Packages:** `anthropic==2.25.0`, `python-dotenv==1.2.4` installed in `.venv` (root `package.json` untouched).
> * **Secret Hygiene:** `.gitignore` excluded `.env` (line 32) and `.env.local` (line 33); verified `.env` loading in Python and TypeScript while hidden from `git status -sb`, then deleted `.env`.
> * **Verification:** TypeScript `MOCK` mode returned `12 in, 28 out` tokens; Exercise 3 confirmed identical `HTTP 401` / `authentication_error` / `invalid x-api-key` payload across SDK, `urllib.request`, and `fetch`. Live paid calls deferred until Phase 11.
> * **Artifacts:** `scratch/00-04/api_calls.py` and `notes.md` committed (`687bd1ca1`).

* **Fact-Check Flags:** Confirm current default `LLM_MODEL` alias and `anthropic-version` header date when activating live calls in Phase 11.
* **Open Questions:** Inspect live `response.model_dump()` fields and SSE streaming once Phase 11 begins.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 05: Jupyter Notebooks
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Set up an interactive, reproducible notebook workflow in JupyterLab, VS Code, and Google Colab so you can rapidly inspect data, microbenchmark code, and visualize results—while knowing when to promote working code into Python scripts.
* **Testable Objectives:**
  * [ ] Install and launch JupyterLab (plus the VS Code Jupyter extension) wired cleanly to your project `.venv` kernel.
  * [ ] Use essential keyboard shortcuts and magic commands (`%timeit`, `%%time`, `%matplotlib inline`, `%who`, `%env`, `!`).
  * [ ] Apply the **"explore in notebooks, ship in scripts"** boundary.
  * [ ] Detect and prevent out-of-order execution, hidden kernel state, and accumulated RAM leaks.

### 2. Mental Model (Plain-Language Core)
A Jupyter notebook (`.ipynb`) is a JSON document of Markdown and Code cells connected to a stateful background Python process called the **kernel**. Every cell shares that single kernel, so variables stay resident in RAM between executions. The bracket counter (`[1]`, `[2]`, `[4]`) records *when* a cell ran, not *where* it sits. Running cells out of order or deleting a cell whose variable still lives in kernel memory silently breaks top-to-bottom reproducibility, making **Kernel → Restart & Run All** the only honest proof that a notebook works.

* **Analogy:** A notebook is a chemistry lab bench where every beaker stays out on the counter while you experiment in any order, whereas a `.py` script is the published protocol that must run cleanly from step 1 on an empty bench.
* **Where the analogy breaks down:** Deleted notebook cells leave invisible variables occupying gigabytes of RAM until you run `%who`, `del var; gc.collect()`, or restart the kernel.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **`.ipynb` & Kernel:** JSON notebook file + stateful background Python process holding variables in memory.
* **Modes & Shortcuts:** `Escape` (Command mode: `A`/`B` insert, `DD` delete, `M`/`Y` Markdown/Code, `Z` undo), `Enter` (Edit mode: `Tab` autocomplete, `Shift+Tab` signature), `Shift+Enter` (run and advance).
* **Magics:** `%timeit` (averages many microbenchmark loops), `%%time` (times a cell once), `%matplotlib inline`, `%who`, `%env`, and `!` (shell command).
* **Rich Display:** Bare `df` as last expression renders an HTML table; `print(df)` dumps plain text.

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04 + Google Colab)
1. **Install Jupyter & Pandas Into `.venv` and Verify Kernel:**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   source .venv/bin/activate
   uv pip install jupyter pandas
   uv pip check
   jupyter kernelspec list
   git check-ignore -v .ipynb_checkpoints/
   ```
2. **Install VS Code Jupyter Extension (Optional):**
   ```bash
   code --install-extension ms-toolsai.jupyter
   ```
3. **Run `notebook_tips.py` & Keep Repo Root Clean:**
   ```bash
   mkdir -p scratch/00-05
   python3 phases/00-setup-and-tooling/05-jupyter-notebooks/code/notebook_tips.py
   mv -v notebook_plot.png scratch/00-05/notebook_plot.png
   ```
4. **Launch JupyterLab From WSL 2:**
   ```bash
   jupyter lab --no-browser
   ```

#### Worked Example: Reproducible `%timeit` & CSV Plotting Notebook (Exercises 1 & 2)
Create `scratch/00-05/models.csv`, run `%timeit [random.random() for _ in range(100_000)]` vs. `%timeit np.random.random(100_000)`, load `models.csv` with `pd.read_csv`, plot inline, and run **Kernel → Restart Kernel and Run All Cells...**. Programmatically verify sequential execution counts `[1, 2, 3, 4, 5]` and `0` errors:
```bash
python3 -c 'import json; nb=json.load(open("scratch/00-05/lesson05_exercises.ipynb")); cs=[c for c in nb["cells"] if c["cell_type"]=="code"]; print("Counts:", [c.get("execution_count") for c in cs], "| Errors:", sum(o.get("output_type")=="error" for c in cs for o in c.get("outputs", [])))'
```

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| Works locally, crashes for others | Out-of-order execution or deleted cell state | Run **Kernel → Restart & Run All** before saving/sharing |
| RAM grows until OOM | Variables persist across cells | Check `%who`, run `del var; gc.collect()`, or restart kernel |
| Kernel dies silently | UI hides segfault/OOM error | Read the terminal where `jupyter lab` is running |
| `print(df)` shows plain text | Bypasses rich HTML hook | End cell with bare `df` |
| `ModuleNotFoundError` after install | Installed into a different Python than the kernel | Check `!which python` in a cell and install into that `.venv` |
| Colab files vanish | Ephemeral runtime (~90 min timeout) | Mount Google Drive (`drive.mount('/content/drive')`) or download |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01, Lesson 02, and Lesson 03 (Colab T4).
* **Leads into:** Lesson 06 (Python Environments) and Lesson 08 (VS Code notebook settings).

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **Notebooks vs. Scripts** | **Notebooks (`.ipynb`)** — exploration, plots, prototyping | **Scripts (`.py`)** — pipelines, reusable utilities, `if __name__ == "__main__":` | **Explore in notebooks, ship in scripts** |
| **Timing Magics** | **`%timeit`** (many loops, mean ± std) | **`%%time`** (single run, wall time) | `%timeit` for fast microbenchmarks; `%%time` for training runs |

### 5. Active Recall
**Q1:** Why is `%timeit` a poor choice for timing a 5-epoch neural network training cell, and what should you use instead?
<details>
<summary>Show Answer</summary>
`%timeit` repeats the code many times in a loop to average it. Use `%%time` to run the training cell once and report wall-clock time.
</details>

**Q2:** A teammate hits `NameError: name 'df_clean' is not defined` on cell 4 of a notebook that worked for you. What caused it and what habit prevents it?
<details>
<summary>Show Answer</summary>
Hidden kernel state or out-of-order execution. Always run **Kernel → Restart & Run All** before saving or sharing.
</details>

**Q3:** On Google Colab with a T4 GPU (`CUDA available: True`), why does `np.random.randn(10000)` run slower (`603.4 µs`) than on a modern laptop CPU (`160.7 µs`)?
<details>
<summary>Show Answer</summary>
NumPy executes strictly on the CPU (Colab's shared 2-vCPU Xeon), not on the CUDA GPU.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 + Google Colab Tesla T4)**
> * **Tooling:** `jupyter==1.1.1`, `jupyterlab==4.7.0`, `notebook==7.7.0`, `pandas==3.1.2` (`uv pip check`: `123` packages compatible); WSL VS Code `ms-toolsai.jupyter 2025.9.1`; `.gitignore` line 15 excludes `.ipynb_checkpoints/`.
> * **Official `notebook_tips.py` (Local WSL 2):** List `0.0602s` vs. NumPy `0.0051s` (`11.7x`); `randn(10000)` `160.7 µs`.
> * **Exercise 1 (`%timeit`, `N=100,000`):** List `3.98 ms ± 56 µs` vs. NumPy `456 µs ± 1.3 µs` (`~8.7x` speedup).
> * **Exercise 2:** `lesson05_exercises.ipynb` passed Restart & Run All with counts `[1, 2, 3, 4, 5]` and `0` errors.
> * **Exercise 3 (Colab T4):** `CUDA available: True` (`Tesla T4`); `notebook_tips.py` `0.2670s` vs. `0.0173s` (`15.5x`), `randn(10000)` `603.4 µs`.
> * **Artifacts:** Committed (`e1720f261`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm Colab's current inactivity timeout (90 min free tier) and `%matplotlib widget` (`ipympl`) for interactive plots.
* **Open Questions:** Decide whether to keep executed plot outputs embedded in future committed `.ipynb` files or strip them for smaller Git diffs.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 06: Python Environments
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Eliminate dependency conflicts across multi-phase AI projects by isolating every project in its own virtual environment, pinning reproducible dependency graphs with `pyproject.toml` and lockfiles, and protecting system Python from global installs.
* **Testable Objectives:**
  * [ ] Create and verify isolated Python virtual environments using `uv`, built-in `venv`, or `conda`.
  * [ ] Write a `pyproject.toml` with optional dependency groups and generate a lockfile (`uv.lock` or `requirements.lock`).
  * [ ] Diagnose and fix global installs, `pip`/`conda` mixing, unactivated environments, committed `.venv/` folders, and CUDA mismatches.
  * [ ] Apply a per-phase virtual environment strategy when phases need conflicting framework versions.

### 2. Mental Model (Plain-Language Core)
AI/ML frameworks ship compiled CUDA bindings and tight version pins, so installing globally into system Python inevitably breaks older projects. A **virtual environment** gives each project its own private interpreter path and `site-packages` folder so conflicting versions coexist cleanly. Modern Python separates intent from reproducibility: `pyproject.toml` declares human-readable dependency ranges, while a **lockfile** (`uv.lock`) pins exact resolved versions of every direct and transitive package.

* **Analogy:** System Python is a single shared spice rack; a virtual environment gives each recipe its own sealed ingredient box, `pyproject.toml` is the shopping list, and `uv.lock` is the itemized receipt listing exact brands and batch numbers.
* **Where the analogy breaks down:** Virtual environments only isolate **Python packages**—not OS-level GPU drivers or system C libraries (which require `conda` or Docker).

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **`.venv`:** Isolated project directory holding interpreter + `site-packages` (never committed to Git).
* **`pyproject.toml` & `uv.lock`:** Standard project manifest (with optional extras) + machine-generated exact dependency lockfile (always committed to Git).
* **PEP 668 (`EXTERNALLY-MANAGED`):** Ubuntu/Debian safeguard blocking global `pip`/`uv pip install --system` from breaking OS Python.
* **CUDA Version Mismatch:** `torch.version.cuda` exceeds host driver CUDA (`nvidia-smi`), causing `CUDA available: False`.

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04 — CPU-Only Local)
1. **Run `env_setup.sh` & Verify `.venv` (Exercise 1):**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   bash phases/00-setup-and-tooling/06-python-environments/code/env_setup.sh
   source .venv/bin/activate
   which python && uv pip check
   ```
   *(Optional `pip` parity inside `.venv`: `uv pip install --python .venv/bin/python pip`, or `uv venv --seed --python 3.12` for new envs—never `sudo apt install python3-pip`.)*
2. **Prove Isolation With a Second `.venv` (Exercise 2):**
   ```bash
   mkdir -p scratch/00-06/env-b
   uv venv --python 3.12 scratch/00-06/env-b/.venv
   uv pip install --python scratch/00-06/env-b/.venv/bin/python numpy==1.26.4
   python3 -c "import numpy; print('Course:', numpy.__version__)"
   scratch/00-06/env-b/.venv/bin/python -c "import numpy; print('Env B:', numpy.__version__)"
   rm -rf scratch/00-06/env-b
   ```
3. **Create a CPU-Pinned `pyproject.toml` + `uv.lock` (Exercise 3):**
   ```bash
   mkdir -p scratch/00-06/pyproject-demo
   cat << 'EOF' > scratch/00-06/pyproject-demo/pyproject.toml
   [project]
   name = "torch-anthropic-demo"
   version = "0.1.0"
   requires-python = ">=3.11"
   dependencies = ["torch>=2.3", "anthropic>=0.39"]

   [[tool.uv.index]]
   name = "pytorch-cpu"
   url = "https://download.pytorch.org/whl/cpu"
   explicit = true

   [tool.uv.sources]
   torch = [{ index = "pytorch-cpu" }]
   EOF
   (cd scratch/00-06/pyproject-demo && unset VIRTUAL_ENV && uv sync --python 3.12)
   scratch/00-06/pyproject-demo/.venv/bin/python -c "import torch, anthropic; print(torch.__version__, anthropic.__version__)"
   rm -rf scratch/00-06/pyproject-demo/.venv
   ```
4. **Observe PEP 668 Protection Safely (Exercise 4):**
   ```bash
   deactivate
   uv pip install --system six || true
   source .venv/bin/activate
   ```

#### Worked Example: Optional Dependency Extras
```toml
[project.optional-dependencies]
torch = ["torch>=2.3", "torchvision>=0.18"]
llm = ["anthropic>=0.39", "openai>=1.50"]
```
Install selectively with `uv pip install -e ".[torch]"` or compile a lockfile via `uv pip compile pyproject.toml -o requirements.lock`.

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| `Command 'pip' not found` inside `uv`-created `.venv` | `uv venv` omits `pip` by default | Use `uv pip install`, or seed strictly inside `.venv` (`uv pip install --python .venv/bin/python pip`) |
| Conda env breaks with solver conflicts | Mixed `pip install` into `conda` env | Install all `conda` packages first, `pip` packages strictly last |
| `uv sync` modifies outer `.venv` | Outer `VIRTUAL_ENV` still exported | Run `uv sync` with `unset VIRTUAL_ENV` |
| System Python imports unexpected version | `--user` install in `~/.local/lib/python3.x` shadows OS packages | Avoid `--user` installs; keep `~/.local/lib/python3.x` empty |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01, Lesson 02, and Lesson 03.
* **Leads into:** Lesson 07 (Docker for AI) and Lesson 08 (VS Code interpreter pinning).

| Manager | Best For | Trade-off |
|---|---|---|
| **`uv`** | Default for all Python AI projects | 10–100x faster, handles Python versions + lockfiles |
| **Built-in `venv`** | Environments where `uv` cannot be installed | Zero extra install, slower |
| **`conda` (Miniconda)** | Non-Python CUDA toolkits or shared HPC clusters | Heavy; never mix `pip` before `conda` |

### 5. Active Recall
**Q1:** Why does running `pip install` inside a `conda` environment frequently break it?
<details>
<summary>Show Answer</summary>
`pip` bypasses `conda`'s dependency solver, so `conda` loses track of installed packages and later upgrades create conflicts. Always install all `conda` packages first and `pip`-only packages last.
</details>

**Q2:** Why should you ignore Ubuntu's `sudo apt install python3-pip` hint when `pip` is missing inside a `uv`-created `.venv`?
<details>
<summary>Show Answer</summary>
`apt` installs a system-wide `pip` tied to `/usr/bin/python3` (blocked by PEP 668) instead of a `pip` inside `.venv`. Use `uv pip install` or seed `pip` inside `.venv` with `uv pip install --python .venv/bin/python pip`.
</details>

**Q3:** `nvidia-smi` works, yet `torch.cuda.is_available()` returns `False`. What two checks diagnose it?
<details>
<summary>Show Answer</summary>
Check `which python` (confirm `.venv`, not system Python/CPU wheel) and compare `nvidia-smi` driver CUDA against `torch.version.cuda` (PyTorch CUDA must be `<=` driver CUDA).
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — CPU-Only Host)**
> * **Exercise 1 (`env_setup.sh`):** Installed `scikit-learn==1.10.0` (+ `scipy 1.18.1`, `joblib 1.6.0`), kept `torch==2.16.0+cpu`, `uv pip check` clean (`129` packages).
> * **Exercise 2:** Course `.venv` (`numpy 2.5.5`) isolated from `env-b/.venv` (`numpy 1.26.4`).
> * **Exercise 3:** `uv sync --python 3.12` generated `143,749 B` `uv.lock` with `torch 2.16.0+cpu` and `anthropic 2.25.0`.
> * **Exercise 4:** Confirmed PEP 668 blocked `--system six`; verified `~/.local/.../six.py` shadowing and clean removal back to `/usr/lib/python3/dist-packages/six.py`.
> * **`.venv` `pip` Seeding:** Seeded `pip==26.3.1` strictly inside `.venv` (`/usr/bin/pip` remains absent).
> * **Artifacts:** Committed (`e5328d50c`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm `uv` index syntax (`[[tool.uv.index]]` / `[tool.uv.sources]`) on future major `uv` upgrades.
* **Open Questions:** Decide at which phase boundary (Phase 08 or Phase 11) to spin up a fresh per-phase `.venv`.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 07: Docker for AI
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Package Python, PyTorch, system C libraries, and CUDA toolkits into reproducible containers—and orchestrate multi-service AI stacks with persistent storage—so "works on my machine" failures disappear.
* **Testable Objectives:**
  * [ ] Explain how containers differ from virtual machines and how layered `Dockerfile` caching speeds up rebuilds.
  * [ ] Install native Docker Engine and Docker Compose on Linux/WSL 2 (plus know how NVIDIA Container Toolkit exposes GPUs on CUDA hosts).
  * [ ] Build an AI image, mount host volumes so models/code survive rebuilds, and map ports (`0.0.0.0` + `-p`).
  * [ ] Orchestrate `ai-dev` + `qdrant` over Compose's internal DNS network and compare `devel` vs. `runtime` image sizes.

### 2. Mental Model (Plain-Language Core)
**Docker** freezes an entire OS userspace, CUDA toolkit, Python runtime, and library stack into a read-only, layer-by-layer **image**, and runs it as an isolated **container** sharing the host Linux kernel so it starts in seconds. Each `Dockerfile` instruction creates a cached layer, so adding a package at the bottom rebuilds in seconds. Because containers are ephemeral, AI workflows pair immutable images with **volume mounts** (persisting multi-GB models and code on the host) and **Docker Compose** (networking services by YAML service name).

* **Analogy:** A `Dockerfile` is a recipe, an **image** is a frozen meal kit, a **container** is the running kitchen, and a **volume mount** is the walk-in pantry on the host so 14 GB ingredients survive kitchen shutdowns.
* **Where the analogy breaks down:** Containers share the host kernel (and host NVIDIA driver via NVIDIA Container Toolkit), so a container cannot invent a GPU on a CPU-only laptop.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **Image vs. Container:** Immutable layered blueprint vs. live running instance.
* **Base Images:** `devel` (includes `nvcc` compilers, larger), `runtime` (pre-built CUDA runtime, smaller), `python:3.12-slim` (minimal CPU-only).
* **Volume / Bind Mount (`-v`):** Persists host code and model weights across container restarts/rebuilds.
* **Docker Compose:** Defines multi-container stacks (`ai-dev` + `qdrant`) with automatic internal DNS (`http://qdrant:6333`).
* **NVIDIA Container Toolkit:** Linux runtime hook exposing host GPUs via `--gpus all` (skipped on CPU-only hosts).

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04 — Native Docker Engine)
1. **Verify `systemd` Is Active (`PID 1: systemd`) & Install Native Docker Engine:**
   ```bash
   ps -p 1 -o comm=
   sudo apt-get update && sudo apt-get install -y ca-certificates curl
   sudo install -m 0755 -d /etc/apt/keyrings
   sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
   sudo chmod a+r /etc/apt/keyrings/docker.asc
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] \
   https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
   sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
   sudo apt-get update
   sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
   sudo usermod -aG docker "$USER"
   ```
   Restart WSL once from Windows PowerShell (`wsl --terminate Ubuntu-24.04`), reopen WSL, and verify:
   ```bash
   docker --version && docker compose version && docker run --rm hello-world
   ```
2. **Build `ai-dev` & Verify PyTorch With Bind Mount (Exercise 1):**
   ```bash
   docker build -t ai-dev \
     -f phases/00-setup-and-tooling/07-docker-for-ai/code/Dockerfile \
     phases/00-setup-and-tooling/07-docker-for-ai/code
   docker run --rm -v "$(pwd)":/workspace ai-dev \
     python -c "import torch; print(f'PyTorch {torch.__version__}, CUDA: {torch.cuda.is_available()}')"
   ```
3. **Orchestrate `ai-dev` + `qdrant` via Compose (Exercise 2):**
   Use a CPU-only `docker-compose.yml` (omitting the NVIDIA `deploy` block), bring up with `docker compose up -d`, verify `curl -s http://qdrant:6333/collections` from inside `ai-dev`, and tear down with `docker compose down -v`.
4. **Compare `devel` vs. `runtime` (Exercise 4) & Reclaim Disk Space:**
   Swap `12.4.1-devel-ubuntu22.04` → `12.4.1-runtime-ubuntu22.04`, compare `docker images`, then prune practice images and set manual start for zero idle RAM:
   ```bash
   docker system prune -a --volumes -f && docker builder prune -a -f
   sudo systemctl disable --now docker.service docker.socket containerd.service
   ```

#### Worked Example: Flask + Cached Rebuild + Port Mapping (Exercise 3)
Append `RUN python -m pip install --no-cache-dir --ignore-installed blinker flask` and `EXPOSE 5000` to `Dockerfile.flask` (reusing layers 1–8 from cache), bind Flask to `host="0.0.0.0", port=5000`, run with `-p 5000:5000`, and query `curl -s http://localhost:5000`.

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| `localhost:5000` unreachable with `-p 5000:5000` | App bound to `127.0.0.1` inside container | Bind `host="0.0.0.0"` inside container + `-p 5000:5000` |
| 14 GB model gone after stop | Saved in ephemeral container layer | Mount `-v ~/models:/models` |
| `Cannot uninstall blinker 1.4` (`distutils`) | Ubuntu 22.04 OS-managed `python3-blinker` | Pass `--ignore-installed blinker` to `pip install` |
| `No matching distribution` for `cu124` on Mac | Docker pulled `arm64` base image | Pin `FROM --platform=linux/amd64` (or use native MPS) |
| `docker ps` permission denied after `usermod` | Shell holds old group list | Restart WSL (`wsl --terminate Ubuntu-24.04`) or re-login |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01, Lesson 03, and Lesson 06.
* **Leads into:** Lesson 11 (`systemctl` and disk audits) and Phases 13–17 (RAG + serving containers).

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **CUDA Base Images** | `devel` (`~4 GB` base, includes `nvcc`) | `runtime` (`~1.5 GB` base, no compilers) | `devel` only when compiling CUDA extensions (`flash-attn`); `runtime` for pre-built wheels |
| **Docker on WSL 2** | **Native `docker-ce` in WSL 2** | **Docker Desktop (Windows)** | Native `docker-ce` for zero idle RAM, no extra WSL distros, and Linux server parity |

### 5. Active Recall
**Q1:** A Flask app logs `Running on http://127.0.0.1:5000` inside a container started with `-p 5000:5000`, yet `curl http://localhost:5000` on the host fails. Why?
<details>
<summary>Show Answer</summary>
`127.0.0.1` inside the container is the container's own isolated loopback. The server must bind to `host="0.0.0.0"` alongside `-p 5000:5000`.
</details>

**Q2:** When should you choose `nvidia/cuda:12.4.1-devel` over `nvidia/cuda:12.4.1-runtime`?
<details>
<summary>Show Answer</summary>
Only when compiling native CUDA extensions from source (`nvcc` needed, e.g., `flash-attn`, `bitsandbytes`). Otherwise use `runtime` to save gigabytes.
</details>

**Q3:** Inside Compose's `ai-dev` container, why connect to `http://qdrant:6333` instead of `localhost:6333`?
<details>
<summary>Show Answer</summary>
`localhost` inside `ai-dev` refers to `ai-dev` itself. Docker Compose provides automatic internal DNS resolving each service by its YAML service name (`qdrant`).
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — Native Docker Engine)**
> * **Engine:** Native Docker Engine `29.10.2` + Compose `v5.8.1` (skipped Docker Desktop and NVIDIA Container Toolkit).
> * **Exercises 1–4:** Built `ai-dev` (`21.6 GB`, `PyTorch 2.6.0+cu124, CUDA: False`); verified Compose DNS `http://qdrant:6333/collections` (`status: "ok"`); fixed `blinker 1.4` with `--ignore-installed blinker` (`8.5s` cached rebuild, `200 OK` on `localhost:5000`); swapped to `runtime` (`14.3 GB` — **`7.3 GB` / `~34%` smaller**).
> * **Hygiene:** Pruned **`46.17 GB`** (`docker system df` at `0B`) and disabled `docker.service`, `docker.socket`, and `containerd.service` (`inactive`).
> * **Artifacts:** Committed (`2bac355dc`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm latest `nvidia/cuda` Ubuntu 24.04 tags and `qdrant` versions when authoring new Dockerfiles.
* **Open Questions:** Test multi-stage Docker builds in Phase 13+ to keep serving images under 1–2 GB.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 08: Editor Setup
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Configure a fast, low-friction AI development editor (VS Code with Remote-WSL and Remote-SSH) that catches type errors before running scripts, formats Python on save, keeps long logs readable, and edits remote GPU servers as if local.
* **Testable Objectives:**
  * [ ] Explain how the Language Server Protocol (LSP) powers real-time diagnostics and type checking.
  * [ ] Install essential AI extensions on the right host layer (Windows UI vs. WSL/Remote server).
  * [ ] Configure AI-specific user and repo-scoped `.vscode/settings.json`.
  * [ ] Verify live Pylance type checking and Ruff format-on-save, and prepare SSH config for Remote-SSH.

### 2. Mental Model (Plain-Language Core)
VS Code itself does not understand Python—it uses the **Language Server Protocol (LSP)** to send every edit (`didChange`) to Pylance/Pyright, which returns diagnostics drawn as squiggles and hover types. In remote workflows (WSL 2 or Remote-SSH), VS Code splits cleanly: the UI runs on your local desktop while a headless VS Code Server runs inside Linux next to your `.venv`, so autocomplete, debugging, and terminals run natively on Linux.

* **Analogy:** VS Code is a cockpit dashboard, Pylance is the flight computer scanning sensors before takeoff, and Remote-SSH/WSL is flying a remote aircraft with full telemetry streamed to your local screen.
* **Where the analogy breaks down:** Installing two competing formatters (Black + Ruff without picking one default) or installing workspace extensions on the wrong side (Windows instead of WSL) causes silent formatting or interpreter failures.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Fresh-Start Setup & Commands (Clean Windows + WSL 2 Ubuntu 24.04)
1. **Install Remote Connectors on Windows (`PowerShell`):**
   ```powershell
   code --install-extension ms-vscode-remote.remote-wsl
   code --install-extension ms-vscode-remote.remote-ssh
   ```
2. **Install Python/Notebook/Linting Extensions Inside WSL (`WSL Ubuntu-24.04`):**
   ```bash
   code --install-extension ms-python.python
   code --install-extension ms-python.vscode-pylance
   code --install-extension ms-python.debugpy
   code --install-extension ms-toolsai.jupyter
   code --install-extension charliermarsh.ruff
   code --install-extension eamodio.gitlens
   ```
3. **Merge Universal AI User Settings:** Set `"python.analysis.typeCheckingMode": "basic"`, `"editor.formatOnSave": true`, `[python]` default formatter `"charliermarsh.ruff"` (with `source.fixAll.ruff` and `source.organizeImports.ruff`), `"notebook.output.scrolling": true`, `"notebook.output.textLineLimit": 500`, `"terminal.integrated.scrollback": 10000`, and `"gitlens.codeLens.enabled": false`.
4. **Create Gitignored Repo-Scoped `.vscode/settings.json`:** Pin `"python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python"`, `"editor.rulers": [88, 120]`, and `files.exclude` / `search.exclude` for `.venv`, `__pycache__`, and `.ipynb_checkpoints`.

#### Worked Example: Verifying Pylance & Ruff (Exercise 3)
Create `scratch/00-08/editor_check.py` with unsorted imports (`sys` before `math`), cramped spacing, and an intentional type bug (`scale_loss(4.0, "3")`). Open via `code . scratch/00-08/editor_check.py`: Pylance underlines `"3"` in red, `Ctrl+S` triggers Ruff to sort imports and reformat spacing, and fixing `"3"` → `3` runs cleanly (`3 6.0 6.0`).

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| Format-on-save does nothing | Competing formatters (Black + Ruff) or invalid JSON | Pick one `[python]` default formatter (`charliermarsh.ruff`) and validate JSON |
| Pylance underlines `torch`/`numpy` | Wrong interpreter selected | Pin `${workspaceFolder}/.venv/bin/python` in `.vscode/settings.json` |
| `Ctrl+Shift+F` crawls | `.venv/` not excluded | Add `"**/.venv": true` to `search.exclude` |
| Notebook panel freezes on training logs | `notebook.output.scrolling` is off | Enable `notebook.output.scrolling` and `textLineLimit: 500` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01, Lesson 05, and Lesson 06.
* **Leads into:** Lesson 10 (SSH) and Lesson 12 (`.vscode/launch.json` for `debugpy`).

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **Python Formatting** | **Ruff alone (`charliermarsh.ruff`)** | **Black + Ruff (lint-only)** | Prefer Ruff alone for one fast Black-compatible tool with zero overlap |
| **Base Editor** | **VS Code** (or Cursor/Windsurf) | **Vim / Neovim** | Use VS Code by default; stay on Neovim only if already productive |

### 5. Active Recall
**Q1:** `python3 train.py` runs in WSL, yet VS Code underlines `import torch`. What is the cleanest permanent fix?
<details>
<summary>Show Answer</summary>
Pin `"python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python"` inside a gitignored `.vscode/settings.json` and confirm the bottom-left badge reads `WSL: Ubuntu-24.04`.
</details>

**Q2:** Why enable `python.analysis.typeCheckingMode: "basic"` and `notebook.output.scrolling: true`?
<details>
<summary>Show Answer</summary>
`basic` type checking catches wrong argument types before slow training runs; `notebook.output.scrolling` stops thousands of epoch log lines from freezing the notebook UI.
</details>

**Q3:** Why install `remote-ssh` on Windows VS Code but `pylance` and `ruff` inside WSL?
<details>
<summary>Show Answer</summary>
Remote connectors run on the local desktop UI to establish the connection, while language servers and linters must run inside the Linux environment where `.venv` and source files live.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (Windows VS Code `1.151.1` + WSL 2 Ubuntu 24.04)**
> * **Extensions:** Installed `ms-vscode-remote.remote-ssh` (`0.128.0`) + `eamodio.gitlens` (`19.8.0`) on Windows; verified `python`, `pylance`, `debugpy`, `jupyter`, `ruff`, and added `gitlens` in WSL (skipped `black-formatter` to keep Ruff as sole Python formatter).
> * **Settings & Verification:** Merged 7 AI keys into Windows User `settings.json`; created gitignored `.vscode/settings.json`. Verified `scratch/00-08/editor_check.py` (Ruff sorted imports + formatted on save; fixed `"3"` → `3`; output `3 6.0 6.0`).
> * **Artifacts:** Committed (`a28978990`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm Ruff code-action setting keys on future VS Code releases.
* **Open Questions:** Test live `Remote-SSH: Connect to Host` once a cloud GPU VM is provisioned in Phase 4+.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 09: Data Management
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Build a repeatable, storage-efficient AI data pipeline using Hugging Face `datasets` and `huggingface_hub` to load, stream, convert, cache, split, and version datasets cleanly without filling disk or polluting Git.
* **Testable Objectives:**
  * [ ] Load, inspect, stream, and cache public datasets and model files using `datasets` and `huggingface_hub`.
  * [ ] Convert datasets across CSV, JSON, and Parquet and explain trade-offs vs. Apache Arrow.
  * [ ] Create deterministic train/validation/test splits using fixed random seeds and verify integrity with row counts and fingerprints.
  * [ ] Choose `.gitignore`, Git LFS, or DVC to keep large artifacts out of Git.

### 2. Mental Model (Plain-Language Core)
Every AI experiment follows an immutable, script-driven data pipeline: **Raw Source (Hub/CSV)** → **Compressed Columnar Storage (Parquet)** → **In-Memory Zero-Copy Columnar Processing (Apache Arrow)** → **Seeded Splits (train / val / test)**. You never edit raw data in place; every transformation and split uses a fixed seed so metrics stay reproducible. Hugging Face `datasets` caches downloads under `~/.cache/huggingface/` and supports `streaming=True` for constant-memory iteration over web-scale corpora.

* **Analogy:** CSV/JSON are printed books, Parquet is compressed microfilm, Arrow is the open reading table in memory, streaming is reading pages over a document camera without storing the encyclopedia, and `.gitignore`/DVC is keeping a catalog card in Git instead of stuffing books into your notebook.
* **Where the analogy breaks down:** Seeded programmatic splits (`seed=42`) deterministically reproduce the exact same train/val/test partitions on any machine without duplicating the underlying data.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
1. **Install `datasets` and `huggingface_hub` Into `.venv`:**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   source .venv/bin/activate
   uv pip install datasets huggingface_hub
   uv pip check
   ```
2. **Verify `.gitignore` Excludes Data/Models & Run `data_utils.py`:**
   ```bash
   git check-ignore -v models/weights.safetensors data/train.parquet checkpoint.pt model.bin
   python3 phases/00-setup-and-tooling/09-data-management/code/data_utils.py
   du -sh ~/.cache/huggingface
   rm -rf /tmp/data_utils_demo
   ```

#### Worked Example: Loading, Streaming, Parquet & Seeded 70/15/15 Split (Exercises 1–4)
Using canonical Parquet-backed repo IDs (`nyu-mll/glue`, config `"mrpc"` and `allenai/c4`, config `"en"`):
* Load MRPC (`3,668` train rows) and inspect `sentence1`, `sentence2`, `label`, `idx`.
* Stream `allenai/c4` with `streaming=True` across two 10-second passes (zero full-dataset download).
* Export MRPC to `/tmp/lesson09_ex3` (CSV vs. JSON vs. Parquet), verify Parquet is `~1.5x` smaller than CSV, and reload all `3,668` rows.
* Split deterministically with `make_splits(ds, train_ratio=0.70, val_ratio=0.15, seed=42)` and verify identical first-row indices across repeated runs.

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| Disk fills instantly on web-scale dataset | Called `load_dataset()` without `streaming=True` | Pass `streaming=True` for datasets `> 5–10 GB` |
| Wrong val/test proportions on 2-stage split | Forgot second `test_size` is relative to remaining subset | For 70/15/15: cut `0.30` first, then cut that `0.30` by `0.50` |
| Metrics vary across runs | Missing fixed `seed` | Always pass `seed=42` to every split |
| Legacy dataset script error | Used short IDs (`"glue"`, `"c4"`) | Use canonical Parquet-backed IDs (`"nyu-mll/glue"`, `"allenai/c4"`) |
| Temp exports staged into Git | Wrote `.parquet`/`.csv` inside `scratch/` | Write temporary exports to `/tmp` or gitignored `data/` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 02 and Lesson 06.
* **Leads into:** Lesson 11 (cache disk audits, `rsync`), Lesson 12 (leakage), and Lesson 13 (pure-Python streaming/splits).

| Dimension | Options Compared | When to Choose |
|---|---|---|
| **Formats** | **CSV/JSON** (readable, large) vs. **Parquet** (compact disk) vs. **Arrow** (fastest in-memory) | Parquet on disk, Arrow in memory, CSV/JSON for interchange |
| **Versioning** | **`.gitignore`** vs. **Git LFS** (1 GB free) vs. **DVC** (S3/GCS pointers) | `.gitignore` for personal/course work; DVC for reproducible team datasets |

### 5. Active Recall
**Q1:** Why does Hugging Face `datasets` store data in Parquet on disk and Apache Arrow in memory?
<details>
<summary>Show Answer</summary>
Both are columnar: Parquet compresses tightly for smaller files and fast column reads on disk, while Arrow provides zero-copy in-memory reads without row-by-row text parsing.
</details>

**Q2:** For a reproducible 70/15/15 split using two `train_test_split()` calls, what `test_size` values do you pass?
<details>
<summary>Show Answer</summary>
`test_size=0.30, seed=42` on the first call (separating 70% train from 30% remainder), then `test_size=0.50, seed=42` on that 30% remainder (15% val, 15% test).
</details>

**Q3:** Why are plain `.gitignore` and free GitHub Git LFS insufficient for versioning a 12 GB team dataset, and what fits instead?
<details>
<summary>Show Answer</summary>
`.gitignore` doesn't version which data produced which metrics, and free GitHub LFS caps at 1 GB. Use **DVC**, committing tiny `.dvc` hash pointers to Git while storing the 12 GB files in S3/GCS.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — Clean Baseline)**
> * **`.venv` Packages:** `datasets==5.2.0`, `huggingface-hub==2.8.0`, `pyarrow==27.0.0` (`uv pip check`: `138` packages compatible; `torch==2.16.0+cpu` intact). `~/.cache/huggingface`: `6.2 MB`.
> * **Official `data_utils.py`:** `rotten_tomatoes` (`8,530` rows); 500-row Parquet `41,347 B` (`1.4x` smaller than CSV `59,539 B`); fingerprint `95b6a4c115c8ac8b`.
> * **Exercises 1–4:** MRPC `3,668` rows; `allenai/c4` streamed `22,591` (`2,095.4 ex/s`) on Run 1 and `32,054` (`2,967.6 ex/s`) on Run 2; MRPC Parquet `623,303 B` (`1.5x` smaller than CSV `915,219 B`, JSON `1,066,880 B`); 70/15/15 split (`2,567 / 550 / 551`, `seed=42`) verified deterministic (`idx=2549, 766, 3597`).
> * **Artifacts:** Committed (`5ad6e5428`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm GitHub LFS free quotas and `huggingface-cli` vs. `hf` CLI syntax when authenticating for gated models.
* **Open Questions:** Evaluate when to add `HF_TOKEN` to `.env` for gated models in Phase 4+.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 10: Terminal & Shell
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Operate comfortably inside a Linux terminal to filter training logs, keep long training runs alive across SSH disconnects with `tmux`, monitor CPU/RAM/GPU utilization, and move files or tunnel web UIs cleanly to and from remote GPU servers.
* **Testable Objectives:**
  * [ ] Chain pipes (`|`), redirects (`>`, `>>`, `2>`, `2>&1`), `tee`, `grep`, `awk`, and `sort` to filter and compare training logs.
  * [ ] Launch, split, detach from, and reattach to multi-pane `tmux` sessions.
  * [ ] Monitor live system and GPU processes using `htop`, `nvidia-smi`, and `nvtop`.
  * [ ] Configure `~/.ssh/config`, forward remote ports (`ssh -L`), transfer files (`scp`/`rsync`), and source AI shell aliases.

### 2. Mental Model (Plain-Language Core)
Every Unix command reads `stdin`, writes normal output to `stdout` (fd 1), and writes errors to `stderr` (fd 2). **Pipes (`|`)** stream `stdout` directly into the next command's `stdin` with zero temp files. Meanwhile, closing a terminal or dropping SSH sends `SIGHUP` and kills unprotected child processes—wrapping long jobs in **`tmux`** decouples them from your window so you can detach and reattach anytime.

* **Analogy:** A pipeline is an assembly-line conveyor belt (`grep` → `awk` → `sort`), while `tmux` is a soundproof control room running inside the server that keeps operating after you walk out the door.
* **Where the analogy breaks down:** Unix pipes buffer output in ~4 KB chunks, so live `tail -f train.log | grep "ERROR"` appears frozen unless you pass `--line-buffered` to `grep`.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
1. **Install Core Tools:**
   ```bash
   sudo apt update && sudo apt install -y tmux htop rsync
   ```
2. **Practice Multi-Pane `tmux`:**
   ```bash
   tmux new -s training
   # Prefix Ctrl+B then: " (split horizontal), % (split vertical), arrows (move), d (detach)
   tmux ls
   tmux attach -t training
   tmux kill-session -t training
   ```
3. **Source Course AI Aliases (Do Not Run With `bash`):**
   ```bash
   source phases/00-setup-and-tooling/10-terminal-and-shell/code/shell_aliases.sh
   ```
4. **Configure & Dry-Run `~/.ssh/config`:**
   ```bash
   mkdir -p ~/.ssh && chmod 700 ~/.ssh
   # Add Host block to ~/.ssh/config, then:
   chmod 600 ~/.ssh/config
   ssh -G gpu-example | grep -E '^(hostname|user|identityfile|localforward) '
   ```
   Remote tunneling & transfer: `ssh -L 8888:localhost:8888 user@gpu-box-ip` (Jupyter), `rsync -avz --progress ./data/ user@gpu-box-ip:~/data/`.

#### Worked Example: Log Piping & Experiment Ranking
```bash
python train.py 2>&1 | tee exp1.log                                  # Capture stdout+stderr + show live
grep "loss:" exp1.log | awk '{print $NF}' > losses.txt               # Extract numeric loss column
grep "final_accuracy" results/*.log | sort -t= -k2 -n -r             # Rank best run first
diff <(grep "accuracy=" exp1.log) <(grep "accuracy=" exp2.log)       # Compare curves without temp files
```

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| Training dies when laptop closes | Bare `command &` killed by `SIGHUP` | Run inside **`tmux`** (or `nohup cmd > log 2>&1 &`) |
| Tracebacks missing from log file | Wrong order `2>&1 > train.log` | Always write `> train.log 2>&1` |
| `tail -f ... \| grep "ERROR"` looks frozen | 4 KB pipe buffering | Pass `grep --line-buffered` |
| Aliases vanish after running script | Ran `bash shell_aliases.sh` (subshell) | Use `source shell_aliases.sh` |
| SSH `Bad owner or permissions` | Loose permissions on `~/.ssh` | `chmod 700 ~/.ssh && chmod 600 ~/.ssh/config` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01 and Lesson 08.
* **Leads into:** Lesson 11 (Linux for AI) and Lesson 12 (profiling and TensorBoard port-forwarding).

| Method | Survives Terminal Close? | Can Reattach? | When to Choose |
|---|---|---|---|
| **`command &`** | No | No | Never for long runs over SSH |
| **`nohup cmd > log 2>&1 &`** | Yes | No (log file only) | Quick fire-and-forget scripts |
| **`tmux`** | Yes | Yes (multi-pane live) | Any training run longer than a few minutes |

### 5. Active Recall
**Q1:** You run `python train.py > train.log &` over SSH and close your laptop. What happens and what prevents it?
<details>
<summary>Show Answer</summary>
`SIGHUP` kills `train.py` (and `stderr` wasn't redirected). Run inside `tmux` (`tmux new -s train`, detach `Ctrl+B d`) or use `nohup python train.py > train.log 2>&1 &`.
</details>

**Q2:** What is the difference between `> train.log 2>&1` and `2>&1 | tee train.log`?
<details>
<summary>Show Answer</summary>
Both capture `stdout` and `stderr` into `train.log`, but `tee` also displays both streams live in your terminal simultaneously.
</details>

**Q3:** How do you open a remote GPU box's JupyterLab (`8888`) securely in your local browser?
<details>
<summary>Show Answer</summary>
Run `ssh -L 8888:localhost:8888 user@gpu-box-ip` and open `http://localhost:8888` locally.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — Clean Baseline)**
> * **Commit & Hygiene:** Completed and pushed `scratch/00-10/` (`f368ce510`) to `origin/my-progress`. Verified `OpenSSH_9.6p1`, `aiefs`/`aiefs-sync` shortcuts, and zero lingering `tmux` servers.

* **Fact-Check Flags:** Check `shell_aliases.sh` for any name collisions before sourcing globally into `~/.bashrc`.
* **Open Questions:** Test a live 3-pane `tmux` layout (`train.py` + `nvidia-smi` + `tail -f`) on your first rented cloud GPU box.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 11: Linux for AI
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Operate fluently on headless Ubuntu Linux (WSL 2 and cloud GPU VMs) by mastering file permissions, `apt`, `systemctl`, `htop`, disk/cache audits, and incremental `rsync` transfers.
* **Testable Objectives:**
  * [ ] Navigate and search Linux directories safely while respecting case-sensitive filenames.
  * [ ] Manage executable permissions (`chmod +x`, `chmod 755`) and least-privilege `sudo` usage.
  * [ ] Install packages via `apt`, control services with `systemctl`, and monitor processes with `htop`.
  * [ ] Audit full disks (`df -h`, `du -sh`), clear caches safely, and sync files incrementally with `rsync`.

### 2. Mental Model (Plain-Language Core)
Every Linux file enforces explicit **read (`4`), write (`2`), execute (`1`)** permissions across owner, group, and others, and filenames are strictly case-sensitive (`Model.py` $\neq$ `model.py`). System software is managed by `apt`, background daemons by `systemctl`, and daily work runs as a regular user using `sudo` only when needed. Because AI caches and checkpoints silently fill disks, `df`/`du` audits and delta-only `rsync` transfers are essential daily habits.

* **Analogy:** A Linux box is a commercial machine shop with safety badges—`chmod +x` flips a script's safety switch, `sudo` checks out the supervisor's key only for building utilities, and `df`/`du` check the scrap bins before space runs out.
* **Where the analogy breaks down:** `rm -rf` has no trash can and no undo—one typo wipes a directory permanently.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
1. **Install Standard Fresh GPU-Box Utilities:**
   ```bash
   sudo apt update && sudo apt install -y \
     build-essential git curl wget tmux htop unzip python3-venv rsync
   ```
2. **Audit Disk Space & Caches (Read-Only):**
   ```bash
   df -h
   du -sh ~/.cache 2>/dev/null || true
   du -h --max-depth=1 ~ 2>/dev/null | sort -hr | head -n 15
   find . -name "*.ckpt" -size +1G 2>/dev/null
   ```
3. **Inspect Services & Processes:**
   ```bash
   htop
   systemctl status docker --no-pager || true
   ```
4. **Reclaim Cache Space When Needed:** `sudo apt clean`, `pip cache purge`, `uv cache clean`.

#### Worked Example: `chmod +x` & Incremental `rsync` Verification
```bash
mkdir -p /tmp/lesson11_demo/src /tmp/lesson11_demo/dst
printf '#!/usr/bin/env bash\necho "Ran as $(whoami)"\n' > /tmp/lesson11_demo/run.sh
/tmp/lesson11_demo/run.sh 2>&1 || true        # Fails: Permission denied
chmod +x /tmp/lesson11_demo/run.sh
/tmp/lesson11_demo/run.sh                     # Succeeds

dd if=/dev/urandom of=/tmp/lesson11_demo/src/sample.bin bs=1M count=10 status=none
rsync -avz --stats /tmp/lesson11_demo/src/ /tmp/lesson11_demo/dst/ | grep -E 'Total bytes sent|speedup'
rsync -avz --stats /tmp/lesson11_demo/src/ /tmp/lesson11_demo/dst/ | grep -E 'Total bytes sent|speedup'
rm -rf /tmp/lesson11_demo
```

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| `./train.sh: Permission denied` | Missing execute bit | `chmod +x train.sh` (or `chmod 755`) |
| `$'\r': command not found` | Windows CRLF (`\r\n`) line endings | Run `dos2unix script.sh` |
| `ModuleNotFoundError` on Linux only | Case-sensitive filesystem (`Model.py` $\neq$ `model.py`) | Match exact filename casing |
| `No space left on device` | Caches/checkpoints filled disk | Audit with `df -h` and `du -sh ~/.cache`; prune |
| CUDA breaks in WSL 2 | Installed Linux NVIDIA driver inside WSL | Install NVIDIA driver on **Windows** only |
| `rsync` creates `/data/data/` | Missing trailing `/` on source | Use trailing slash: `rsync -avz ./data/ remote:/data/` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01, Lesson 07, and Lesson 10.
* **Leads into:** Lesson 12 (process RAM monitoring) and Phase 4+ cloud GPU boxes.

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **Transfer** | **`rsync -avz --progress`** (resumable, delta-only) | **`scp`** (full re-copy) | `rsync` for datasets/checkpoints; `scp` for tiny single files |
| **Privilege** | **Normal user + `sudo`** | **Always `root`** | Never run daily AI scripts as `root` |

### 5. Active Recall
**Q1:** A project works on Windows but throws `ModuleNotFoundError: No module named 'dataLoader'` on Ubuntu even though `dataloader.py` exists. Why?
<details>
<summary>Show Answer</summary>
Linux filesystems (`ext4`) are case-sensitive, so `dataLoader.py` and `dataloader.py` are different files.
</details>

**Q2:** Your cloud GPU box hits `No space left on device`. What read-only commands locate the culprit first?
<details>
<summary>Show Answer</summary>
`df -h`, `du -sh ~/.cache`, `du -h --max-depth=1 ~ | sort -hr | head -20`, and `find . -name "*.ckpt" -size +1G`.
</details>

**Q3:** Why does the trailing slash in `rsync -avz ./data/ user@gpu:~/data/` matter?
<details>
<summary>Show Answer</summary>
With the trailing slash, `rsync` syncs the *contents* of `./data` directly into `~/data/`. Without it, `rsync` creates a nested `~/data/data/` directory.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — Clean Baseline)**
> * **OS & Services:** `Ubuntu 24.04.5 LTS` (`systemd` PID 1); `docker.service` disabled/inactive when idle; zero active `tmux` servers.
> * **Commit:** `scratch/00-11/` committed (`d21e7b3b1`) to `origin/my-progress` (`rsync` 10 MB test: `10,488,425 B` Run 1 vs. `66 B` Run 2, `134,432.82x` speedup).

* **Fact-Check Flags:** Confirm `uv cache prune` flags alongside `pip cache purge` on low-disk VMs.
* **Open Questions:** Compare `rsync` vs. cloud object storage (S3/GCS) for multi-GB datasets in Phase 4+.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 12: Debugging & Profiling
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Replace guesswork with a repeatable diagnostic workflow that catches silent AI training failures (shape mismatches, NaN gradients, device errors, data leakage, overfitting) early and isolates real CPU, data-loading, and memory bottlenecks before optimizing.
* **Testable Objectives:**
  * [ ] Apply the five-stage AI debugging workflow (shape checks, first-10-step checks, TensorBoard, conditional breakpoints, profiling).
  * [ ] Diagnose silent PyTorch training bugs (`zero_grad()`, `model.eval()`/`no_grad()`, `.detach()`, label dtype, LR, leakage).
  * [ ] Inspect live tensors interactively with `breakpoint()` (`pdb`) and VS Code `debugpy`.
  * [ ] Profile bottlenecks with warmed-up `cProfile`, track Python-heap allocations with `tracemalloc`, and interpret TensorBoard curves.

### 2. Mental Model (Plain-Language Core)
AI code fails **silently**—broadcasting wrong shapes, accumulating unzeroed gradients, or leaking test data while exiting cleanly with status `0`. Follow a fixed five-stage loop: check layer shapes **before** training, inspect losses/gradients in the **first 10 steps**, monitor **TensorBoard** during training, trigger conditional **`breakpoint()`** on anomalies, and **profile** before optimizing. When loss won't drop, run the **overfit-one-batch** test first and check in order: learning rate (3 rates 10x apart) → gradients → data pipeline → architecture.

* **Analogy:** Debugging a neural network is like testing a jet engine on a stand—check gauges before ignition (shapes/overfit-one-batch), watch live telemetry (TensorBoard), freeze-frame spikes (conditional `breakpoint()`), and use thermal cameras (`cProfile`/`tracemalloc`) instead of guessing.
* **Where the analogy breaks down:** `tracemalloc` only sees **Python heap objects** (not C++ tensor buffers or CUDA VRAM), and naive `cProfile` runs get drowned out by `import torch` and lazy optimizer imports unless warmed up first.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
1. **Install `tensorboard` Into `.venv` & Add Gitignored `.vscode/launch.json`:**
   ```bash
   cd ~/projects/ai-engineering-from-scratch
   source .venv/bin/activate
   uv pip install tensorboard && uv pip check
   ```
2. **Run Official Diagnostic Toolkit (`debug_tools.py`):**
   ```bash
   python3 phases/00-setup-and-tooling/12-debugging-and-profiling/code/debug_tools.py
   ```
3. **Interactive `breakpoint()` (`pdb`):** Add `if loss.item() > 100 or torch.isnan(loss): breakpoint()`, then inspect with `p x.shape, x.device`, `p loss.item()`, `p next(model.parameters()).grad.norm().item()`, and `c`.
4. **Scoped `cProfile` With 1-Step Warmup:** Run `train_loop(steps=1)` *before* `prof.enable()` so lazy `torch.distributed`/`fsdp` imports don't mask your actual loop bottleneck (`slow_data_prep`).
5. **Inspect TensorBoard & Clean `/tmp` Logs:**
   ```bash
   tensorboard --logdir=/tmp/lesson12_runs
   # Open http://localhost:6006/, inspect Scalars & Histograms, Ctrl+C, then:
   rm -rf /tmp/lesson12_runs
   ```

#### Silent Bugs, Edge Cases & Traps

| Symptom | Root Cause | Exact Fix |
|---|---|---|
| `NaN` immediately (step 1) | `log(0)` or division by zero | Add epsilon (`1e-8`); locate op with `torch.autograd.detect_anomaly()` |
| `NaN` after several steps | LR too high / exploding grads | Lower LR 10x + `clip_grad_norm_(model.parameters(), 1.0)` |
| Loss stuck near $-\ln(1/\text{num\_classes})$ | Detached graph, dead ReLUs, unnormalized inputs, or bad labels | Remove `.detach()`, normalize inputs, run overfit-one-batch |
| Loss oscillates wildly | Missing `optimizer.zero_grad()` or LR too high | Call `optimizer.zero_grad()` before `loss.backward()` |
| Test accuracy varies per run | Missing `model.eval()` | Use `model.eval()` and `with torch.no_grad():` |
| OOM / memory grows every step | Storing `loss` tensor instead of `loss.item()` | Log `loss.item()`, halve batch size, `torch.no_grad()` |
| `CrossEntropyLoss` dtype/grad bug | Float labels or softmaxed inputs | Cast `labels.long()` and pass raw logits |
| `99%` test accuracy | Data leakage | Split first, fit scalers on train only, check overlap |
| Low GPU use / slow steps | Data loading bottleneck (~60% of time) | Set `DataLoader(..., num_workers=4, pin_memory=True)` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 03, Lesson 08, Lesson 09, and Lesson 10.
* **Leads into:** Lesson 13 (`tracemalloc` streaming proofs) and Phase 03/04 training loops.

| Need | Tool | Scope |
|---|---|---|
| **Interactive Pause** | `breakpoint()` (`pdb`) / VS Code `debugpy` | Terminal SSH vs. visual IDE step-through |
| **Time Bottleneck** | Warmed-up `cProfile` / `line_profiler` | Per-function (stdlib) vs. per-line |
| **Memory Leak** | `tracemalloc` / `torch.cuda.memory_summary()` | Python heap vs. GPU VRAM |
| **Training Curves** | TensorBoard (`SummaryWriter`) | Loss, LR, weight & gradient histograms |

### 5. Active Recall
**Q1:** Why do the top 20 lines of `python3 -m cProfile -s cumtime train.py` show `importlib` and `torch/distributed` instead of your training loop?
<details>
<summary>Show Answer</summary>
Full-script profiling captures `import torch` and PyTorch's first-step lazy optimizer imports. Run 1 warmup step before calling `prof.enable()`.
</details>

**Q2:** Your script allocates a 2 GB PyTorch tensor and hits OOM, yet `tracemalloc` reports only a few MB. Why?
<details>
<summary>Show Answer</summary>
`tracemalloc` tracks only Python heap objects, not C++ tensor buffers or CUDA VRAM. Use `tensor.nbytes`, `htop`, or `torch.cuda.memory_allocated()`.
</details>

**Q3:** On TensorBoard, training loss drops to `0.002` while validation loss bottoms at epoch 40 and climbs. What is happening and what is the fix?
<details>
<summary>Show Answer</summary>
Classic **overfitting**. Add dropout, weight decay, more data, or early stopping near epoch 40.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — CPU-Only Host)**
> * **Tooling:** `tensorboard==2.22.0` in `.venv` (`uv pip check`: `146` packages compatible); gitignored `.vscode/launch.json`.
> * **Official `debug_tools.py`:** Passed all 10 demos (`1000x1000` `0.0406s`, `5000x5000` `1.2551s`).
> * **Exercises 1–5:** `BrokenZeroDivNet` caught NaN at step 1 across all 4 param tensors; `cProfile` exposed PyTorch's `1.551s` lazy `torch.distributed` import; `tracemalloc` pinpointed `raw_texts` (`5,908 KiB`) vs. `tokenized` (`~1,115 KiB`); TensorBoard captured overfitting (`train 0.7026 -> 0.0018`, `val 6.5201 -> 1.0893 @ ep40 -> 1.3674 @ ep80`) live on `localhost:6006`; `pdb` inspected `[4, 8]`, `cpu`, `loss=0.7009`, `grad.norm=0.3192`.
> * **Artifacts:** Committed (`c5c6b755b`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm PyTorch AMP (`autocast` + `GradScaler`) unscale-before-clip step order in Phase 03/04.
* **Open Questions:** Test `torch.profiler` on Colab/remote GPU in Phase 04+.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21

---

## Phase 00, Lesson 13: Python for AI Engineering
**Date:** 2026-12-26 | **Status:** Solid | **Confidence:** 5/5

### 1. Lesson Goal & Learning Objectives
* **Lesson Goal:** Master the standard-library Python patterns reused across every later phase—immutable records, safe UTF-8 I/O, seeded splits, lazy mini-batch generators, leak-free closures, and vectorized NumPy math—while catching silent Python bugs before they corrupt experiments.
* **Testable Objectives:**
  * [ ] Build a zero-dependency ML data pipeline (`Record` dataclass, CSV/JSON I/O, seeded `train_test_split`, lazy `batches()`, training-only `make_standardizer()` closure) verified by unit tests.
  * [ ] Eliminate silent Python AI bugs: shared mutables, mutable defaults, exhausted generators, silent `zip` truncation, and leakage.
  * [ ] Measure peak memory (`tracemalloc`) and time (`perf_counter`) to prove streaming and NumPy vectorization gains.
  * [ ] Explain why CPython's speed hierarchy reverses under V8/TypeScript JIT and why per-call Python-to-NumPy conversions erase speedups.

### 2. Mental Model (Plain-Language Core)
AI Python's worst bugs fail **silently** (shared mutable lists, exhausted generators returning empty epochs, `zip()` truncating vectors, or fitting scalers before splitting). Reproducibility requires private `random.Random(seed)` instances, while scalability requires avoiding Python's boxed-float and bytecode-loop overhead: stream data lazily from disk with generators (constant `~KB` RAM) and keep numeric arrays in pre-allocated NumPy/PyTorch buffers (compiled C/SIMD loops).

* **Analogy:** Python lists are hand-carried boxes, generators are a single-lane conveyor belt (constant floor space), and NumPy arrays are sealed shipping containers lifted by a crane (fast once packed, slow if unpacked/repacked at every stop).
* **Where the analogy breaks down:** A Python generator quietly yields zero items on a second pass (Epoch 2) with no warning or exception.

### 3. Key Concepts, Fresh-Start Walkthrough & Examples

#### Key Concepts & Terms
* **`@dataclass(frozen=True)`:** Auto-generates `__init__`/`__repr__`/`__eq__` and makes records immutable/hashable.
* **`random.Random(seed)`:** Private RNG instance isolated from global `random.seed()`.
* **Eager Validation + Lazy Generator:** Validate `batch_size < 1` in an outer function returning `_batch_iter(...)` so bad arguments fail immediately at call time.
* **Closure (`make_standardizer`):** Fits training-only means/stds (guarding `std == 0` with `1.0`) and applies them to both train and test.
* **`zip(a, b, strict=True)` & `keepdims=True`:** Catch vector length mismatches and prevent NumPy `(3, 2)` vs. `(3,)` broadcasting errors.

#### Fresh-Start Setup & Commands (Clean WSL 2 Ubuntu 24.04)
```bash
cd ~/projects/ai-engineering-from-scratch
source .venv/bin/activate
python3 phases/00-setup-and-tooling/13-python-for-ai-engineering/code/main.py
python3 -m unittest discover -s phases/00-setup-and-tooling/13-python-for-ai-engineering/code/tests -v
npx --yes tsx phases/00-setup-and-tooling/13-python-for-ai-engineering/code/main.ts
```

#### Worked Example: Streaming CSVs & Pre-Allocated NumPy `matvec`
* **`stream_records()`:** Yields one `Record` at a time via `csv.DictReader` (`~48 KB` peak on `200,000` rows vs. `~100 MB` for eager `load_records()`).
* **NumPy `matvec`:** Keep arrays pre-allocated (`matrix_arr @ vector_arr`, `0.0657 ms` at `1024x1024`) instead of calling `np.asarray(matrix) @ np.asarray(vector)` inside a hot loop (`24.17 ms`—`99.7%` wasted in list conversion).

#### Silent Bugs, Edge Cases & Traps

| Silent Bug | Broken Code | Exact Fix |
|---|---|---|
| Aliased list | `copy_w = weights` | `independent = list(weights)` |
| Shared 2D grid rows | `[[0] * 3] * 2` | `[[0] * 3 for _ in range(2)]` |
| Mutable default arg | `def add(x, bucket=[]):` | `bucket=None` then `[] if bucket is None else bucket` |
| Mutable dataclass field | `hidden: list[int] = [64, 32]` | `field(default_factory=lambda: [64, 32])` |
| Exhausted generator | Reusing `gen` across epochs | Recreate `batches(...)` inside each epoch |
| Silent `zip` truncation | `zip(a, b)` | `zip(a, b, strict=True)` |
| Standardization leakage | Fit before splitting | Split first; fit `make_standardizer(train)` only |
| Broadcasting mismatch | `x - x.mean(axis=1)` | `x - x.mean(axis=1, keepdims=True)` |
| Cross-platform CSV bug | `open(path, "w")` | `open(path, "w", newline="", encoding="utf-8")` |

### 4. Connections & Trade-offs
* **Builds on:** Lesson 01, Lesson 05, Lesson 09, and Lesson 12.
* **Leads into:** **Phase 01, Lesson 01 (`Linear Algebra Intuition` — `vectors.py`)**.

| Dimension | Option A | Option B | When to Choose |
|---|---|---|---|
| **Data Loading** | **Eager `list[Record]`** | **Lazy `Iterator[Record]`** | Eager for small in-memory splits; lazy streaming for large files |
| **CPython vs. V8 JIT** | **CPython (`map + mul` fastest)** | **Node/V8 (`index loop` fastest)** | Always benchmark on the target runtime; move hot Python math to NumPy |

### 5. Active Recall
**Q1:** Why does `batches()` validate `batch_size < 1` in an outer function before returning `_batch_iter()`?
<details>
<summary>Show Answer</summary>
A generator function runs zero lines of its body until `next()` is called. Validating in an ordinary wrapper function ensures `batches(items, 0)` raises `ValueError` immediately at call time.
</details>

**Q2:** Epochs 2–10 finish instantly with zero loss updates and no error. What happened?
<details>
<summary>Show Answer</summary>
A single-pass generator was created outside the epoch loop and exhausted in Epoch 1. Recreate `batches(...)` inside the epoch loop.
</details>

**Q3:** Why did `np.asarray(matrix) @ np.asarray(vector)` take `24.17 ms` at `1024x1024` when pre-allocated NumPy took `0.0657 ms`?
<details>
<summary>Show Answer</summary>
`99.7%` of the time was spent copying `1,048,576` boxed Python floats into a contiguous C buffer. Convert to NumPy/PyTorch once at the pipeline boundary.
</details>

### 6. Verification, Local Results & Open Questions
> **Verified Local Results (WSL 2 Ubuntu 24.04 — CPU-Only Host)**
> * **Official Toolkit:** `31/31` unit tests passed (`0.247s`); Python `200k` dot (`map + mul 3.36 ms`, `index 5.94 ms`, `zip 6.38 ms`); generator peak `464 B` vs. list `4,000,456 B`.
> * **TypeScript (`main.ts`):** `index loop 0.16 ms` vs. `zip 2.72 ms` vs. `map + mul 15.08 ms` (V8 JIT reversal).
> * **Exercises 1–5:** `seed=7` vs. `8` kept split sizes `(320, 80)` invariant; `median()` passed 5 odd/even checks; `stream_records()` cut `200k`-row CSV peak RAM by **`2,069.1x`** (`48.40 KB` vs. `100.15 MB`); `matvec` hit **`548.3x`** speedup at `1024` (`0.0657 ms` vs. `36.0078 ms`); AST scan across `566` direct lesson files found `ListComp 71.0%`, `Yield 3.4%`, `With 18.6%`.
> * **Artifacts:** Committed (`981fcf284`) to `origin/my-progress`.

* **Fact-Check Flags:** Confirm `zip(..., strict=True)` requires Python 3.10+.
* **Open Questions:** Compare pure-Python `Build It` vs. NumPy `Use It` tolerances with `np.allclose` in Phase 01.
* **Spaced Review Schedule:** Day 1 | Day 3 | Day 7 | Day 21