with open("data.txt", "w", encoding="utf-8") as f:
    f.write("100\n0\n")

f = open("data.txt", "r", encoding="utf-8")
try:
    a = int(f.readline().strip())
    b = int(f.readline().strip())
    print(a / b)
except ZeroDivisionError:
    print("0-д хувааж болохгүй!")
finally:
    f.close()
    print("Файл хаагдлаа:", f.closed)
