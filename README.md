# Анализатор страниц на FastAPI

[![hexlet-check](https://github.com/AlinaKustova/python-project-317/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/AlinaKustova/python-project-317/actions/workflows/hexlet-check.yml)
[![Lint](https://github.com/AlinaKustova/python-project-317/actions/workflows/lint.yml/badge.svg)](https://github.com/AlinaKustova/python-project-317/actions/workflows/lint.yml)

Page Analyzer - веб-приложение на FastAPI, которое проверяет указанные страницы на SEO-пригодность и сохраняет результаты проверок в базе данных.

Ссылка на приложение: https://python-project-317-e6c4.onrender.com

Учебный проект Хекслета: https://ru.hexlet.io/programs/python

## Стек

- Python 3.14
- FastAPI
- SQLModel, SQLAlchemy, Alembic
- PostgreSQL, asyncpg
- Jinja2, Tailwind CSS
- httpx, BeautifulSoup4
- uv, ruff, pytest
- Docker, Render.com

## Переменные окружения

Для работы приложению нужны переменные окружения:

- `DATABASE_URL` — строка подключения к PostgreSQL (например, `postgresql+asyncpg://user:password@localhost:5432/page_analyzer`);
- `SECRET_KEY` — секретный ключ для сессий и флеш-сообщений.

Пример лежит в файле `.env.example`. Для локального запуска скопируйте его в `.env` и заполните значения:

```bash
cp .env.example .env
```

## Установка и запуск

```bash
git clone https://github.com/AlinaKustova/python-project-317.git
cd python-project-317
uv sync
cp .env.example .env
make setup
make dev
```

## Команды

- `make install` / `uv sync` — установка зависимостей
- `make dev` / `uv run fastapi dev --port 8000` — запуск в dev-режиме
- `make start` / `uv run fastapi run --port 8000 --workers 4` — production-запуск
- `make render-start` — запуск на Render (1 воркер)
- `make lint` / `uv run ruff check .` — линтер
- `make test` / `uv run pytest -vv` — тесты
- `make setup` - установка зависимостей, сборка стилей и применение миграций
- `make build-css` / `npm run build:css` - сборка Tailwind CSS
- `make migrate` / `uv run alembic upgrade head` - применение миграций Alembic
- `make reset-db` - откат и повторное применение миграций

## Деплой

Деплой на [render.com](https://render.com/) через `Dockerfile` (`make build` и `make render-start`). В настройках сервиса задаются `SECRET_KEY` и `DATABASE_URL`.

<details>
<summary>Автоматические тесты Хекслета</summary>

Запускаются на каждый коммит через `.github/workflows/hexlet-check.yml`.

</details>
