def first_line(filename):
    f = open(filename, "r", encoding="utf-8")
    try:
        return f.readline().strip()
    finally:
        f.close()
        print("Файлыг хаалаа")

with open("poem.txt", "w", encoding="utf-8") as f:
    f.write("Монгол түмэн\n")

print(first_line("poem.txt"))
