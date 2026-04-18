import joblib

model = joblib.load("model.pkl")

def predict_fraud(data):

    prediction = model.predict([data])

    if prediction[0] == 1:
        return "Fraud Transaction"
    else:
        return "Genuine Transaction"