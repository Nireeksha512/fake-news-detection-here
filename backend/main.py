from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS FIX: allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all, for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model from "model" folder
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

class NewsText(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "Fake News API is running"}

@app.post("/predict")
def predict_news(data: NewsText):
    text = [data.text]
    vectorized = vectorizer.transform(text)
    prediction = model.predict(vectorized)[0]

    result = "Real News" if prediction == 1 else "Fake News"
    return {"prediction": result}