from .conteiner import ReservoirClass
from math import *
from scipy.optimize import *
import numpy as np

class ReservoirTrianglePentagon(ReservoirClass):

    def FiR(self, H):
        pi = 3.1416
        return (self.emkost / (H * (3 * tan(pi / 3) - 5 * self.koeffC ** 2 * tan(pi / 5)))) ** 0.5

    def Fpoverchnosti(self, H):
        pi = 3.1416
        R = self.FiR(H)
        return 2 * (3 * R ** 2 * tan(pi / 3) - 5 * self.koeffC ** 2 * R ** 2 * tan(pi / 5)) \
            + (6 * R * tan(pi / 3) + 10 * self.koeffC * R * tan(pi / 5)) * H

    def RaschetOptimParametrov(self):
        h0 = self.emkost ** (1 / 3)
        hmin = h0 / 3
        hmax = h0 * 2

        result = minimize_scalar(
            self.Fpoverchnosti,
            bounds=(hmin, hmax),
            method="bounded"
        )

        Hopt = float(result.x)
        Ropt = float(self.FiR(Hopt))
        Fopt = float(result.fun)

        return Hopt, Ropt, Fopt

    def tabulirovanie(self, n):
        h0 = self.emkost ** (1 / 3)
        hmin = h0 / 3
        hmax = 2 * h0
        hvalues = np.linspace(hmin, hmax, n)
        for h in hvalues:
            f = self.Fpoverchnosti(h)
            yield float(h), float(f)