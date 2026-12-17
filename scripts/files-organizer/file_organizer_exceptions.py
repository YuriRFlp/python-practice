from pathlib import Path

class OrganizerError(Exception):
    """Base for all File Organizer errors."""

class SourceNotFoundError(OrganizerError):
    def __init__(self, path: Path):
        msg = f"Source not found for this path: {path}"
        super().__init__(msg)