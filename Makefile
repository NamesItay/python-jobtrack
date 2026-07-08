PYTHONPATH=src
PYTHON=python3

.PHONY: run test clean demo

run:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m jobtrack.cli

test:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m unittest discover -s tests -v

demo:
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m jobtrack.cli add --company Google --role "Software Intern" --status APPLIED --date 2026-07-08 --notes "Applied through careers page"
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m jobtrack.cli add --company Microsoft --role "Backend Developer" --status INTERVIEW --date 2026-07-09
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m jobtrack.cli list
	PYTHONPATH=$(PYTHONPATH) $(PYTHON) -m jobtrack.cli stats

clean:
	rm -rf data/jobtrack.db .pytest_cache __pycache__ src/jobtrack/__pycache__ tests/__pycache__
