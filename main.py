import random
from delguur import Baraa, Sags

s = Sags()
s.nemeh(Baraa("Талх", 2500))
s.nemeh(Baraa("Сүү", 3000))
s.nemeh(Baraa("Алим", 4000))

try:
    s.nemeh("Чихэр")
except TypeError as e:
    print(f"Алдаа: {e}")

for b in s.baraaguud:
    print(b)

niit = s.niit()
print(f"{len(s)} бараа, нийт {niit}")

random.seed(3)
huvi = random.choice([5, 10, 15, 20])
toloh = niit - niit * huvi // 100
print(f"Азын хөнгөлөлт: {huvi}%")
print(f"Төлөх: {toloh}")
