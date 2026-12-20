filename = input("Файлын нэр: ")
try:
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())
except FileNotFoundError:
    print(f"{filename} файл олдсонгүй")
