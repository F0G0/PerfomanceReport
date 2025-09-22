from typing import Dict
from .base_class import Report


class Registry:
    def __init__(self) -> None:
        self._name_to_report: Dict[str, Report] = {}

    def register(self, report: Report) -> None:
        if report.name in self._name_to_report:
            raise ValueError(f"Репорт уже зарегестрирован: {report.name}")
        self._name_to_report[report.name] = report

    def get(self, name: str) -> Report:
        try:
            return self._name_to_report[name]
        except KeyError:
            raise KeyError(f"Не удалось найти репорт: {name}")
