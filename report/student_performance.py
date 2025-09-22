from collections import defaultdict
from typing import List, Dict

from .base_class import Report, ReportResult


class StudentPerformanceReport(Report):
    name = "student-performance"

    def generate(self, rows: List) -> ReportResult:
        grades_by_student = defaultdict(list)
        for r in rows:
            grades_by_student[r.get("student_name".strip())].append(float(r.get("grade").strip()))

        averages: List[tuple[str, float]] = []
        for student, grades in grades_by_student.items():
            if not grades:
                continue
            avg = sum(grades) / len(grades)
            averages.append((student, avg))

        averages.sort(key=lambda x: (-x[1], x[0]))

        headers = ["student_name", "average_grade"]
        rows_out = [[student, f"{avg:.2f}"] for student, avg in averages]
        return {"headers": headers, "rows": rows_out}
