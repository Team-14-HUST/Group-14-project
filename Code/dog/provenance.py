"""Provenance of the DOG code that produced an experiment result."""
from importlib import metadata
import json
from pathlib import Path
import subprocess


def _git(*args: str) -> str | None:
    try:
        run = subprocess.run(["git", "-C", str(Path(__file__).resolve().parent), *args],
                             capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    return run.stdout.strip() if run.returncode == 0 else None


def dog_provenance() -> dict:
    """Return DOG version, git commit and whether dog/ has uncommitted changes."""
    try:
        version = metadata.version("dog-prototype")
    except metadata.PackageNotFoundError:
        version = None
    commit = _git("rev-parse", "HEAD")
    dirty = None
    if commit:
        status = _git("status", "--porcelain", "--", ".")
        dirty = None if status is None else bool(status)
    else:  # installed with pip/uv from git: the commit is recorded in direct_url.json
        try:
            raw = metadata.distribution("dog-prototype").read_text("direct_url.json")
            commit = json.loads(raw)["vcs_info"]["commit_id"] if raw else None
        except (metadata.PackageNotFoundError, KeyError, ValueError):
            commit = None
    return {"version": version, "commit": commit, "dirty": dirty}
