from pydantic import BaseModel

class MapsRequest(BaseModel):
    origin: str
    destination: str

class MapsResponse(BaseModel):
    distance: str
    duration: str
