# Pulse News (Django + DRF)

Современный новостной портал с адаптивным UI, светлой/темной темой, REST API, JWT, Celery/Redis и Docker.

## Стек
- Django + DRF + SimpleJWT
- PostgreSQL / SQLite
- Celery + Redis
- HTML/CSS/JavaScript (Alpine.js, Axios, GSAP, Swiper)

## Быстрый старт
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Docker
```bash
docker compose up --build
```

## Реализовано
- Кастомная модель `User` с профилем и ролями.
- Модели категории, теги, статьи, комментарии, рейтинг, рассылка, реклама.
- API: CRUD для статей/комментариев/рейтингов + фильтры, поиск, сортировка.
- JWT аутентификация.
- Фронтенд: главная, категория, статья, профиль, поиск.
- Темы light/dark, hero-слайдер, микро-анимации, PWA service worker.
- Базовые unit-тесты и CI workflow.

## Planned production integrations
- Elasticsearch/PostgreSQL Full Text Search
- Real-time комментарии (Django Channels)
- Google Analytics, RSS, sitemap/robots
- SSO social OAuth c полноценной настройкой провайдеров
