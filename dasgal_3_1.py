with open("ages.txt", "w", encoding="utf-8") as f:
    f.write("18\n19\nхорин\n")

f = open("ages.txt", "r", encoding="utf-8")
try:
    total = 0
    for line in f:
        total += int(line.strip())
    print("Нийт:", total)
except ValueError:
    print("Тоо биш мөр олдлоо")
finally:
    f.close()
    print("Файл хаагдлаа")
