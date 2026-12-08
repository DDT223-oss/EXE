import csv
from pathlib import Path
def export_csv(path: Path, rows: list[tuple]):
    with path.open('w', newline='') as f:
        w = csv.writer(f); w.writerow(['Freq_Hz', 'R_Ohm', 'X_Ohm']); w.writerows(rows)
