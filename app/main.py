from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.predict import predict_sentiment
app = FastAPI()
class SentimentRequest(BaseModel):
    text: str
    model: str


# GUI route
@app.get("/")
def home():
    return FileResponse("gui/index.html")


# prediction API
@app.post("/predict")
def predict(data: SentimentRequest):

    result = predict_sentiment(data.text, data.model)

    return {
        "text": data.text,
        "model": data.model,
        "prediction": result
    }