import torch, time

for size in [64, 512,1024,2048, 4096]:
    for device in ["cpu", "mps"]:
        a = torch.randn(size, size, device=device)
        b = torch.randn(size, size, device=device)
        a @ b                    # warm-up, not timed
        if device == "mps":
            torch.mps.synchronize()
        before = time.perf_counter()
        for _ in range(10):
            a @ b
        if device == "mps":
            torch.mps.synchronize()
        after = time.perf_counter()
        avg_ms = (after - before) * 1000 / 10
        print(size, device, avg_ms)
