import bl
import da
from fastapi import FastAPI, Depends
from model import WeatherUpload
from sqlalchemy.orm import Session

app = FastAPI(title="Weather Station API")

# Dependency to inject DB session into routes
db_dependency = Depends(da.get_db)
SessionType = Session


@app.post("/upload/{station_id}")
def upload_weather(station_id: str, data: WeatherUpload, db: SessionType = db_dependency):
    return bl.process_weather_upload(db, station_id, data)


@app.get("/weather/{station_id}")
def get_weather(station_id: str, db: SessionType = db_dependency):
    return bl.process_get_weather(db, station_id)
