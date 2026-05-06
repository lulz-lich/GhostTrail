.PHONY: install lint test build check demo report clean

install:
	python -m pip install -e .[dev]

lint:
	ruff check ghosttrail tests

test:
	pytest -q

build:
	python -m build

check: lint test build

demo:
	python -m ghosttrail.cli simulate examples/authorized_tabletop.json --details

report:
	python -m ghosttrail.cli report examples/authorized_tabletop.json --output reports/demo.md --json-output reports/demo.json

clean:
	python -c "from pathlib import Path; import shutil; [shutil.rmtree(p, ignore_errors=True) for p in ['.pytest_cache','.ruff_cache','htmlcov','build','dist','ghosttrail.egg-info']]; reports=Path('reports'); [f.unlink() for f in reports.glob('*.md') if f.is_file()]; [f.unlink() for f in reports.glob('*.json') if f.is_file()]"
