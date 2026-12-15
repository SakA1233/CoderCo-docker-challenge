from flask import Flask, render_template_string
import redis
import os
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

try:
    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    r.ping()
except redis.exceptions.RedisError:
    r = None


BASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Flask + Redis Counter</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        body {
            margin: 0;
            font-family: system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
            background: #f5f7fa;
            color: #222;
        }

        header {
            background: #1f2933;
            color: white;
            padding: 1rem 2rem;
        }

        main {
            max-width: 800px;
            margin: 4rem auto;
            padding: 0 1.5rem;
        }

        .card {
            background: white;
            border-radius: 10px;
            padding: 2.5rem;
            box-shadow: 0 10px 25px rgba(0,0,0,0.08);
            text-align: center;
        }

        h1, h2 {
            margin-top: 0;
        }

        .counter {
            font-size: 4rem;
            font-weight: 700;
            color: #2563eb;
            margin: 1.5rem 0;
        }

        .actions {
            margin-top: 2rem;
            display: flex;
            justify-content: center;
            gap: 1rem;
            flex-wrap: wrap;
        }

        a.button {
            text-decoration: none;
            padding: 0.75rem 1.5rem;
            border-radius: 6px;
            font-weight: 600;
            border: 2px solid transparent;
        }

        .primary {
            background: #2563eb;
            color: white;
        }

        .secondary {
            border-color: #2563eb;
            color: #2563eb;
            background: white;
        }

        footer {
            text-align: center;
            color: #666;
            font-size: 0.9rem;
            margin-top: 4rem;
        }
    </style>
</head>

<body>
<header>
    <strong>Flask × Redis Demo</strong>
</header>

<main>
    {{ content|safe }}
</main>

<footer>
    Docker Compose • Redis persistence • Flask
</footer>
</body>
</html>
"""


@app.route("/")
def home():
    content = """
    <div class="card">
        <h1>Flask + Redis Visit Counter</h1>
        <p>
            This small application demonstrates container-to-container communication
            using Docker Compose. Each visit to the counter is stored persistently in Redis.
        </p>

        <div class="actions">
            <a class="button primary" href="/count">View visit counter</a>
        </div>
    </div>
    """
    return render_template_string(BASE_HTML, content=content)


@app.route("/count")
def count():
    if r is None:
        content = """
        <div class="card">
            <h2>Redis unavailable</h2>
            <p>
                The application could not connect to Redis.
                Make sure the Redis container is running.
            </p>

            <div class="actions">
                <a class="button secondary" href="/">Back to home</a>
            </div>
        </div>
        """
        return render_template_string(BASE_HTML, content=content)

    visits = r.incr("counter")

    content = f"""
    <div class="card">
        <h2>Total visits</h2>

        <div class="counter">{visits}</div>

        <p>
            This value is stored in Redis and persists across container restarts.
        </p>

        <div class="actions">
            <a class="button primary" href="/count">Increment again</a>
            <a class="button secondary" href="/">Back to home</a>
        </div>
    </div>
    """

    return render_template_string(BASE_HTML, content=content)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
