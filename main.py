import os

ENTRY = """The Chase List — Google Sheets
Setup: today F1, paste F3 | A=Client B=Invoice C=Due D=Amount E=Paid | rows 2:500
=LET(r,IFERROR(FILTER({A2:B500,$F$1-C2:C500,D2:D500},(C2:C500<>"")*(C2:C500<$F$1)*(E2:E500="")),{"—","—",0,0}),VSTACK({"Client","Invoice","Days","Amount"},SORT(r,3,FALSE),{"TOTAL OWED","","",SUM(INDEX(r,,4))}))
Example F1=2026-12-16 | Mia|INV-104|2026-11-16|800| | Jon|INV-105|2026-12-06|1200| | Mia|INV-106|2026-11-01|650|2026-11-20 | Ana|INV-107|2026-12-20|400|
Spills: Mia|INV-104|30 days|800 / Jon|INV-105|10 days|1200 / TOTAL OWED|||2000
Use collections day: one paste replaces scanning 500 rows, ageing each and sorting who to chase; overdue unpaid spill oldest first, totalled.
Check: 1 F1+C real dates not text—text never ages 2 space in Paid hides it as paid, clear it 3 text amount like $1,200 skips total, reformat 4 proof SUMIFS(D2:D500,C2:C500,"<"&$F$1,E2:E500,"=") = TOTAL OWED; higher=unpaid row lacks due date 5 #REF!=values under F3, clear F3:I500
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
