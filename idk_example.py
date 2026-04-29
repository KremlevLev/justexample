from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel

class ScoringRequest(BaseModel):
    text: str

app = FastAPI()

class SimpleModel():
    def __init__(self):
        self.vocab = 5000
        self.info = 'я дипсик'
    def predict(self,text:str):
        return [ord(char) for char in text]

model = SimpleModel()

@app.post("/tokenize")
def tokenize(data: ScoringRequest):
    tokens = model.predict(data.text)
    return {
        'tokens':tokens,
        'length':len(tokens)
    }

@app.post('/model-info')
def SayMyName():
    return {
        'vocab':model.vocab,
        'model':model.info
    }

if __name__ == '__main__':
    uvicorn.run(app,host='0.0.0.0',port=5000)