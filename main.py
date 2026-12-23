import numpy
from reader import Reader
from calculator import Calculator
from writer import Writer
from graph import Graph

# 1. Читаем исходные данные
reader = Reader()
diameter, minimum, maximum = reader.read()

# 2. Создаём массив из 1001 частоты
frequencies = numpy.linspace(minimum, maximum, 1001)

# 3. Рассчитываем длины волн и ЭПР
calculator = Calculator()
wavelengths, results = calculator.calculate(diameter, frequencies)

# 4. Сохраняем результат
writer = Writer()
writer.save(frequencies, wavelengths, results)

# 5. Строим график
graph = Graph()
graph.show(frequencies, results)
