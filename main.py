import numpy as np
from reader import Reader
from calculator import Calculator
from writer import Writer
from graph import Graph

# 1. Читаем исходные данные
reader: Reader = Reader()
diameter: float
minimum: float
maximum: float
diameter, minimum, maximum = reader.read()

# 2. Создаём массив из 1001 частоты
frequencies: np.ndarray = np.linspace(minimum, maximum, 1001)

# 3. Рассчитываем длины волн и ЭПР
calculator: Calculator = Calculator()
wavelengths: list[float]
results: list[float]
wavelengths, results = calculator.calculate(diameter, frequencies)

# 4. Сохраняем результат
writer: Writer = Writer()
writer.save(frequencies, wavelengths, results)

# 5. Строим график
graph: Graph = Graph()
graph.show(frequencies, results)
