from pydantic import BaseModel

class BPERequest(BaseModel):
    text: str
