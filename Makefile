# Cross-platform Makefile for Windows, Mac, Linux
PYTHON = python
VENV = lexa_env

.PHONY: install run test lint

help:
	@echo "Commands:"
	@echo "  make install  - Create venv and install requirements"
	@echo "  make run      - Run FastAPI server"
	@echo "  make test     - Run pytest"
	@echo "  make lint     - Run linter"

install:
	$(PYTHON) -m venv $(VENV)
	@echo "Please run the activation command manually if you want to enter the venv:"
	@echo "Windows: .\$(VENV)\Scripts\activate"
	@echo "Unix: source $(VENV)/bin/activate"
	-$(VENV)/bin/pip install -r requirements.txt || .\$(VENV)\Scripts\pip install -r requirements.txt

run:
	-$(VENV)/bin/uvicorn backend.main:app --reload || .\$(VENV)\Scripts\uvicorn backend.main:app --reload

test:
	-$(VENV)/bin/pytest tests/ || .\$(VENV)\Scripts\pytest tests/

lint:
	-$(VENV)/bin/flake8 backend/ tests/ || .\$(VENV)\Scripts\flake8 backend/ tests/
