foods = ["махан бууз", "хуушуур", "ногоотой бууз", "цай"]
with open("foods.txt", "w", encoding="utf-8") as f:
    for item in foods:
        f.write(item + "\n")

with open("foods.txt", "r", encoding="utf-8") as f:
    for line in f:
        if "бууз" in line:
            print(line.strip())
