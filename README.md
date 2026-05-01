# Contacts API (FastAPI + PostgreSQL)

### `.env` example

```env
POSTGRES_DB=contacts_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
DATABASE_URL=postgresql://postgres:postgres@db:5432/contacts_db
```

### Запустити через Docker

```bash
docker-compose up --build
```

---

## Документація API

Swagger доступний за адресою: http://localhost:8000/docs

---

## Основні ендпоінти

### Контакти

- `POST /contacts/` — створити контакт
- `GET /contacts/` — отримати список контактів (з пошуком)
- `GET /contacts/{id}` — отримати контакт
- `PUT /contacts/{id}` — оновити контакт
- `DELETE /contacts/{id}` — видалити контакт

### Додатково

- `GET /contacts/upcoming/birthdays` — контакти з ДН на 7 днів

---

## Пошук

Можна використовувати query-параметри:

```
/contacts/?first_name=Ivan&last_name=Shevchenko&email=test@mail.com
```
