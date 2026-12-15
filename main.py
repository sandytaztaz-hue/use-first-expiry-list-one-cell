#!/usr/bin/env python3
"""Write the use-first expiry list entry text to the output directory."""

import os
import stat

ENTRY = """1 FORMULA Google Sheets: A Item, B Qty, C Expiry, D Unit cost; header row1, data row2+. Cutoff F1, paste F3:
=IFERROR(SORT(FILTER(HSTACK(A2:A,B2:B,C2:C,B2:B*D2:D),ISNUMBER(B2:B),B2:B>0,ISNUMBER(C2:C),C2:C<=$F$1,ISNUMBER(D2:D)),3,TRUE),"Nothing due.")
Spills Item/Qty/Expiry/value at risk, soonest first
2 EXAMPLE F1=2026-12-29: Milk 40 2026-12-20 @2; Eggs 120 2026-12-27 @0.5-> Milk|40|2026-12-20|80; Eggs|120|2026-12-27|60. Rice 9 2027-03-01 @18 out: past cutoff. Yogurt 0 2026-12-22 @3 out: zero stock.
3 WHEN weekly stock check: paste once, skip eye-scanning hundreds of lots + manual sort/filter/maths; work top-down, expired first, cash at risk per lot. Saved hour.
4 CHECKLIST
- #REF! spill blocked: clear right/below F3.
- Missing lot: text expiry fails guard; re-enter real date. Blank qty/expiry skipped.
- All show: F1 is text; format F1 as Date.
- Header row1, data row2+; new lots auto-included.
- Wrong value/dropped: cost $ text; plain number, format currency.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
