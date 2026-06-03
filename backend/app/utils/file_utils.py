"""
File utility functions.
"""

import uuid
from pathlib import Path

from app.config import settings


def ensure_generated_files_dir() -> Path:
    """
    Ensure the generated files directory exists.

    Returns:
        Path to the generated files directory
    """
    dir_path = Path(settings.generated_files_dir)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def generate_file_id() -> str:
    """
    Generate a unique file ID.

    Returns:
        Unique file identifier
    """
    return str(uuid.uuid4())


def get_file_path(file_id: str) -> Path:
    """
    Get the full path for a file ID.

    Args:
        file_id: Unique file identifier

    Returns:
        Full path to the file
    """
    return ensure_generated_files_dir() / f"{file_id}.xlsx"


def file_exists(file_id: str) -> bool:
    """
    Check if a file exists.

    Args:
        file_id: Unique file identifier

    Returns:
        True if file exists, False otherwise
    """
    return get_file_path(file_id).exists()


def delete_file(file_id: str) -> bool:
    """
    Delete a file by its ID.

    Args:
        file_id: Unique file identifier

    Returns:
        True if file was deleted, False otherwise
    """
    try:
        file_path = get_file_path(file_id)
        if file_path.exists():
            file_path.unlink()
            return True
        return False
    except Exception:
        return False
