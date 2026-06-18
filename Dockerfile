FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    POETRY_VERSION=2.0.1 \
    POETRY_HOME="/opt/poetry" \
    POETRY_VIRTUALENVS_CREATE=false

# Додаємо Poetry в PATH
ENV PATH="$POETRY_HOME/bin:$PATH"

# Встановлюємо curl для скачування інсталятора Poetry
RUN apt-get update && apt-get install --no-install-recommends -y curl \
    && curl -sSL https://install.python-poetry.org | python3 - \
    && apt-get purge -y --auto-remove curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Копіюємо файли залежностей
COPY pyproject.toml poetry.lock* ./

# Встановлюємо залежності без створення віртуального оточення всередині контейнера
RUN poetry install --no-interaction --no-ansi --no-root

# Копіюємо весь код проекту
COPY . .

# Команда запуску за дефолтом (для прод-середовища)
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]