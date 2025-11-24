FROM mcr.microsoft.com/playwright/python:v1.40.0-jammy

# Рабочая директория внутри контейнера
WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект внутрь контейнера
COPY . .

# Команда по умолчанию: запуск тестов с генерацией Allure-результатов
CMD ["pytest", "--alluredir=allure-results"]
