from fastapi import FastAPI
import pickle
import numpy as np
from ml_model.fetch_metrics import get_metric

app = FastAPI()

model = pickle.load(open("model.pkl", "rb"))

@app.get("/predict")
def predict(value: float):
    prediction = model.predict(np.array([[value]]))
    
    return {"result": "anomaly" if prediction[0] == -1 else "normal"}


@app.get("/auto-detect")
def auto_detect():
    value = get_metric()

    if value is None:
        return {"error": "No data from Prometheus"}

    prediction = model.predict(np.array([[value]]))

    result = "anomaly" if prediction[0] == -1 else "normal"

    return {
        "metric_value": value,
        "result": result
    }

#     import threading
# import time

# def monitor():
#     while True:
#         value = get_metric()
#         if value:
#             prediction = model.predict([[value]])
            
#             if prediction[0] == -1:
#                 print("🚨 ALERT: Anomaly detected!", value)

#         time.sleep(10)

# threading.Thread(target=monitor, daemon=True).start()