from typing import TextIO
import numpy as np


class Writer:
    def save(
        self,
        frequencies: np.ndarray,
        wavelengths: list[float],
        results: list[float]
    ) -> None:
        file: TextIO
        with open("result.xml", "w", encoding="utf-8") as file:
            # Заголовок XML и корневой элемент
            file.write('<?xml version="1.1" encoding="UTF-8" ?>\n')
            file.write("<data>\n")

            # Записываем частоты
            file.write("    <frequencydata>\n")
            frequency: np.float64
            for frequency in frequencies:
                file.write(f"        <f>{frequency}</f>\n")
            file.write("    </frequencydata>\n")

            # Записываем длины волн
            file.write("    <lambdadata>\n")
            wave: float
            for wave in wavelengths:
                file.write(f"        <lambda>{wave}</lambda>\n")
            file.write("    </lambdadata>\n")

            # Записываем значения ЭПР
            file.write("    <rcsdata>\n")
            result: float
            for result in results:
                file.write(f"        <rcs>{result}</rcs>\n")
            file.write("    </rcsdata>\n")
            file.write("</data>")
