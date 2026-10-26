# Library Management System — Assignment 2

## 1. Project Overview

This project deploys a library management application using Docker Compose and multiple containers.

The application is divided into three Flask API services:
- Books API
- Staff API
- Readers API

Nginx acts as a reverse proxy and routes HTTP requests to the appropriate API.

## 2. Architecture

The application contains five services:

| Service 		| Technology 	  | Purpose |
|---------------|-----------------|---------|
| `books-api`   | Flask, Gunicorn | Provides book information |
| `staff-api`   | Flask, Gunicorn | Provides the staff API endpoint |
| `readers-api` | Flask, Gunicorn | Provides the readers API endpoint |
| `db` 			| MySQL 8.0 	  | Database infrastructure |
| `nginx` 		| Nginx 		  | Reverse proxy and HTTP entry point |


## 3. Project Structure

.
├── services/
│   ├── books_api/
│   │   ├── app.py
│   │   ├── books.txt
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── staff_api/
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── readers_api/
│       ├── app.py
│       ├── requirements.txt
│       └── Dockerfile
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
├── .env
├── .gitignore
└── README.md

## 4. Networks

Docker Compose defines two networks:

- `app_frontend`: connects Nginx to the API services.
- `app_backend`: connects the API services to MySQL and allows internal service communication.

## 5. Database Preparation

The project uses the official `mysql:8.0` image.

The database configuration is provided through environment variables in `.env`:

- `DB_ROOT_PASSWORD`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`

The API services receive `DB_HOST=db` and the database credentials as environment variables.

The named volume `app_db_data` is mounted at `/var/lib/mysql` to preserve database files independently of the container lifecycle.

## 6. Nginx Reverse Proxy

Nginx listens on port `80` and forwards requests to the appropriate API service.

| Endpoint 		 | Destination |
|----------------|-------------|
| `/health` 	 | Nginx health endpoint |
| `/api/books`   | Books API   |
| `/api/staff`   | Staff API   |
| `/api/readers` | Readers API |


## 7. Deployment

Make sure Docker and Docker Compose are installed.

Create a local `.env` file containing:

```dotenv
DB_ROOT_PASSWORD=your_root_password
DB_NAME=library
DB_USER=libraryuser
DB_PASSWORD=your_database_password
```

Replace the example passwords with your own values. Do not commit `.env` to the repository.

Build and start the services:

```bash
docker compose up -d --build
```

Check the containers:

```bash
docker compose ps
```

View the logs:

```bash
docker compose logs
```

Stop the services:

```bash
docker compose down
```

## 8. Testing

The following endpoints were tested successfully through Nginx:

```bash
curl -i http://localhost/health
curl -i http://localhost/api/books
curl -i http://localhost/api/staff
curl -i http://localhost/api/readers
```

The endpoints returned HTTP `200 OK`.

The Books API returned books. The Staff API and Readers API returned empty JSON arrays because their data functionality has not yet been implemented.

The three API containers reached the Docker `healthy` status.

