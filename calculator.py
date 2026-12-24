import numpy as np
from scipy.special import spherical_jn, spherical_yn


class Calculator:
    def calculate(
        self, diameter: float, frequencies: np.ndarray
    ) -> tuple[list[float], list[float]]:
        # Исходные параметры и списки результатов
        radius: float = diameter / 2
        c: int = 299792458
        wavelengths: list[float] = []
        results: list[float] = []

        frequency: np.float64
        for frequency in frequencies:
            # Длина волны, волновое число и аргумент kr
            wavelength: float = c / float(frequency)
            k: float = 2 * np.pi / wavelength
            x: float = k * radius

            # Определяем число членов ряда и их номера
            n_max: int = int(x + 4 * x**(1 / 3)) + 10
            n: np.ndarray = np.arange(1, n_max + 1)

            # Сферические функции Бесселя (формула 4)
            j: np.ndarray = spherical_jn(n, x)
            y: np.ndarray = spherical_yn(n, x)
            h: np.ndarray = j + 1j * y

            j_previous: np.ndarray = spherical_jn(n - 1, x)
            y_previous: np.ndarray = spherical_yn(n - 1, x)
            h_previous: np.ndarray = j_previous + 1j * y_previous

            # Коэффициенты a и b (формулы 2 и 3)
            a: np.ndarray = j / h
            numerator: np.ndarray = x * j_previous - n * j
            denominator: np.ndarray = x * h_previous - n * h
            b: np.ndarray = numerator / denominator

            # Суммируем ряд и рассчитываем ЭПР (формула 1)
            terms: np.ndarray = (-1)**n * (n + 0.5) * (b - a)
            total: complex = complex(np.sum(terms))
            sigma: float = wavelength**2 / np.pi * abs(total)**2

            wavelengths.append(wavelength)
            results.append(sigma)

        return wavelengths, results
