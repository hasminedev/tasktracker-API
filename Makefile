.PHONY: help install run test lint format clean
PY := .venv/bin/python
PIP := .venv/bin/pip

help:     ## list the available targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

install:  ## create venv and install runtime + dev dependencies
	test -d .venv || python3.12 -m venv .venv
	$(PIP) install --quiet -r requirements.txt -r requirements-dev.txt

run:      ## start the development server
	.venv/bin/flask --app app run --debug

test:     ## run the test suite (TP3)
	$(PY) -m pytest --cov=app --cov-report=term-missing --cov-fail-under=80
lint:
	.venv/bin/ruff check app tests
	.venv/bin/black --check app tests

format:
	.venv/bin/black app tests
	.venv/bin/ruff check --fix app tests

clean:    ## remove venv and caches
	rm -rf .venv .pytest_cache .ruff_cache **/__pycache__

.PHONY: build

build: lint test
	rm -rf dist build *.egg-info
	$(PY) -m build --wheel
	ls -l dist/
