from pydantic import BaseModel
from fastapi import FastAPI
import uvicorn

class BPERequest(BaseModel):
    text: str
app =  FastAPI()

@app.post("/tokenize")
async def tokenize(request: BPERequest):
    text = request.text
    tokens = text.split()
    return {
        'tokens': tokens,
        'length': len(tokens)
    }

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=5000)

