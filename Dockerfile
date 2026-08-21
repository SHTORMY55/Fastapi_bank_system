# Использовать стабильный базовый образ Python
FROM python:3.12-slim

# Отключаем создание .pyc файлов и включаем моментальный вывод логов в консоль
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Устанавливаем системные зависимости для работы сборщика psycopg2 (драйвера базы данных)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Ставим Poetry глобально внутри контейнера
RUN pip install --no-cache-dir poetry

# Отключаем создание виртуальных окружений Poetry внутри докера
RUN poetry config virtualenvs.create false

# Копируем только файлы конфигурации зависимостей
COPY pyproject.toml poetry.lock* ./

# Устанавливаем библиотеки без пакета самого проекта
RUN poetry install --no-root --no-interaction --no-ansi

# Копируем весь остальной исходный код проекта
COPY . .

EXPOSE 8000

# Запускаем через uvicorn с явным указанием папки приложения
CMD ["uvicorn", "main:app", "--app-dir", "app", "--host", "0.0.0.0", "--port", "8000"]
