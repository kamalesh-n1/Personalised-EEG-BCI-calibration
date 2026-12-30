"""Ensure torch initializes its DLLs before numpy/scipy on Windows."""
try:
    import torch  # noqa: F401
except Exception:
    pass
