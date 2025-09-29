run:
	uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
lint:
	uv run ruff check . --fix
fmt:
	uv run black .
typecheck:
	uv run mypy app
test:
	uv run pytest
all: lint fmt typecheck test