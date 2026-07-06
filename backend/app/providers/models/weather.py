from pydantic import BaseModel

class WeatherRequest(BaseModel):
    location: str

class WeatherResponse(BaseModel):
    temperature: float
    conditions: str
