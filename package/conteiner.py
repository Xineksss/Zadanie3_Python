from abc import *
from math import *
from typing import *


class Subscriptable(type):
    def __getitem__(cls, k):
        return cls.items[k]

class ReservoirClass(metaclass=Subscriptable):

    MATERIALS = {  # [0] - плотность; [1] - цена
        "Сталь": [7850, 200],
        "Титановый_Сплав": [4500, 1000],
        "Латунь": [8500, 400],
        "Алюминиевый_Сплав": [2700, 300],
        "Полимерный_Композит": [1650, 600],
    }
    items = []

    def __init__(self, material, emkost, koeffc):
        self.material = str(material)
        self.density = self.MATERIALS[self.material][0]
        self.price = self.MATERIALS[self.material][1]
        self.__emkost = emkost
        self.__koeffC = koeffc
        self.__HH = 0
        self.__RR = 0
        self.__FF = 0
        self.__class__.items.append(self)

    @property
    def emkost(self):
        return self.__emkost

    @property
    def koeffC(self):
        return self.__koeffC

    @property
    def HH(self):
        return self.__HH

    @property
    def RR(self):
        return self.__RR

    @property
    def FF(self):
        return self.__FF

    @abstractmethod
    def Fpoverchnosti(self, H):
        pass

    @abstractmethod
    def FiR(self, H):
        pass

    @abstractmethod
    def RaschetOptimParametrov(self):
        pass

    @abstractmethod
    def tabulirovanie(self, n):
        pass


    def optimal_values(self, Hopt, Ropt, Fopt):
        self.__HH = Hopt
        self.__RR = Ropt
        self.__FF = Fopt

    def optimizaciya(self):
        Hopt, Ropt, Fopt = self.RaschetOptimParametrov()
        self.optimal_values(Hopt, Ropt, Fopt)

    def stoimost(self): # (толщина, функция, плотность, цена за 1 кг)
        th = self.RR - (self.RR * self.koeffC)
        return th * self.FF * self.density * self.price

    def __str__(self):
        return (
            f" V = {self.emkost},\n"
            f"  c = {self.koeffC},\n"
            f"  Hopt = {self.HH},\n"
            f"  Ropt = {self.RR},\n"
            f"  Fopt = {self.FF},\n"
            f"  material = {self.material}\n"
        )