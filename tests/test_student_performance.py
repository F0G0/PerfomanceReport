import pytest
from pathlib import Path

from main import load_csv_rows
from report.student_performance import StudentPerformanceReport

CSV1 = """student_name,subject,teacher_name,date,grade
Семенова Елена,Английский язык,Ковалева Анна,2023-10-10,5
Титов Владислав,География,Орлов Сергей,2023-10-12,4
"""

CSV2 = """student_name,subject,teacher_name,date,grade
Семенова Елена,География,Орлов Сергей,2023-10-15,4
Власова Алина,Биология,Ткаченко Наталья,2023-10-15,5
"""


def write_tmp(tmp_path: Path, name: str, content: str) -> Path:
	p = tmp_path / name
	p.write_text(content, encoding="utf-8")
	return p


def test_load_and_student_performance(tmp_path: Path):
	f1 = write_tmp(tmp_path, "f1.csv", CSV1)
	f2 = write_tmp(tmp_path, "f2.csv", CSV2)

	rows = load_csv_rows([f1, f2])
	report = StudentPerformanceReport()
	res = report.generate(rows)

	assert res["headers"] == ["student_name", "average_grade"]
	# Expected averages:
	# Семенова Елена: (5 + 4) / 2 = 4.5
	# Власова Алина: 5
	# Титов Владислав: 4
	assert res["rows"][0] == ["Власова Алина", "5.00"]
	assert [r[0] for r in res["rows"]] == [
		"Власова Алина",
		"Семенова Елена",
		"Титов Владислав",
	]
