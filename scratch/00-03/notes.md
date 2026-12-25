# Phase 00, Lesson 03 — GPU Setup & Cloud

## Verification
- Local WSL2 (`gpu_check.py`): PyTorch `2.16.0+cpu`, CUDA `False`, MPS `False` (`nvidia-smi` absent on CPU-only host).
- Google Colab (`!nvidia-smi`): NVIDIA Tesla T4, Driver `580.82.07`, CUDA `13.0`, `15360 MiB` (`15.64 GB` / `14.56 GiB`).

## 5000x5000 fp32 Matmul Benchmark
- Local Intel i5-1235U (WSL2): Run 1 `0.905s` (`0.994s`), Run 2 `0.916s` (`0.938s`)
- Colab vCPU: Run 1 `2.018s`, Run 2 `1.883s`
- Colab Tesla T4 GPU: Run 1 `0.1330s` (`15.2x` vs Colab CPU), Run 2 `0.0878s` (`21.5x` vs Colab CPU, `~10.5x` vs local CPU)

## VRAM Capacity Estimate (Tesla T4, 15.64 GB)
- Theoretical fp16 max (2 bytes/param): ~7.82B parameters
- Practical fp16 inference (~75% usable after CUDA context + activations): ~5.86B parameters
