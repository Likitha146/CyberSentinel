from sklearn.ensemble import IsolationForest
import numpy as np

def detect_anomalies(logs):
    lengths = np.array([[len(l)] for l in logs])
    model = IsolationForest(contamination=0.25, random_state=42)
    preds = model.fit_predict(lengths)

    anomalies = []
    for i, p in enumerate(preds):
        if p == -1:
            anomalies.append((logs[i].strip(), "Low", 40))
    return anomalies