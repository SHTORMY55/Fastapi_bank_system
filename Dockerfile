# Базовый образ с Python
FROM python:3.10-slim

# Устанавливаем рабочую папку в контейнере
WORKDIR /app

# Копируем и устанавливаем зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект (включая папку static)
COPY . .


# Открываем порт для FastAPI
EXPOSE 8000
# Команда запуска FastAPI через Uvicorn.
# Хост 0.0.0.0 обязателен, чтобы Docker выпускал порты наружу.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
