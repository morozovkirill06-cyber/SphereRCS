import xml.etree.ElementTree as XML


class Writer:
    def save(self, frequencies, wavelengths, results):
        data = XML.Element("data")

        # Записываем частоты
        frequency_data = XML.SubElement(data, "frequencydata")
        for frequency in frequencies:
            element = XML.SubElement(frequency_data, "f")
            element.text = str(frequency)

        # Записываем длины волн
        wavelength_data = XML.SubElement(data, "lambdadata")
        for wavelength in wavelengths:
            element = XML.SubElement(wavelength_data, "lambda")
            element.text = str(wavelength)

        # Записываем значения ЭПР
        rcs_data = XML.SubElement(data, "rcsdata")
        for result in results:
            element = XML.SubElement(rcs_data, "rcs")
            element.text = str(result)

        XML.indent(data, space="    ")
        text = XML.tostring(data, encoding="unicode")

        with open("result.xml", "w", encoding="utf-8") as file:
            file.write('<?xml version="1.1" encoding="UTF-8" ?>\n')
            file.write(text)
