from fastapi import FastAPI
import uvicorn
# Импортируем из соседних файлов
from shemas import BPERequest
from model_loader import model

app = FastAPI()

@app.post("/tokenize")
async def tokenize(request: BPERequest):
    # Вызываем метод объекта, созданного в model_loader
    tokens = model.tokenize(request.text)
    return {
        'tokens': tokens,
        'length': len(tokens)
    }

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=5000)
