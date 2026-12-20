class Baraa:
    def __init__(self, ner, une, too):
        self.ner = ner
        self.__une = une
        self.__too = too

    @property
    def une(self):
         return self.__une

    @une.setter
    def une(self, value):
        if value > 0:
            self.__une = value
        else:
            print("Une must be a positive value")

    @property
    def too(self):
        return self.__too

    @too.setter
    def too(self, value):
        if value > 0:
            self.__too = value
        else:
            print("Too must be a positive value")

a = Baraa("Talh", 2500, 10)
print(a.ner, a.une, a.too)
a.une = 0
a.too = -3
print(a.ner, a.une, a.too)
a.une = 2800
a.too = 7
print(a.ner, a.une, a.too)
