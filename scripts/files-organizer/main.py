from pathlib import Path
import sys
from file_organizer import FileOrganizer
from file_organizer_exceptions import OrganizerError

SANDBOX_DIR = Path(__file__).parent / "sandbox"
PROD_DIR = Path(__file__).parent / "production"

def main() -> None:
    file_organizer = FileOrganizer(source=SANDBOX_DIR, destination=PROD_DIR)

    try:
        copies_to_apply = file_organizer.plan()
        applied_copies = file_organizer.apply(copies_to_apply)
    except OrganizerError as error:
        print(f"Error: {error}")
        sys.exit(1)

    result = [
        f"Copied {applied_copies.copied} files to production directory",
        "",
        "By category:"
    ]
    for category, total in applied_copies.by_category.most_common():
        result.append(f" - {category.title()}: {total} files")

    print("\n".join(result))


if __name__ == "__main__":
    main()
