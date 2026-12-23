import xml.etree.ElementTree as XML


class Reader:
    def read(self):
        tree = XML.parse("task_rcs_02.xml")
        root = tree.getroot()

        # Выбираем четвёртый набор данных
        variant = root.find("variant[@number='4']")

        diameter = float(variant.findtext("D"))
        minimum = float(variant.findtext("fmin"))
        maximum = float(variant.findtext("fmax"))

        return diameter, minimum, maximum
