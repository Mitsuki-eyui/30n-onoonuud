
class Oyutan:
    def __init__(self, ner, onoo):
        self.__ner = ner
        self.__onoo = 0
        self.onoo = onoo

    @property
    def ner(self):
        return self.__ner

    @property
    def onoo(self):
        return self.__onoo

    @onoo.setter
    def onoo(self, value):
        if(value >= 0 and value <= 100):
            self.__onoo = value
        else:
            print("Onoo buruu. 0-100 hoorond baih yostoi!")

    @property
    def unelgee(self):
        if(self.__onoo >= 90):
            return "A"
        elif(self.__onoo >= 80):
            return "B"
        elif(self.__onoo >= 70):
            return "C"
        elif(self.__onoo >= 60):
            return "D"
        else:
            return "F"


a = Oyutan("Saraa", 85)
print(a.ner, a.onoo, a.unelgee)

a.onoo = 120
print(a.ner, a.onoo, a.unelgee)

a.onoo = 95
print(a.ner, a.onoo, a.unelgee)
