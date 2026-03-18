from fastapi import FastAPI
import random
import time

app = FastAPI()

@app.get("/")
def home():
    response_time = random.uniform(0.1, 1.5)
    
    # simulate delay
    time.sleep(response_time)
    
    if random.random() < 0.2:
        return {"status": "error", "response_time": response_time}
    
    return {"status": "ok", "response_time": response_time}