# CrewSpace

CrewSpace — учебная реализация проекта Team Finder для поиска команды под учебные и pet-проекты. Пользователь регистрируется, заполняет публичный профиль, создаёт проект, указывает необходимые навыки и может откликаться на проекты других участников.

В проекте выбран вариант 3: навыки проектов и фильтрация каталога проектов по выбранному навыку.

## Функциональность

Главная страница показывает проекты карточками по 12 штук на странице, новые проекты расположены сверху. На карточке есть автор, дата публикации, название, описание, статус и навыки. Есть страницы регистрации, входа, выхода, смены пароля, публичного профиля, редактирования профиля, списка пользователей, создания проекта, редактирования проекта и детальной страницы проекта.

Автор проекта может редактировать проект, завершать его и управлять нужными навыками без перезагрузки страницы. Другой авторизованный пользователь может присоединиться к открытому проекту. Гость может только просматривать проекты и профили. Администратор управляет данными через стандартную Django admin-панель.

## Запуск через Docker Compose

```bash
cp .env_example .env
docker compose up --build
```

После старта приложение доступно по адресу:

```text
http://localhost:8000
```

PostgreSQL и загруженные файлы сохраняются в Docker volumes, поэтому данные не пропадают после перезапуска контейнеров. Миграции применяются автоматически при запуске web-контейнера.

## Тестовые пользователи

Пароль для всех аккаунтов: `testpass123`.

| Роль | Email |
|---|---|
| Пользователь | nina@crewspace.test |
| Пользователь | denis@crewspace.test |
| Пользователь | lera@crewspace.test |
| Пользователь | mentor@crewspace.test |
| Администратор | admin@crewspace.test |

Админ-панель: `http://localhost:8000/admin/`.

## Основные страницы

```text
/                         редирект на список проектов
/projects/list            список проектов
/project/list/            алиас списка проектов из чек-листа
/projects/create-project  создание проекта
/users/list               список пользователей
/users/register/          регистрация
/users/login/             вход
/users/change-password/   смена пароля
/admin/                   админ-панель
```

## Локальный запуск без Docker

Перед запуском нужен PostgreSQL и файл `.env`, созданный по `.env_example`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver
```

Для Windows активация окружения выглядит так:

```powershell
.venv\Scripts\activate
```

## Переменные окружения

```text
DJANGO_SECRET_KEY=dev_secret_for_review_only
DJANGO_DEBUG=True
POSTGRES_DB=crewspace_db
POSTGRES_USER=crewspace_user
POSTGRES_PASSWORD=crewspace_pass
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
TASK_VERSION=3
```

## Проверка

```bash
python manage.py check
python manage.py test
```

В репозитории также есть пример CI в `.github/workflows/django-check.yml`: он поднимает PostgreSQL, устанавливает зависимости, применяет миграции и запускает тесты.
