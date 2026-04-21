Project 14 - Docker Healthchecks with Flask, PostgreSQL, and Nginx
Overview

This project demonstrates how to use Docker healthchecks in a real multi-container application stack.

The stack contains:

Flask application
PostgreSQL database
Nginx reverse proxy
Docker Compose orchestration
Healthchecks for all services
Restart policies for production-style behavior

The goal of this project is to understand the difference between a container that is simply running and a container that is actually healthy.

Project Structure
project-14-healthchecks/
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
├── .env
├── .gitignore
└── README.md

Healthchecks Used
PostgreSQL
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U postgres"]

Checks whether PostgreSQL is accepting connections.

Flask App
healthcheck:
  test: ["CMD-SHELL", "curl -f http://localhost:5000/health || exit 1"]

Checks whether Flask is running and able to connect to PostgreSQL.

Nginx
healthcheck:
  test: ["CMD-SHELL", "wget --spider -q http://localhost/health || exit 1"]

Checks whether Nginx can successfully proxy requests to Flask.
