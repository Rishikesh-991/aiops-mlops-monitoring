from fastapi import FastAPI
import random
import time
from prometheus_client import Counter, Histogram, generate_latest

app = FastAPI()

# Metrics
REQUEST_COUNT = Counter("request_count", "Total requests")
RESPONSE_TIME = Histogram("response_time_seconds", "Response time")

@app.get("/")
def home():
    REQUEST_COUNT.inc()
    
    response_time = random.uniform(0.1, 1.5)
    
    with RESPONSE_TIME.time():
        time.sleep(response_time)

    if random.random() < 0.2:
        return {"status": "error", "response_time": response_time}

    return {"status": "ok", "response_time": response_time}


@app.get("/metrics")
def metrics():
    return generate_latest()