.PHONY: setup run test

setup:
	cp .env.example .env
	pip install -r requirements.txt

run:
	python -m src.main

test:
	pytest -v
