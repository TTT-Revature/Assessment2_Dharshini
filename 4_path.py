# 4. invoices.txt
from pathlib import Path
from calculate_invoice import *

folder = Path("invoices")
folder.mkdir(exist_ok=True)
for inv in invoice:
    file_path = folder / f"INV-{inv['id']}.txt"

    with file_path.open("w", encoding="utf-8") as f:
        f.write(f"{'Item':<15} {'Qty':>5} {'Price':>10}\n")
        f.write("-" * 32 + "\n")
        
        for item in inv["items"]:
            f.write(f"{item['name']:<15} {item['qty']:>5} {item['price']:>10}\n")