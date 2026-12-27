import csv
from collections import defaultdict
from datetime import datetime
from io import StringIO

SAMPLE_CSV = """date,category,amount,note
2026-11-02,Groceries,1450,Supermarket
2026-11-05,Transport,420,Metro pass
2026-11-12,Dining,880,Lunch with friends
2026-11-21,Utilities,1950,Electricity bill
2026-12-03,Groceries,1620,Weekly groceries
2026-12-08,Subscriptions,599,Cloud storage
2026-12-15,Dining,1240,Dinner
2026-12-19,Shopping,3400,Winter jacket
"""


def load_transactions(csv_path: str | None = None) -> list[dict]:
    if csv_path:
        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    else:
        reader = csv.DictReader(StringIO(SAMPLE_CSV))
        rows = list(reader)

    records = []
    for row in rows:
        dt = datetime.strptime(row["date"].strip(), "%Y-%m-%d")
        records.append({
            "date": dt,
            "month": dt.strftime("%Y-%m"),
            "category": row["category"].strip(),
            "amount": float(row["amount"]),
            "note": row.get("note", "").strip(),
        })
    return records


def analyze(records: list[dict]) -> None:
    if not records:
        print("No transactions found.")
        return

    total = sum(r["amount"] for r in records)
    avg = total / len(records)

    by_category = defaultdict(float)
    by_month = defaultdict(float)
    for r in records:
        by_category[r["category"]] += r["amount"]
        by_month[r["month"]] += r["amount"]

    print(f"Transactions: {len(records)} | Total: {total:.2f} | Avg/tx: {avg:.2f}\n")

    print("By Category:")
    max_cat = max(by_category.values())
    for cat, amt in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
        pct = (amt / total) * 100
        bar = "#" * max(1, int((amt / max_cat) * 20))
        print(f"  {cat:<14} {amt:>8.2f} ({pct:5.1f}%)  {bar}")

    print("\nBy Month:")
    for month, amt in sorted(by_month.items()):
        print(f"  {month}: {amt:.2f}")

    outliers = [r for r in records if r["amount"] > avg * 1.5]
    if outliers:
        print("\nNotable Spikes (> 1.5x avg):")
        for r in sorted(outliers, key=lambda x: x["amount"], reverse=True):
            print(f"  {r['date'].strftime('%Y-%m-%d')} | {r['category']} | {r['amount']:.2f} | {r['note']}")


if __name__ == "__main__":
    data = load_transactions()  # Pass "expenses.csv" to analyze your own file
    analyze(data)
