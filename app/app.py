import time

from flask import Flask, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

REQUESTS = Counter("app_requests_total", "Total requests", ["path", "status"])
LATENCY = Histogram("app_request_latency_seconds", "Request latency", ["path"])


@app.before_request
def start_timer():
    request._start = time.time()


@app.after_request
def record_metrics(response):
    if request.path != "/metrics":
        LATENCY.labels(request.path).observe(time.time() - request._start)
        REQUESTS.labels(request.path, response.status_code).inc()
    return response


@app.route("/")
def index():
    return jsonify(message="Hello from my DevOps portfolio app", version="2.0.0")


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)