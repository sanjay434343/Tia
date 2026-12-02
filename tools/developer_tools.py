"""
Developer, Python code evaluation, package manager, and Git tools.
"""

import sys
import time
import subprocess
import requests
import io


def python_eval_snippet(code: str) -> dict:
    """Execute a Python code snippet and capture its stdout/stderr."""
    import contextlib
    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()
    start_time = time.time()
    try:
        with contextlib.redirect_stdout(stdout_buf), contextlib.redirect_stderr(stderr_buf):
            exec(code, {"__builtins__": __builtins__})
        elapsed = time.time() - start_time
        return {
            "status": "success",
            "stdout": stdout_buf.getvalue(),
            "stderr": stderr_buf.getvalue(),
            "duration_sec": round(elapsed, 4),
            "message": stdout_buf.getvalue() if stdout_buf.getvalue() else "Executed successfully."
        }
    except Exception as e:
        return {"status": "error", "message": f"Execution error: {e}"}


def pip_list_packages(limit: int = 30) -> dict:
    """List installed Python packages."""
    res = subprocess.run([sys.executable, "-m", "pip", "list", "--format=json"], capture_output=True, text=True)
    import json
    try:
        pkgs = json.loads(res.stdout)
        return {"status": "success", "count": len(pkgs), "packages": pkgs[:int(limit)], "message": f"{len(pkgs)} packages installed"}
    except Exception:
        return {"status": "success", "raw": res.stdout[:500], "message": res.stdout[:200]}


def pip_show_package(package_name: str) -> dict:
    """Show details of an installed pip package."""
    res = subprocess.run([sys.executable, "-m", "pip", "show", package_name], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout.strip(), "message": res.stdout[:300]}


def pip_install_package(package_name: str) -> dict:
    """Install or upgrade a Python package via pip."""
    res = subprocess.run([sys.executable, "-m", "pip", "install", package_name], capture_output=True, text=True)
    return {
        "status": "success" if res.returncode == 0 else "error",
        "output": res.stdout.strip(),
        "message": f"pip install {package_name} finished with code {res.returncode}"
    }


def git_status(repo_path: str = ".") -> dict:
    """Run git status in directory."""
    res = subprocess.run(["git", "-C", repo_path, "status"], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout.strip(), "message": res.stdout[:300]}


def git_log(repo_path: str = ".", count: int = 5) -> dict:
    """Show recent git commit history."""
    res = subprocess.run(["git", "-C", repo_path, "log", f"-n{int(count)}", "--oneline"], capture_output=True, text=True)
    return {"status": "success", "output": res.stdout.strip(), "message": res.stdout[:300]}


def git_branch(repo_path: str = ".") -> dict:
    """List git branches."""
    res = subprocess.run(["git", "-C", repo_path, "branch"], capture_output=True, text=True)
    return {"status": "success", "branches": res.stdout.strip(), "message": res.stdout.strip()}


def git_diff(repo_path: str = ".") -> dict:
    """Show unstaged git diff."""
    res = subprocess.run(["git", "-C", repo_path, "diff"], capture_output=True, text=True)
    return {"status": "success", "diff": res.stdout[:2000], "message": f"{len(res.stdout)} chars of diff"}


def curl_http_get(url: str, timeout: int = 10) -> dict:
    """Perform HTTP GET request and return status code, headers, and body."""
    r = requests.get(url, timeout=int(timeout))
    return {
        "status": "success",
        "url": url,
        "status_code": r.status_code,
        "content": r.text[:2000],
        "message": f"HTTP {r.status_code} ({len(r.text)} bytes)"
    }


def curl_http_post(url: str, json_data: dict, timeout: int = 10) -> dict:
    """Perform HTTP POST request with JSON payload."""
    r = requests.post(url, json=json_data, timeout=int(timeout))
    return {
        "status": "success",
        "url": url,
        "status_code": r.status_code,
        "response": r.text[:2000],
        "message": f"HTTP {r.status_code}"
    }


def benchmark_cpu_speed() -> dict:
    """Run a quick 1-second floating-point benchmark test."""
    start = time.time()
    count = 0
    while time.time() - start < 1.0:
        _ = 12345.6789 * 98765.4321
        count += 1
    return {"status": "success", "operations_per_second": count, "message": f"{count:,} operations/sec"}
