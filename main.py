import os
parts = []
parts.append("★★☆☆☆ He bought spinach for balance; ")
parts.append("at 2:14 it watched from the fridge ")
parts.append("while he ate me over a spreadsheet due at nine.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(entry)
print(entry)
