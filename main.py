from lxml import etree
import csv

def parse_large_html_xls(file_path, limit=100000):
    context = etree.iterparse(file_path, tag="tr", html=True)
    rows = []
    part = 1
    for i, (_, elem) in enumerate(context, start=1):
        row = ["".join(cell.itertext()).strip() for cell in elem.iter("*") if cell.tag in ["td", "th"]]
        if row:
            rows.append(row)

        if i % limit == 0:
            with open(f"output_part{part}.csv", "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerows(rows)
            print(f"Saved output_part{part}.csv with {len(rows)} rows")
            rows = []
            part += 1

        elem.clear()

    if rows:
        with open(f"output_part{part}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        print(f"Saved output_part{part}.csv with {len(rows)} rows")

    print("Done.")


parse_large_html_xls("data.xls")