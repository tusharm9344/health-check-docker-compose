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

# Docker Image Tags, Versions, and Production Notes

## Why We Use `:v1`, `:v2`, `:v3`

Docker images use tags to represent versions.

Example:

```bash
docker build -t tusharm9344/flask-health-app:v1 .
```

Breakdown:

* `tusharm9344` → Docker Hub username
* `flask-health-app` → image name
* `v1` → image version (tag)

Format:

```text
username/image-name:tag
```

Example:

```text
tusharm9344/flask-health-app:v1
```

---

## What Happens Without `:v1`

If we write:

```bash
docker build -t tusharm9344/flask-health-app .
```

Docker automatically uses:

```text
latest
```

which becomes:

```text
tusharm9344/flask-health-app:latest
```

---

## Why `latest` is Dangerous

`latest` creates confusion.

Example:

* Server A uses old `latest`
* Server B uses new `latest`

Now debugging becomes difficult because nobody knows which version is actually running.

Production systems avoid this.

---

## Why Version Tags Are Important

Example:

### v1

Basic Flask app

### v2

Added Docker healthchecks

### v3

Added non-root user + production hardening

### v4

Added CPU + memory limits

Each version should be traceable.

This helps with:

* rollback
* debugging
* deployment safety
* team collaboration
* CI/CD pipelines

---

## Rollback Example

Current production:

```yaml
image: tusharm9344/flask-health-app:v3
```

Something breaks.

Rollback:

```yaml
image: tusharm9344/flask-health-app:v2
```

This is safe and fast.

---

## Correct Workflow After Dockerfile Changes

Important rule:

```text
Change Dockerfile → Rebuild Image → Recreate Container
```

Docker does not automatically update old containers.

---

## Example Workflow

### Step 1 — Stop current stack

```bash
docker-compose down
```

### Step 2 — Build new image

```bash
docker build -t tusharm9344/flask-health-app:v2 .
```

### Step 3 — Update docker-compose.yml

Change:

```yaml
image: tusharm9344/flask-health-app:v1
```

to:

```yaml
image: tusharm9344/flask-health-app:v2
```

### Step 4 — Start again

```bash
docker-compose up -d
```

### Step 5 — Verify

```bash
docker exec -it p-14_web_1 whoami
```

Expected:

```text
appuser
```

not

```text
root
```

---

## Why `whoami` Showed Root Earlier

Because the container was still using the old image.

Even after updating Dockerfile:

```dockerfile
USER appuser
```

the running container remained old until the image was rebuilt and containers were recreated.

---

## Non-Root User Reminder

Example:

```dockerfile
RUN useradd -m appuser
RUN chown -R appuser:appuser /app
USER appuser
```

Why:

* containers should not run as root
* improves security
* reduces attack surface
* production best practice

Expected check:

```bash
docker exec -it p-14_web_1 whoami
```

should return:

```text
appuser
```

---

## Restart Policy Reminder

Example:

```yaml
restart: unless-stopped
```

Meaning:

* restart if container crashes
* restart after Docker daemon restart
* do not restart only if manually stopped

Useful for production reliability.

---

## CPU and Memory Limits

Example:

```yaml
mem_limit: 512m
cpus: 0.50
```

Meaning:

* max RAM = 512 MB
* max CPU = half of one CPU core

This prevents one container from consuming the full server.

---

## Final DevOps Mindset

Bad production practice:

```yaml
build: .
```

Better production practice:

```yaml
image: tusharm9344/flask-health-app:v2
```

Meaning:

* build happens earlier
* servers only pull verified images

This is real DevOps workflow.
