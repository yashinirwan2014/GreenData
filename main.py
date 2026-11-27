import csv
import math
from pathlib import Path
from datetime import date

FILE = Path("data/observations.csv")
FIELDS = ["date", "location", "category", "value", "unit"]

def load_rows():
    if not FILE.exists():
        FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    with open(FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def add(day, location, category, value, unit):
    date.fromisoformat(day)
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise ValueError("Value must be a finite, non-negative number.")
    if not location.strip() or not category.strip() or not unit.strip():
        raise ValueError("Location, category and unit are required.")
    FILE.parent.mkdir(parents=True, exist_ok=True)
    is_new = not FILE.exists() or FILE.stat().st_size == 0
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({"date": day, "location": location.strip(),
                         "category": category.strip().lower(), "value": number,
                         "unit": unit.strip()})

def filtered(category=""):
    return [r for r in load_rows() if not category or r["category"].lower() == category.lower()]

def report(category):
    """Summarise matching observations separately for each measurement unit."""
    rows = filtered(category)
    grouped = {}
    for row in rows:
        try:
            value = float(row["value"])
        except (KeyError, TypeError, ValueError):
            continue
        unit = (row.get("unit") or "").strip()
        if not unit or not math.isfinite(value):
            continue
        grouped.setdefault(unit, []).append(value)
    if not grouped:
        return None

    summaries = {
        unit: {
            "count": len(values),
            "minimum": min(values),
            "maximum": max(values),
            "average": round(sum(values) / len(values), 2),
        }
        for unit, values in sorted(grouped.items())
    }
    result = {
        "count": sum(item["count"] for item in summaries.values()),
        "units": list(summaries),
        "by_unit": summaries,
    }
    # Preserve the simple summary fields when every record uses the same unit.
    # For mixed units, never calculate a physically meaningless combined average.
    if len(summaries) == 1:
        result.update(next(iter(summaries.values())))
    else:
        result.update({"minimum": None, "maximum": None, "average": None})
    return result

def main():
    while True:
        print("\nGREENDATA: 1 Add | 2 List | 3 Summary | 0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                add(input("Date YYYY-MM-DD: "), input("Location: "), input("Category: "),
                    input("Value: "), input("Unit: "))
                print("Saved.")
            elif choice == "2":
                for row in filtered(input("Category (blank=all): ")):
                    print(row)
            elif choice == "3":
                print(report(input("Category: ")) or "No records for this category.")
            elif choice == "0":
                break
            else:
                print("Invalid choice.")
        except (ValueError, OSError) as error:
            print("Could not complete operation:", error)

if __name__ == "__main__":
    main()