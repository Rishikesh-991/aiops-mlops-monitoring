import numpy as np
from sklearn.ensemble import IsolationForest
import pickle

# fake training data (normal behavior)
data = np.random.normal(loc=0.5, scale=0.2, size=(1000, 1))

model = IsolationForest(contamination=0.1)
model.fit(data)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained & saved!")