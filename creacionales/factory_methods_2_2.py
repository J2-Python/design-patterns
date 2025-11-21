from abc import ABC, abstractmethod
from helpers.colors import RESET, Color


#! Equivalente a una interface
class Report(ABC):
    @abstractmethod
    def generate(self):
        pass


class SalesReport(Report):
    def generate(self):
        print(f"Generando reporte de {Color.BLUE.value}ventas {RESET}")
    


class InventoryReport(Report):
    def generate(self):
        print(f"Generando reporte de {Color.RED.value}Inventario{RESET}")


class ReportFactory(ABC):
    @abstractmethod
    def create_report(self) -> Report:
        pass

    def generate_report(self):
        report = self.create_report()
        report.generate()


class SalesReportFactory(ReportFactory):
    #! Sobreescribimos el metodo create_report()
    def create_report(self) -> Report:
        return SalesReport()


class InventoryReportFactory(ReportFactory):
    def create_report(self) -> Report:
        return InventoryReport()


def main():
    report_factory: ReportFactory
    report_type = input("Que tipo de reporte desea: sales/inventory: ")
    match (report_type):
        case "sales":
            report_factory = SalesReportFactory()
        case "beef":
            report_factory = InventoryReportFactory()

        case _:
            raise ValueError(f"reporte desconocido {report_type}")
    report_factory.generate_report()


main()
