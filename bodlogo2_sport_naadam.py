from abc import ABC, abstractmethod


class Guidag(ABC):
    @abstractmethod
    def guih(self):
        pass


class Usardag(ABC):
    @abstractmethod
    def usrah(self):
        pass


class Shiddeg(ABC):
    @abstractmethod
    def shideh(self):
        pass


class Sagsanbombogchin(Guidag, Usardag, Shiddeg):
    def guih(self):
        print("Сагсан бөмбөгчин: талбайгаар гүйлээ")

    def usrah(self):
        print("Сагсан бөмбөгчин: сагс руу үсэрлээ")

    def shideh(self):
        print("Сагсан бөмбөгчин: бөмбөг шидлээ")


class Guigch(Guidag):
    def guih(self):
        print("Гүйгч: 100 метр гүйлээ")


class Tuulai(Guidag, Usardag):
    def guih(self):
        print("Туулай: хурдан гүйлээ")

    def usrah(self):
        print("Туулай: бут дээгүүр үсэрлээ")


def guih_tsag(oroltsogchid):
    print("== Гүйх ==")
    for o in oroltsogchid:
        if isinstance(o, Guidag):
            o.guih()


def usrah_tsag(oroltsogchid):
    print("== Үсрэх ==")
    for o in oroltsogchid:
        if isinstance(o, Usardag):
            o.usrah()


def shideh_tsag(oroltsogchid):
    print("== Шидэх ==")
    for o in oroltsogchid:
        if isinstance(o, Shiddeg):
            o.shideh()


oroltsogchid = [Sagsanbombogchin(), Guigch(), Tuulai()]
guih_tsag(oroltsogchid)
usrah_tsag(oroltsogchid)
shideh_tsag(oroltsogchid)
