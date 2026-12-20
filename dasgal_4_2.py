def load_best(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except FileNotFoundError:
        return 0

with open("best.txt", "w", encoding="utf-8") as f:
    f.write("120")

print("best.txt:", load_best("best.txt"))
print("none.txt:", load_best("none.txt"))
