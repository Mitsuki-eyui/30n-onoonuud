with open("a.txt", "w", encoding="utf-8") as f:
    f.write("Алим")
with open("c.txt", "w", encoding="utf-8") as f:
    f.write("Чангаанз")

for fname in ["a.txt", "b.txt", "c.txt"]:
    try:
        f = open(fname, "r", encoding="utf-8")
    except FileNotFoundError:
        print(f"{fname} алга")
    else:
        with f:
            print(f"{fname}: {f.read().strip()}")
