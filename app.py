from flask import Flask
import redis
import os 


app = Flask(__name__)
r = redis.Redis(host='redis', port=6379)

@app.route('/')
def home():
    return "Welcome!! " \
    "This is the home page."


@app.route("/count")
def count():
    count = r.incr('visits')
    return f"This is the count page. Visits: {count}."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5005)



