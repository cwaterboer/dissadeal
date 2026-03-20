.PHONY: install lint test run worker beat migrate makemigrations

install:
	poetry install --with dev,test

lint:
	poetry run ruff check .

test:
	poetry run pytest

run:
	poetry run python manage.py runserver 0.0.0.0:8000

worker:
	poetry run celery -A config worker -l info -Q default,io_bound,cpu_bound

beat:
	poetry run celery -A config beat -l info

migrate:
	poetry run python manage.py migrate

makemigrations:
	poetry run python manage.py makemigrations
