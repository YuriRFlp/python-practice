import argparse
import sys
from pathlib import Path

from file_organizer import Copy, FileOrganizer, Summary
from file_organizer_exceptions import OrganizerError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "source", help="source path of the files to be copied", type=Path
    )
    parser.add_argument(
        "-d",
        "--dest",
        help="destination path where the files will be copied",
        type=Path,
        default=Path("production"),
    )
    parser.add_argument(
        "--dry-run",
        help="describe what will be done, without creating any copy",
        action="store_true",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        help="prints each copy made, in addition to the summary of the action",
        action="store_true",
    )
    return parser


def dry_run_log(copies: list[Copy]) -> None:
    result = []

    for copy in copies:
        result.append(f"[dry-run] {copy.source} -> {copy.destination}")

    result.append(f"Would copy {len(copies)} files")
    print("\n".join(result))


def verbose_log(summary: Summary, dest: Path) -> None:
    result = []

    for copy in summary.copies:
        result.append(f"{copy.source} -> {copy.destination}")

    result.extend(
        [f"Copied {summary.copied} files to {dest} directory", "", "By category:"]
    )

    for category, total in summary.by_category.most_common():
        result.append(f" - {category.title()}: {total} files")

    print("\n".join(result))


def result_log(summary: Summary, dest: Path) -> None:
    result = [f"Copied {summary.copied} files to {dest} directory", "", "By category:"]
    for category, total in summary.by_category.most_common():
        result.append(f" - {category.title()}: {total} files")
    print("\n".join(result))


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    file_organizer = FileOrganizer(source=args.source, destination=args.dest)

    try:
        copies_to_apply = file_organizer.plan()

        if args.dry_run:
            return dry_run_log(copies_to_apply)

        applied_copies = file_organizer.apply(copies_to_apply)
    except OrganizerError as error:
        print(f"Error: {error}")
        sys.exit(1)

    if args.verbose:
        return verbose_log(applied_copies, args.dest)

    result_log(applied_copies, args.dest)


if __name__ == "__main__":
    main()
