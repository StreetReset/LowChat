# Low Chat

## Описание

Low Chat — локальный веб-чат с ИИ-моделью, работающий через Ollama. Backend на FastAPI принимает сообщения, передаёт их модели Qwen и сохраняет историю в SQLite. Интерфейс раздаётся тем же сервером, поэтому отдельный frontend-сервер не требуется.

Все запросы к модели выполняются локально на компьютере пользователя.

## Скриншот

<p align="center">
  <img src="docs/app-preview.png" alt="Интерфейс Low Chat" width="900" />
</p>

## Стек

- Python 3.14+
- FastAPI и Uvicorn
- Ollama
- Qwen 3 1.7B
- SQLAlchemy и aiosqlite
- SQLite
- HTML, CSS и JavaScript
- uv

## Структура проекта

```text
Low_chat/
├── backend/
│   ├── app/
│   │   ├── db/                 # Подключение к базе данных
│   │   ├── genai/              # Взаимодействие с Ollama
│   │   ├── models/             # SQLAlchemy-модели
│   │   ├── schemas/            # Pydantic-схемы
│   │   ├── config.py           # Настройки приложения
│   │   └── main.py             # FastAPI и маршруты
│   └── run.py                  # Точка запуска backend
├── frontend/
│   └── chat.html               # Интерфейс чата
├── .python-version             # Версия Python для uv
├── pyproject.toml              # Метаданные и зависимости
├── uv.lock                     # Зафиксированные версии зависимостей
└── README.md                   # Документация
```

Файл `backend/test.db` создаётся автоматически при первом запуске и не добавляется в Git.

## Установка

### 1. Установите зависимости

Проект использует менеджер пакетов [uv](https://docs.astral.sh/uv/). В корне проекта выполните:

```bash
uv sync
```

### 2. Установите Ollama и модель

1. Установите [Ollama](https://ollama.com/).
2. Загрузите модель, используемую проектом:

   ```bash
   ollama pull qwen3:1.7b
   ```

3. Убедитесь, что модель доступна:

   ```bash
   ollama list
   ```

## Запуск

Запустите приложение из корня проекта:

```bash
uv run python backend/run.py
```

Если виртуальное окружение уже активировано:

```bash
python backend/run.py
```

После запуска откройте интерфейс:

```text
http://127.0.0.1:8000/ui/chat.html
```

Отдельно запускать `python -m http.server 3000` не нужно: FastAPI раздаёт папку `frontend` через маршрут `/ui`.

## API

| Метод | Маршрут | Назначение |
| :--- | :--- | :--- |
| `GET` | `/health` | Проверка доступности backend |
| `POST` | `/` | Отправка сообщения модели |
| `GET` | `/ui/chat.html` | Веб-интерфейс чата |
| `GET` | `/docs` | Интерактивная документация API |

Пример запроса к модели:

```bash
curl -X POST http://127.0.0.1:8000/ \
  -H "Content-Type: application/json" \
  -d '{"message":"Привет!"}'
```

Пример ответа:

```json
{
  "answer": "Привет! Чем могу помочь?"
}
```

## Настройки

Основные настройки находятся в `backend/app/config.py`:

- `database_url` — адрес SQLite-базы;
- `ollama_url` — адрес локального сервера Ollama;
- `ai_models` — используемая модель;
- `cors_origins` — разрешённые источники запросов;
- `debug` — режим отладки и автоматическая перезагрузка.

Настройки можно переопределить через файл `.env`. Локальные `.env`-файлы исключены из Git.

Пример:

```env
DEBUG=false
OLLAMA_URL=http://127.0.0.1:11434
AI_MODELS=["qwen3:1.7b"]
```

## Возможности

- локальная генерация ответов через Ollama;
- веб-интерфейс без отдельного frontend-сервера;
- асинхронный backend на FastAPI;
- сохранение сообщений пользователя и модели в SQLite;
- проверка подключения к backend;
- автоматическая документация OpenAPI.
