class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo

    def unelgee(self):
        if self.onoo >= 90:
            return "A"
        if self.onoo >= 80:
            return "B"
        if self.onoo >= 70:
            return "C"
        if self.onoo >= 60:
            return "D"
        return "F"

    def __str__(self):
        return f"{self.ner}: {self.onoo} ({self.unelgee()})"


if __name__ == "__main__":
    print("oyutan.py шалгалт")
    print(Oyutan("Туршилт", 95))
    print(Oyutan("Туршилт", 50))
