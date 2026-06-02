import joblib

# Load models
svm_model = joblib.load("models/model_svm_v2.pkl")
lr_model = joblib.load("models/model_v1.pkl")


def predict_sentiment(text, model):

    if model == "svm":
        prediction = svm_model.predict([text])[0]

    elif model == "lr":
        prediction = lr_model.predict([text])[0]

    else:
        return "Invalid model"

    return prediction