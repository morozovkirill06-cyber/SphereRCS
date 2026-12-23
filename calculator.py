import numpy
from scipy.special import spherical_jn, spherical_yn


class Calculator:
    def calculate(self, diameter, frequencies):
        radius = diameter / 2
        c = 299792458
        wavelengths = []
        results = []

        for frequency in frequencies:
            wavelength = c / frequency
            k = 2 * numpy.pi / wavelength
            x = k * radius
            total = 0

            for n in range(1, 51):
                # Функции Бесселя и формула (4)
                j = spherical_jn(n, x)
                y = spherical_yn(n, x)
                h = j + 1j * y

                j_previous = spherical_jn(n - 1, x)
                y_previous = spherical_yn(n - 1, x)
                h_previous = j_previous + 1j * y_previous

                # Формулы (2) и (3)
                a = j / h
                numerator = x * j_previous - n * j
                denominator = x * h_previous - n * h
                b = numerator / denominator

                # Добавляем один член ряда
                term = (-1)**n * (n + 0.5) * (b - a)
                total = total + term

            # Формула (1)
            sigma = wavelength**2 / numpy.pi * abs(total)**2

            wavelengths.append(wavelength)
            results.append(sigma)

        return wavelengths, results
