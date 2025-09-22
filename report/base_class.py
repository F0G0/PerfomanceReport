from abc import ABC, abstractmethod
from typing import List, TypedDict


class ReportResult(TypedDict):
    headers: List[str]
    rows: List[List[str]]


class Report(ABC):
    name: str

    @abstractmethod
    def generate(self, rows: List) -> ReportResult:
        """Метод generate задаёт простой контракт:
        на вход список строк CSV,
        на выход — готовые headers и rows для табличного вывода."""
        raise NotImplementedError("Необходимо добавить метод генерации отчета")
