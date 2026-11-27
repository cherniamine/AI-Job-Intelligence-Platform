#!/usr/bin/env python3
"""Report the local resources that matter for running models. Standard library only.

Nothing is sent anywhere. Run:  python scripts/check_hardware.py
"""

import ctypes
import json
import os
import platform
import shutil
import subprocess
import sys


def total_ram_gb() -> float | None:
    try:
        if sys.platform == "win32":

            class MemoryStatus(ctypes.Structure):
                _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
                    (name, ctypes.c_ulonglong)
                    for name in (
                        "total_phys",
                        "avail_phys",
                        "total_page",
                        "avail_page",
                        "total_virtual",
                        "avail_virtual",
                        "avail_extended",
                    )
                ]

            state = MemoryStatus()
            state.length = ctypes.sizeof(state)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(state)):
                return None
            return round(state.total_phys / 1024**3, 1)
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1024**3, 1)
    except (AttributeError, OSError, ValueError):
        return None


def run(*command: str) -> str | None:
    executable = shutil.which(command[0])
    if executable is None:
        return None
    try:
        result = subprocess.run(  # noqa: S603 - fixed commands, no shell
            [executable, *command[1:]], capture_output=True, text=True, timeout=20, check=False
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def main() -> None:
    report = {
        "os": f"{platform.system()} {platform.release()}",
        "machine": platform.machine(),
        "processor": platform.processor() or None,
        "logical_cpus": os.cpu_count(),
        "total_ram_gb": total_ram_gb(),
        "free_disk_gb": round(shutil.disk_usage(".").free / 1024**3, 1),
        "nvidia_gpu": run(
            "nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"
        ),
        "python": platform.python_version(),
        "node": run("node", "--version"),
        "docker": run("docker", "--version"),
        "docker_compose": run("docker", "compose", "version"),
        "docker_memory_bytes": run("docker", "info", "--format", "{{.MemTotal}}"),
        "ollama": run("ollama", "--version"),
        "ollama_models": run("ollama", "list"),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
