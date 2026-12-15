# CoderCo Docker Containers Challenge

**Multi-Container Flask + Redis Application, with Prometheus and Grafana Monitoring**

---

## 📌 Overview

This project is a **multi-container application** built to demonstrate core Docker and Docker Compose concepts commonly expected for **DevOps / Platform / Cloud Engineer** roles.

It started as a Flask visit counter backed by Redis. Monitoring has since been added, so a failure is noticed and can be traced to its cause. Everything runs locally in Docker Compose, with no cloud account.

The stack consists of five services:

- A **Flask web application** that exposes its own metrics
- A **Redis database** that stores a visit counter
- A **Redis exporter** that translates Redis stats into Prometheus format
- **Prometheus**, which collects the metrics and evaluates two alert rules
- **Grafana**, which displays a dashboard built from those metrics

---

## 🧱 Architecture

```
Browser ──> Flask App (web) ──> Redis
                |                 |
                | /metrics        | stats
                |                 v
                |           redis_exporter
                |                 |
                | scrape          | scrape
                v                 v
                    Prometheus  ── alert rules
                        |
                        | queries
                        v
                     Grafana  ──> Browser
```

- Flask handles HTTP requests and exposes `/metrics`
- Redis stores a persistent visit count
- Redis cannot expose Prometheus metrics itself, so `redis_exporter` does it
- Prometheus **pulls** (scrapes) metrics every 15 seconds and checks alert rules
- Grafana only **displays** what Prometheus has stored
- Docker Compose manages networking, startup order, and volumes

---

## 🚀 Application Features

### Flask Web Application

- `/`
  Displays a welcome message

- `/count`
  Increments and displays a visit counter stored in Redis

- `/metrics`
  Prometheus metrics: request counts by method and status code, and request latency

### Redis

- Acts as a key-value store
- Persists data using a Docker volume

---

## 📁 Project Structure

```
CoderCo-docker-challenge/
├── app.py                     Flask app, exposes /metrics
├── Dockerfile                 Builds the Flask image
├── docker-compose.yml         Defines all five services
├── prometheus.yml             Scrape targets and rule file
├── alert_rules.yml            WebDown and RedisDown alerts
├── grafana/
│   ├── provisioning/
│   │   ├── datasources/       Connects Grafana to Prometheus
│   │   └── dashboards/        Tells Grafana where dashboards are
│   └── dashboards/
│       └── flask-redis.json   The dashboard
├── screenshots/               Evidence of the alerts firing
├── .gitignore
└── README.md
```

---

## ▶️ How to Run

### Prerequisites

- Docker
- Docker Compose

### Start everything (one command)

```bash
docker compose up --build
```

### Stop everything

```bash
docker compose down
```

---

## 🌐 Access the Services

| What | URL |
| --- | --- |
| Welcome page | [http://localhost:5005](http://localhost:5005) |
| Visit counter | [http://localhost:5005/count](http://localhost:5005/count) |
| App metrics | [http://localhost:5005/metrics](http://localhost:5005/metrics) |
| Prometheus targets | [http://localhost:9090/targets](http://localhost:9090/targets) |
| Prometheus alerts | [http://localhost:9090/alerts](http://localhost:9090/alerts) |
| Grafana dashboard | [http://localhost:3000](http://localhost:3000) |

Refresh `/count` several times to see the counter increment and the dashboard graphs move.

**Grafana login:** Grafana's built-in default is `admin` / `admin`, and it asks you to change it. No password is stored in this repository. After logging in, open **Dashboards → Flask and Redis**.

---

## 📊 Monitoring

### What is scraped

| Job | Target | Provides |
| --- | --- | --- |
| `web` | `web:5005` | Request counts and latency from Flask |
| `redis` | `redis_exporter:9121` | Redis stats, including `redis_up` |

Prometheus also creates an `up` metric for every target: `1` if the last scrape worked, `0` if not.

### Dashboard panels

| Panel | Query |
| --- | --- |
| Request rate | `sum(rate(flask_http_request_total[1m]))` |
| Errors (5xx per second) | `sum(rate(flask_http_request_total{status=~"5.."}[1m])) or vector(0)` |
| Latency (95th percentile) | `histogram_quantile(0.95, sum by (le) (rate(flask_http_request_duration_seconds_bucket[1m])))` |
| Redis up | `redis_up` |

### Alert rules

| Alert | Condition | For |
| --- | --- | --- |
| `WebDown` | `up{job="web"} == 0` | 1 minute |
| `RedisDown` | `redis_up == 0` | 1 minute |

An alert goes from **inactive** to **pending** when its condition first becomes true, then to **firing** once it has stayed true for the full minute. There is no notification service, so firing alerts are visible on the Prometheus alerts page.

---

## 🧪 Failure Tests

These are tests run on purpose to prove the monitoring works, not production incidents.

### Test 1: stop Redis

```bash
docker compose stop redis
```

After about 1.5 minutes, `RedisDown` is firing:

![RedisDown firing](screenshots/redis-down-firing.png)

Recover with `docker compose start redis`. The alert clears and the counter works again, with no app restart.

### Test 2: stop the app

```bash
docker compose stop web
```

After about 1.5 minutes, `WebDown` is firing:

![WebDown firing](screenshots/web-down-firing.png)

Recover with `docker compose start web`. The alert clears and the `web` target returns to UP.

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

The Redis exporter reads `REDIS_ADDR`. All are defined in `docker-compose.yml` and injected at runtime. Redis has no password in this setup, so there are no secrets in the repository.

---

## 📦 Key Concepts Demonstrated

- Multi-container applications with Docker Compose
- Docker networking via service names
- Docker volumes for persistence
- Exposing application metrics and scraping them (pull model)
- Using an exporter for a service that has no metrics endpoint
- Alert rules with a pending period
- Dashboards provisioned from files, so no manual setup is needed
- Deliberate failure testing

---

## 🧠 Notes and Limitations

- Redis is exposed on port 6379 only for learning; in real setups it would not be public
- The app checks Redis **once at startup**. If Redis was not ready then, the app keeps showing "Redis unavailable" until it is restarted. If Redis stops later, `/count` returns an error until Redis is back, then recovers by itself
- `RedisDown` uses `redis_up`. If the exporter itself stops, `redis_up` disappears instead of becoming `0`, so that alert would not fire. Only `up{job="redis"} == 0` would notice
- Grafana is pinned to version `11.2.0`, because the `latest` image crashed on startup in the development environment

---

## 📎 Next Steps (Optional)

- Add Alertmanager to send notifications
- Add an alert for the exporter itself
- Add health checks and retry logic for Redis in the app
- Deploy to a cloud VM or Kubernetes

---

**Built as part of the CoderCo Containers Challenge** 🚀
Focused on practical DevOps fundamentals and real-world container workflows.
