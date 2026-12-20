with open("names.txt", "w", encoding="utf-8") as f:
    f.write("бат\nсараа\nдорж\n")

with open("names.txt", "r", encoding="utf-8") as src, open("copy.txt", "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line.upper())

with open("copy.txt", "r", encoding="utf-8") as f:
    print(f.read().strip())
