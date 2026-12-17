install:
	uv sync

build-css:
	uv run python manage.py tailwind build --force

collectstatic:
	uv run python manage.py collectstatic --no-input

migrate:
	uv run python manage.py migrate

setup: install build-css collectstatic migrate

build:
	./build.sh

render-start:
	uv run gunicorn task_manager.wsgi