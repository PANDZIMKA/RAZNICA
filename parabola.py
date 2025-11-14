import math
import numpy as np
import matplotlib.pyplot as plt


# Базовый класс: a * x^2
class QuadraticBase:
    def __init__(self, a):
        self.a = a

    def f(self, x):
        return self.a * x**2

    def roots(self):
        # Уравнение: a*x^2 = 0 → x = 0
        return [0]

    def __str__(self):
        return f"f(x) = {self.a}*x^2"

    def plot(self):
        x_vals = np.linspace(-10, 10, 400)
        y_vals = self.f(x_vals)

        plt.plot(x_vals, y_vals, label=str(self))
        for r in self.roots():
            plt.plot(r, 0, "ro", label=f"Корень: x={r:.2f}")
        plt.axhline(0, color="black", linewidth=0.5)
        plt.axvline(0, color="black", linewidth=0.5)
        plt.xlabel("x")
        plt.ylabel("f(x)")
        plt.title("График функции")
        plt.legend()
        plt.grid(True)
        plt.show()


# Подкласс: a * x^2 + b * x
class QuadraticLinear(QuadraticBase):
    def __init__(self, a, b):
        super().__init__(a)
        self.b = b

    def f(self, x):
        return self.a * x**2 + self.b * x

    def roots(self):
        if self.a == 0:
            return ["Нет решения (a=0)"]
        return [0, -self.b / self.a]

    def __str__(self):
        return f"f(x) = {self.a}*x^2 + {self.b}*x"


# Подкласс: a * x^2 + b * x + c
class QuadraticFull(QuadraticLinear):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c

    def f(self, x):
        return self.a * x**2 + self.b * x + self.c

    def roots(self):
        if self.a == 0:
            if self.b == 0:
                return ["Нет решений" if self.c != 0 else "Бесконечно много решений"]
            return [-self.c / self.b]

        D = self.b**2 - 4*self.a*self.c
        if D < 0:
            return ["Нет действительных корней"]
        elif D == 0:
            return [-self.b / (2*self.a)]
        else:
            x1 = (-self.b + math.sqrt(D)) / (2*self.a)
            x2 = (-self.b - math.sqrt(D)) / (2*self.a)
            return [x1, x2]

    def __str__(self):
        return f"f(x) = {self.a}*x^2 + {self.b}*x + {self.c}"


# === Пример использования ===
if __name__ == "__main__":
    q1 = QuadraticBase(2)
    print("Корни q1:", q1.roots())
    q1.plot()

    q2 = QuadraticLinear(2, -4)
    print("Корни q2:", q2.roots())
    q2.plot()

    q3 = QuadraticFull(1, -3, 2)
    print("Корни q3:", q3.roots())
    q3.plot()
