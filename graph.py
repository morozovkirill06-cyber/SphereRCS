import matplotlib.pyplot as pyplot
import numpy as np


class Graph:
    def show(
        self, frequencies: np.ndarray, results: list[float]
    ) -> None:
        # Строим график и подписываем оси
        pyplot.plot(frequencies, results)
        pyplot.xlabel("Частота, Гц")
        pyplot.ylabel("ЭПР, м²")

        # Показываем график
        pyplot.show()
