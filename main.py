import csv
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
    if number < 0 or not location.strip() or not category.strip() or not unit.strip():
        raise ValueError("Use non-negative values and complete text fields.")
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
    rows = filtered(category)
    values = [float(row["value"]) for row in rows]
    if not values:
        return None
    return {"count": len(values), "minimum": min(values), "maximum": max(values),
            "average": round(sum(values) / len(values), 2),
            "units": sorted(set(row["unit"] for row in rows))}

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