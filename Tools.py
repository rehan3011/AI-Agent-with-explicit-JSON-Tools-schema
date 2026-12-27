from pathlib import Path

WORKSPACE = Path("workspace").resolve()
WORKSPACE.mkdir(parents=True, exist_ok=True)

def get_path(path: str) -> Path:
    """Resolve a path inside workspace and block escaping outside it."""
    cleaned = path.replace("\\", "/").lstrip("/")
    full_path = (WORKSPACE / cleaned).resolve()
    if full_path != WORKSPACE and WORKSPACE not in full_path.parents:
        raise ValueError("Access outside workspace is not allowed.")
    return full_path

def _rel(path: Path) -> str:
    return path.resolve().relative_to(WORKSPACE).as_posix()


def list_files(subdir: str = ".") -> str:
    """List files and folders inside the workspace."""
    target = get_path(subdir)
    if not target.is_dir():
        return f"Folder does not exist: {subdir}"
    items = sorted(_rel(p) + ("/" if p.is_dir() else "") for p in target.rglob("*"))
    return "\n".join(items) if items else "Folder is empty."

def create_file(path: str, content: str = "") -> str:
    """Create a new file with optional content."""
    target = get_path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return f"File created: {_rel(target)}"
