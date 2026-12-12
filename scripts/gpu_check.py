import subprocess
import modal

app = modal.App("gpu-check")


@app.function(gpu="T4", timeout=120)
def nvidia_smi():
    return subprocess.run(["nvidia-smi"], capture_output=True, text=True).stdout


@app.local_entrypoint()
def main():
    print(nvidia_smi.remote())
