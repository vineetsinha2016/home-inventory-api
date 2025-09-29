# 🏠 Home Inventory API

A modern **FastAPI**-powered REST service to manage your home inventory — items, categories, and more.  
Built with Python 3.11+, type safety, and developer happiness in mind. ✨

---

## 📦 Features

- ⚡ **FastAPI** — high-performance Python web framework
- 🔒 **Pydantic Settings** — strict, typed config management
- 🛠️ **Structured Project Layout** — scalable for real apps
- 🧪 **Pytest** + **HTTPX** — async test suite
- 🖇️ **Ruff** + **Black** + **Mypy** — lint, format, type-check
- ♻️ **Hot reload** — edit code, refresh instantly
- 🌱 Start with in-memory DB → swap to SQLite/Postgres easily

---

## 🚀 Getting Started

### 1. Clone & enter
```bash
git clone https://github.com/yourusername/home-inventory-api.git
cd home-inventory-api
```

### 2. Setup environment
```bash
brew install uv
uv init --package
uv add fastapi uvicorn[standard] pydantic-settings python-dotenv
uv add --dev ruff black mypy pytest httpx pytest-asyncio
```
### 3. Run the server
```
uv run uvicorn app.main:app --reload --port 8000
```

## 🛡️ Code Quality

- Lint → uv run ruff check . --fix
- Format → uv run black .
- Type-check → uv run mypy app
- All at once → make all

## 🌟 Roadmap

 - SQLite persistence with SQLModel
 - Authentication (JWT / OAuth2)
 - Categories & tags for items
 - File uploads (scan manuals, receipts)
 - Dockerfile for deployment