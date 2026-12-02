"""
Local file system manipulation tools.
"""

import os
from pathlib import Path


def list_directory(directory_path: str = ".") -> dict:
    """
    List files and folders in a specified directory path.
    :param directory_path: Directory path to inspect (defaults to current folder)
    """
    p = Path(directory_path).resolve()
    if not p.exists():
        return {"status": "error", "message": f"Directory not found: '{directory_path}'"}
    if not p.is_dir():
        return {"status": "error", "message": f"Path is a file, not a directory: '{directory_path}'"}

    items = []
    try:
        for entry in p.iterdir():
            items.append({
                "name": entry.name,
                "is_dir": entry.is_dir(),
                "size_bytes": entry.stat().st_size if entry.is_file() else None
            })
    except Exception as e:
        return {"status": "error", "message": f"Could not list directory: {str(e)}"}

    return {
        "status": "success",
        "path": str(p),
        "count": len(items),
        "items": items,
        "message": f"Found {len(items)} items in {p.name}"
    }


def read_file_content(file_path: str, max_chars: int = 4000) -> dict:
    """
    Read text content from a local file.
    :param file_path: File path to read
    :param max_chars: Max characters to return
    """
    p = Path(file_path).resolve()
    if not p.exists():
        return {"status": "error", "message": f"File does not exist: '{file_path}'"}
    if not p.is_file():
        return {"status": "error", "message": f"Path is not a regular file: '{file_path}'"}

    try:
        content = p.read_text(encoding="utf-8", errors="replace")
        truncated = content[:int(max_chars)]
        return {
            "status": "success",
            "file_path": str(p),
            "total_chars": len(content),
            "content": truncated,
            "message": f"Read {len(truncated)} characters from {p.name}"
        }
    except Exception as e:
        return {"status": "error", "message": f"Failed to read file: {str(e)}"}


def write_file_content(file_path: str, content: str, mode: str = "w") -> dict:
    """
    Write or append text content to a local file.
    :param file_path: File path to write to
    :param content: Text string to write
    :param mode: 'w' for overwrite, 'a' for append
    """
    p = Path(file_path).resolve()
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, mode=mode, encoding="utf-8") as f:
            f.write(content)
        return {
            "status": "success",
            "file_path": str(p),
            "bytes_written": len(content.encode("utf-8")),
            "message": f"Successfully wrote {len(content)} characters to {p.name}"
        }
    except Exception as e:
        return {"status": "error", "message": f"Failed to write file: {str(e)}"}
