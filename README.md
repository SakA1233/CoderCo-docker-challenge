# CoderCo Docker Containers Challenge

**Multi-Container Flask + Redis Application**

---

## 📌 Overview

This project is a simple **multi-container application** built to demonstrate core Docker and Docker Compose concepts commonly expected for **DevOps / Platform / Cloud Engineer** roles.

The application consists of:

- A **Flask web application**
- A **Redis database** used to store and retrieve a visit counter
- Dockerfiles and Docker Compose to orchestrate the services

---

## 🧱 Architecture

```
Browser
   |
   v
Flask App (Container)
   |
   v
Redis (Container)
```

- Flask handles HTTP requests
- Redis stores a persistent visit count
- Docker Compose manages networking, startup order, and volumes

---

## 🚀 Application Features

### Flask Web Application

- `/`
  Displays a welcome message

- `/count`
  Increments and displays a visit counter stored in Redis

### Redis

- Acts as a key-value store
- Persists data using a Docker volume

---

## 📁 Project Structure

```
CoderCo-docker-challenge/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## 🐍 Flask Application (`app.py`)

- Uses Flask to define routes
- Uses Redis to persist visit count
- Reads Redis connection details via environment variables
- Communicates with Redis using Docker service names (internal DNS)

---

## 🐳 Dockerfile (Flask App)

- Uses a lightweight Python base image
- Sets a working directory
- Copies application files into the container
- Exposes the Flask port
- Starts the application using `python app.py`

---

## 🧩 Docker Compose (`docker-compose.yml`)

Docker Compose is used to:

- Build the Flask image locally
- Pull the official Redis image from Docker Hub
- Create a shared network between containers
- Inject environment variables
- Persist Redis data using volumes

### Services

- **web**: Flask application (built from Dockerfile)
- **redis**: Redis database (official image)

---

## ▶️ How to Run the Application

### Prerequisites

- Docker
- Docker Compose

### Start the application

```bash
docker compose up --build
```

### Stop the application

```bash
docker compose down
```

---

## 🌐 Access the Application

- Welcome page
  👉 [http://localhost:5005](http://localhost:5005)

- Visit counter
  👉 [http://localhost:5005/count](http://localhost:5005/count)

Refresh `/count` multiple times to see the counter increment.

---

## 💾 Persistent Storage

Redis data is stored in a named Docker volume:

```
redis-data
```

This ensures the visit count persists even if containers are stopped and restarted.

---

## 🔐 Environment Variables

The Flask application reads Redis connection details from environment variables:

- `REDIS_HOST`
- `REDIS_PORT`

These are defined in `docker-compose.yml` and injected at runtime.

---

## 📦 Key Docker Concepts Demonstrated

- Multi-container applications
- Docker networking via service names
- Docker volumes for persistence
- Image vs container distinction
- Local image builds vs Docker Hub images
- Environment-based configuration
- Container orchestration with Docker Compose

---

## 🎯 Learning Outcomes

This challenge reinforces:

- How real-world services communicate in containers
- How Docker Compose simplifies multi-service setups
- How stateful services like Redis are handled in Docker
- DevOps-style workflows used in production environments

---

## 🧠 Notes

- Redis is **not exposed publicly** in real-world setups; it is exposed here only for learning
- Docker Compose creates an isolated network automatically
- Service names double as DNS hostnames inside Docker

---

## ✅ Status

✔ Application runs successfully
✔ Visit count persists
✔ Clean Git repository
✔ Ready for portfolio / interview discussion

---

## 📎 Next Steps (Optional)

- Add a reverse proxy (NGINX)
- Add health checks
- Scale Flask service using Docker Compose
- Deploy to a cloud VM or Kubernetes

---

**Built as part of the CoderCo Containers Challenge** 🚀
Focused on practical DevOps fundamentals and real-world container workflows.
