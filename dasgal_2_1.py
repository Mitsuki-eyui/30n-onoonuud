with open("city.txt", "w", encoding="utf-8") as f:
    f.write("Монгол\n")
    f.write("Улаанбаатар\n")
    f.write("Дархан\n")

with open("city.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    print("Мөрийн тоо:", len(lines))
