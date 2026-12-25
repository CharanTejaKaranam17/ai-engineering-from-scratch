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
