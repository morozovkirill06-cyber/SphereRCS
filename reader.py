import xml.etree.ElementTree as XML


class Reader:
    def read(self) -> tuple[float, float, float]:
        # Открываем XML-файл и выбираем набор данных №4
        file_name: str = "task_rcs_02.xml"
        tree: XML.ElementTree = XML.parse(file_name)
        root: XML.Element = tree.getroot()
        variant: XML.Element | None = root.find(
            "variant[@number='4']"
        )

        if variant is None:
            raise ValueError("Набор данных не найден")

        # Читаем диаметр и границы диапазона частот
        diameter: float = float(variant.findtext("D", ""))
        minimum: float = float(variant.findtext("fmin", ""))
        maximum: float = float(variant.findtext("fmax", ""))

        return diameter, minimum, maximum
