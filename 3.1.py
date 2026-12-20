class Hereglegch:
    def __init__(self, ner):
        self.ner = ner
        self.__nuuts_ug = 1234

    def newtreh(self, ug):
        self.ug = ug
        if(ug == self.__nuuts_ug):
            print("Amjilttai")
        else:
            print("Nuuts ug buruu")
            
    def nuuts_ug_solih(self, huucin, shine):
        if(huucin == self.__nuuts_ug):
            self.__nuuts_ug = shine
            print("Nuuts ug amjilttai soligdson")
        else:
            print("Nuuts ug buruu")
a = Hereglegch("Bat")
a.newtreh(0000)
a.nuuts_ug_solih(1234, 5678)