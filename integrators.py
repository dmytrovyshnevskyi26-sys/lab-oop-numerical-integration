"""Модуль реалізації класів чисельного інтегрування."""


class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        self.validate_bounds(a, b)
        self.func = func
        self.a = float(a)
        self.b = float(b)

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""
        a = params.get("a")
        b = params.get("b")
        return cls(func, a, b)

    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""
        if a >= b:
                    raise ValueError("Нижня межа a повинна бути меншою за верхню межу b.")

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        n = initial_n
        i_h = self.integrate(n)
        divisor = 2 ** self.order - 1
        while True:
            n_next = n * 2
            i_h2 = self.integrate(n_next)
            error = abs(i_h2 - i_h) / divisor
        
            if error <= eps:
                refined_value = i_h2 + (i_h2 - i_h) / divisor
                return {
                    "value": refined_value,
                    "n_min": n_next,
                    "error": error,
             }
        
        n = n_next
        i_h = i_h2

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return (
                    f"{self.method_name} на відрізку [{self.a}; {self.b}] "
                    f"(порядок точності O(h^{self.order}))"
                )


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = 2
    method_name = "Формула прямокутників"
    
    def __init__(self, func, a, b):
        super().__init__(func, a, b)
    
    def integrate(self, n):
    
        h = (self.b - self.a) / n
        total = 0.0
        for i in range(n):
            midpoint = self.a + (i + 0.5) * h
            total += self.func(midpoint)
        return h * total


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        super().__init__(func, a, b)

    def integrate(self, n):

        h = (self.b - self.a) / n
        inner_sum = 0.0
        for i in range(1, n):
            x_i = self.a + i * h
            inner_sum += self.func(x_i)
        return h * (0.5 * (self.func(self.a) + self.func(self.b)) + inner_sum)


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = 4
    method_name = "Формула Сімпсона"
 
    def __init__(self, func, a, b):
        super().__init__(func, a, b)
 
    def integrate(self, n):
 
        h = (self.b - self.a) / n
        odd_sum = 0.0
        even_sum = 0.0
 
        for i in range(1, n):
            x_i = self.a + i * h
            if i % 2 == 1:
                odd_sum += self.func(x_i)
            else:
                even_sum += self.func(x_i)
 
        return (h / 3.0) * (self.func(self.a) + self.func(self.b) + 4.0 * odd_sum + 2.0 * even_sum)
