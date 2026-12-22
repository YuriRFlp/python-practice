import shutil
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from file_organizer_exceptions import SourceNotFoundError

CATEGORIES_DEFAULT: dict[str, set[str]] = {
    "images": {".jpeg", ".jpg", ".png", ".webp", ".gif"},
    "videos": {".mp4", ".mov"},
    "audios": {".mp3"},
    "documents": {".txt", ".docx", ".md", ".json", ".pdf"},
    "spreadsheets": {".xlsx", ".csv"},
    "web": {".html", ".css", ".scss"},
    "scripts": {".js", ".ts", ".py"},
    "compacts": {".zip", ".gz"},
}

@dataclass(frozen=True)
class Copy:
    source: Path
    destination: Path
    category: str

@dataclass
class Summary:
    copies: list[Copy]
    by_category: Counter[str]

    @property
    def copied(self) -> int:
        return len(self.copies)


class FileOrganizer:
    def __init__(
        self,
        source: Path,
        destination: Path,
        categories: dict[str, set[str]] | None = None
    ) -> None:
        self.source = source
        self.destination = destination
        self.categories = categories or CATEGORIES_DEFAULT


    def plan(self) -> list[Copy]:
        copies: list[Copy] = []

        if not self.source.exists():
            raise SourceNotFoundError(self.source)

        source_pathfiles: list[Path] = [
            item for item in self.source.iterdir()
            if item.is_file() and not item.name.startswith(".")
        ]

        for pathfile in source_pathfiles:
            file_category = self.category_for(pathfile)
            to_path = self.destination / file_category / pathfile.name
            unique_destination_path = self._unique_destination(to_path)
            copies.append(
                Copy(
                    source=pathfile,
                    destination=unique_destination_path,
                    category=file_category
                )
            )

        return copies


    def apply(self, copies: list[Copy]) -> Summary:
        for copy in copies:
            copy.destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(copy.source, copy.destination)

        return Summary(
            copies=copies,
            by_category=Counter(copy.category for copy in copies)
        )


    def category_for(self, path: Path) -> str:
        for category, extensions in self.categories.items():
            if path.suffix.lower() in extensions:
                return category

        return "others"


    def _unique_destination(self, path: Path) -> Path:
        candidate = path
        n = 1

        while candidate.exists():
            candidate = path.with_name(f"{path.stem} ({n}){path.suffix}")
            n += 1

        return candidate