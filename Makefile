.PHONY: dev install test

install:
	pip install -r requirements-dev.txt

dev:
	uvicorn app.main:app --reload --reload-include "*.yaml"

test:
	pytest