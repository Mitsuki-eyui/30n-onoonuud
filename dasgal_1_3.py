f = open("scores.txt", "w", encoding="utf-8")
f.write("80\n")
f.write("95\n")
f.write("70\n")
f.close()

f = open("scores.txt", "r", encoding="utf-8")
scores = [int(line.strip()) for line in f]
f.close()

total = sum(scores)
avg = total / len(scores)
print("Нийт:", total)
print(f"Дундаж: {avg:.1f}")
