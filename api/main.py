from fastapi import FastAPI
import pickle
import numpy as np

app = FastAPI()

model = pickle.load(open("model.pkl", "rb"))

@app.get("/predict")
def predict(value: float):
    prediction = model.predict(np.array([[value]]))
    
    if prediction[0] == -1:
        return {"result": "anomaly"}
    
    return {"result": "normal"}