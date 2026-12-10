import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

def parse_amount(value: object) -> float:
    if isinstance(value, int | float):
        return float(value)
    
    if isinstance(value, str):
        text = value.strip()
        if "," in text:
            return float(text.replace(".", "").replace(",", "."))
        
        if "." in text:
            raise ValueError(f"ambiguous amount format: {value!r}")
        
        return float(text)
    
    raise TypeError("amount is not a number")


def load_expenses(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))


def validate(raw_expenses: list[dict]) -> tuple[list[dict], list[str]]:
    valid: list[dict] = []
    skipped: list[str] = []

    for raw in raw_expenses:
        description = raw.get("description", "(no description)")

        if "amount" not in raw:
            skipped.append(f"{description}: missing amount")
            continue

        try:
            amount = parse_amount(raw["amount"])
        except (ValueError, TypeError) as error:
            skipped.append(f"{description}: {error}")
            continue

        if amount < 0:
            skipped.append(f"{description}: negative amount")
            continue

        valid.append(
            {
                "date": raw.get("date", ""),
                "description": description,
                "category": raw.get("category", "others"),
                "amount": amount,
            }
        )

    return valid, skipped


def by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}

    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    return totals


def biggest(expenses: list[dict]) -> dict | None:
    return max(expenses, key=lambda e: e["amount"], default=None)


def print_report(
    totals: dict[str, float], top_expense: dict | None, skipped: list[str]
) -> None:
    if not totals:
        print("No valid expenses to report.")
        return
    
    total = sum(totals.values())
    width = max(len(category) for category in totals)
    lines = "\n".join(
        f"  - {category:<{width}}  R$ {amount:>9.2f}  ({amount / total:>4.0%})"
        for category, amount in sorted(
            totals.items(), key=lambda item: item[1], reverse=True
        )
    )
    report = [
        f"Total: R$ {total:.2f}",
        "",
        "By category:",
        lines,
    ]
    if top_expense:
        report += [
            "",
            (
                f"Biggest expense: {top_expense['description']} "
                f"(R$ {top_expense['amount']:.2f})"
            ),
        ]
    print("\n".join(report))

    if skipped:
        print(f"\nSkipped {len(skipped)} invalid expense(s):")
        for message in skipped:
            print(f"  - {message}")


def main() -> None:
    raw_expenses = load_expenses(DATA_DIR / "expenses.json")
    expenses, skipped = validate(raw_expenses)
    print_report(by_category(expenses), biggest(expenses), skipped)


if __name__ == "__main__":
    main()