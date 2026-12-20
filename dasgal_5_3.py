import csv

with open("menu.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["хоол", "үнэ"])
    writer.writerow(["Бууз", 1500])

with open("menu.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Хуушуур", 2000])

with open("menu.csv", "r", encoding="utf-8") as f:
    print(f.read().strip())
