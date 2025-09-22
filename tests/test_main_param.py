import pytest
import subprocess
import sys
from pathlib import Path


CSV1 = """student_name,subject,teacher_name,date,grade
X,S1,T1,2023-10-10,5
Y,S2,T2,2023-10-11,3
"""

CSV2 = """student_name,subject,teacher_name,date,grade
X,S3,T3,2023-10-12,4
"""


def test_cli_student_performance(tmp_path: Path):
	f1 = tmp_path / "f1.csv"
	f1.write_text(CSV1, encoding="utf-8")
	f2 = tmp_path / "f2.csv"
	f2.write_text(CSV2, encoding="utf-8")

	cmd = [sys.executable,"main.py", "--files", str(f1), str(f2), "--report", "student-performance"]
	proc = subprocess.run(cmd, capture_output=True, text=True)
	assert proc.returncode == 0
	out = proc.stdout
	assert "student_name" in out and "average_grade" in out
	assert "X" in out and "4.5" in out
