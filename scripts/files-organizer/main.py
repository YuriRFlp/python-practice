import re
import shutil
from pathlib import Path

SANDBOX_DIR = Path(__file__).parent / "sandbox"
PROD_DIR = Path(__file__).parent / "production"

CATEGORIES: dict[str, set[str]] = {
    "images": {".jpeg", ".jpg", ".png", ".webp", ".gif"},
    "videos": {".mp4", ".mov"},
    "audios": {".mp3"},
    "documents": {".txt", ".docx", ".md", ".json", ".pdf"},
    "spreadsheets": {".xlsx", ".csv"},
    "web": {".html", ".css", ".scss"},
    "scripts": {".js", ".ts", ".py"},
    "compacts": {".zip", ".gz"},
}


def category_for(path: Path) -> str:
    for category, extensions in CATEGORIES.items():
        if path.suffix.lower() in extensions:
            return category

    return "others"

def unique_destination(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    prod_path_files = [
        f"{re.sub(r"\s*\(\d+\)$", "", file.stem)}{file.suffix}"
        for file in path.parent.iterdir()
        if file.is_file() and not file.name.startswith(".")
    ]
    counter = prod_path_files.count(path.name)
    new_path = path
    if counter > 0:
        new_path = path.with_name(f"{path.stem} ({counter}){path.suffix}")

    return new_path


def plan_copies(source: Path, destination: Path) -> list[tuple[Path, Path]]:
    copies: list[tuple[Path, Path]] = []

    source.mkdir(parents=True, exist_ok=True)
    sandbox_pathfiles: list[Path] = [
        item for item in source.iterdir()
        if item.is_file() and not item.name.startswith(".")
    ]

    for from_path in sandbox_pathfiles:
        file_category = category_for(from_path)
        to_path = destination / file_category / from_path.name
        unique_destination_path = unique_destination(to_path)
        copies.append((from_path, unique_destination_path))

    return copies


def apply_copies(copies: list[tuple[Path, Path]]) -> None:
    for from_path, to_path in copies:
        to_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(from_path, to_path)

    print(f"Copied {len(copies)} files to production directory")


def main() -> None:
    copies_to_apply = plan_copies(SANDBOX_DIR, PROD_DIR)
    apply_copies(copies_to_apply)


if __name__ == "__main__":
    main()
