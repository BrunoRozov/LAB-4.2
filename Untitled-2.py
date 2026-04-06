import cmath

class DiscriminantStrategy:
    def calculate_discriminant(self, a, b, c):
        pass


class OrdinaryDiscriminantStrategy(DiscriminantStrategy):
    def calculate_discriminant(self, a, b, c):
        return b*b - 4*a*c


class RealDiscriminantStrategy(DiscriminantStrategy):
    def calculate_discriminant(self, a, b, c):
        d = b*b - 4*a*c
        if d < 0:
            return float('nan')
        return d


class QuadraticEquationSolver:
    def __init__(self, strategy):
        self.strategy = strategy

    def solve(self, a, b, c):
        d = self.strategy.calculate_discriminant(a, b, c)

        # Kui diskriminant on NaN, siis tagasta kaks NaN-i
        if d != d:  # NaN kontroll
            return (complex(float('nan'), float('nan')),
                    complex(float('nan'), float('nan')))

        sqrt_d = cmath.sqrt(d)

        x1 = (-b + sqrt_d) / (2*a)
        x2 = (-b - sqrt_d) / (2*a)

        def fix(x):
            if x.imag == 0:
                return complex(x.real, 0)  # sunnib +0j
            return x

        return (fix(x1), fix(x2))
    
solver = QuadraticEquationSolver(OrdinaryDiscriminantStrategy())
print(solver.solve(1, 10, 16))