"""Safe deterministic JSON-intent to file-plan builder."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
from typing import Any


def _safe_relative_path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("file path must be a non-empty string")
    try:
        value.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("file path must be valid UTF-8 text") from exc
    if "\x00" in value:
        raise ValueError("file path must not contain NUL")
    path = PurePosixPath(value)
    if not path.parts or path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError(f"unsafe relative path: {value!r}")
    if "\\" in value:
        raise ValueError(f"unsafe relative path: {value!r}")

    reserved_names = {"con", "prn", "aux", "nul", "conin$", "conout$"}
    reserved_names.update(f"com{i}" for i in range(1, 10))
    reserved_names.update(f"lpt{i}" for i in range(1, 10))
    reserved_names.update(f"com{i}" for i in ("¹", "²", "³"))
    reserved_names.update(f"lpt{i}" for i in ("¹", "²", "³"))
    invalid_windows_chars = '<>:"|?*'
    for part in path.parts:
        if part.endswith((".", " ")) or any(char in part for char in invalid_windows_chars):
            raise ValueError(f"non-portable output path: {value!r}")
        device_name = part.split(".", 1)[0].rstrip(" .").casefold()
        if device_name in reserved_names:
            raise ValueError(f"reserved Windows device name: {value!r}")
    return path


def load_intent(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("intent root must be a JSON object")
    # Keep one validation boundary for file entries across all public APIs.
    build_plan(data)
    return data


def build_plan(intent: dict[str, Any]) -> list[dict[str, str]]:
    if not isinstance(intent, dict) or type(intent.get("version")) is not int or intent["version"] != 1:
        raise ValueError("intent version must be the integer 1")
    files = intent.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("intent must contain a non-empty files list")

    plan: list[dict[str, str]] = []
    seen: set[str] = set()
    for item in files:
        if (
            not isinstance(item, dict)
            or not isinstance(item.get("path"), str)
            or not isinstance(item.get("content"), str)
        ):
            raise ValueError("each file requires string path and content")

        safe_path = _safe_relative_path(item["path"]).as_posix()
        try:
            item["content"].encode("utf-8")
        except UnicodeEncodeError as exc:
            raise ValueError(f"file content must be valid UTF-8 text: {safe_path}") from exc
        path_key = safe_path.casefold()
        if path_key in seen or path_key == "manifest.json":
            raise ValueError(f"duplicate or reserved output path: {safe_path}")
        seen.add(path_key)
        plan.append({"path": safe_path, "content": item["content"]})

    # A planned file cannot also be a parent directory of another output.
    for output_path in seen:
        parent = PurePosixPath(output_path).parent
        while parent != PurePosixPath("."):
            if parent.as_posix() in seen:
                raise ValueError(
                    f"file/directory path collision: {parent.as_posix()} and {output_path}"
                )
            parent = parent.parent

    return sorted(plan, key=lambda item: item["path"])


def generate(intent: dict[str, Any], output_dir: Path) -> dict[str, Any]:
    root = output_dir.resolve()
    plan = build_plan(intent)
    manifest_files = []
    for item in plan:
        target = (root / item["path"]).resolve()
        if not target.is_relative_to(root):
            raise ValueError(f"output escapes destination: {item['path']}")
        if target.exists():
            raise FileExistsError(f"refusing to overwrite: {item['path']}")
        manifest_files.append({"path": item["path"], "sha256": hashlib.sha256(item["content"].encode("utf-8")).hexdigest()})
    manifest_path = root / "manifest.json"
    # exists() follows symlinks and returns False for a dangling symlink.
    # Treat any manifest path entry, including a dangling symlink, as occupied.
    if manifest_path.exists() or manifest_path.is_symlink():
        raise FileExistsError("refusing to overwrite manifest.json")
    # Validate every target before writing any output.
    for item in plan:
        target = root / item["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(item["content"], encoding="utf-8")
    manifest = {"version": 1, "files": manifest_files}
    root.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest
