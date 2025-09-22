import pytest

from report.base_class import Report
from report.registry import Registry


class DummyReport(Report):
	name = "dummy"

	def generate(self, rows):
		return {"headers": ["a"], "rows": [["b"]]}


def test_register_and_get():
	reg = Registry()
	rep = DummyReport()
	reg.register(rep)
	assert reg.get("dummy") is rep


def test_register_duplicate():
	reg = Registry()
	reg.register(DummyReport())
	with pytest.raises(ValueError):
		reg.register(DummyReport())


def test_get_unknown():
	reg = Registry()
	with pytest.raises(KeyError):
		reg.get("missing")
