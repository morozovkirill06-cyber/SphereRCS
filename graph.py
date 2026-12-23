import matplotlib.pyplot as pyplot


class Graph:
    def show(self, frequencies, results):
        pyplot.plot(frequencies, results)
        pyplot.xlabel("Частота, Гц")
        pyplot.ylabel("ЭПР, м²")
        pyplot.show()
