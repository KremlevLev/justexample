from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel

app = FastAPI()
@app.get("/")
def read_root():
    return {"message": "Hello, ML Engineer!"}
@app.get("/info")
def info():
    return {"создатель:левчик, дата создания: 2024-06-01, описание: /"
    "API для проверки работоспособности модели CatBoost_v1"}
class ScoringRequest(BaseModel):
    age: int
    income: float
    has_credit: bool
@app.post("/predict")
def predict(data: ScoringRequest):
    return {"result": f"Processing age {data.age}"}
if __name__ == "__main__":
    uvicorn.run(app, host='0.0.0.0', port=5000)



