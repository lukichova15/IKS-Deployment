# Laboratory Work №5 — Docker Compose

## Objective

Deploy and manage multi-container applications using Docker Compose.

## Environment

- Ubuntu 24.04 LTS
- Oracle VirtualBox
- Vagrant
- Docker Engine
- Docker Compose v5.8.1

## Project 1 — Nginx and PHP-FPM

Directory: `docker_compose_lab`

Services:
- Nginx
- PHP 8.2-FPM

Run:

    cd docker_compose_lab
    docker compose up -d
    docker compose ps

Application: http://localhost:8080

Stop:

    docker compose down

## Project 2 — LEMP Stack

Directory: `lemp_compose`

Services:
- Nginx
- PHP 8.2-FPM with mysqli
- MySQL 8

Optional service: phpMyAdmin.

Run:

    cd lemp_compose
    docker compose up -d --build
    docker compose ps

Application: http://localhost:8080

phpMyAdmin, if configured: http://localhost:8081

## Features

- Multi-container application deployment
- Automatic Docker networking
- Internal DNS resolution
- PHP and MySQL integration
- HTML form for storing messages
- Persistent MySQL storage using Docker volumes

## Database verification

    docker compose exec db mysql -u webuser -p webdb

    SELECT * FROM messages;

## Notes

Stop the first project before starting the second because both use port 8080.

When using Vagrant, configure forwarded ports 8080 and 8081 for browser access from the host.

Database credentials are demonstration values for a local educational environment only.

Use `docker compose down` to stop the project without removing persistent database storage.
