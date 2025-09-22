import argparse
import csv
from pathlib import Path
from typing import List, Iterable
from tabulate import tabulate

from report.registry import Registry
from report.student_performance import StudentPerformanceReport


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="student_reports",
        description="Создает отчеты из csv файла успеваемости.",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
    )
    parser.add_argument(
        "--report",
        choices=["student-performance"],
        required=True,
    )
    return parser


def register_reports() -> Registry:
    registry = Registry()
    registry.register(StudentPerformanceReport())
    return registry

def load_csv_rows(files: Iterable[str | Path]) -> List:
    rows = []
    for file_path in files:
        path = Path(file_path)
        with path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            for row in reader:
                rows.append(row)
    return rows


def main(argv: List[str] | None = None):
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    registry = register_reports()
    report = registry.get(args.report)

    rows = load_csv_rows(args.files)
    result_table = report.generate(rows)

    print(tabulate(result_table["rows"], headers=result_table["headers"], tablefmt="grid"))

if __name__ == "__main__":
    main()