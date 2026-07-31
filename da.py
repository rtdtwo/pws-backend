import uuid
from datetime import datetime

from model import WeatherUpload
from sqlalchemy import create_engine, Column, String, Float, DateTime, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///database.sqlite"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class WeatherStation(Base):
    __tablename__ = "station"
    uuid = Column(String, primary_key=True, index=True)
    authKeyHash = Column(String)


class WeatherData(Base):
    __tablename__ = "data"
    uuid = Column(String, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    stationId = Column(String, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    pressure = Column(Float)
    dewPoint = Column(Float)
    heatIndex = Column(Float)


# Initialize database
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def save_weather_record(db, station_id: str, data: WeatherUpload):
    new_entry = WeatherData(
        uuid=str(uuid.uuid4()),
        stationId=station_id,
        temperature=data.temperature,
        humidity=data.humidity,
        pressure=data.pressure,
        timestamp=data.timestamp,
        dewPoint=data.dewPoint,
        heatIndex=data.heatIndex
    )

    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)

    return new_entry


def get_latest_weather_by_station(db, station_id: str):
    query = text("""
        SELECT type, value, timestamp 
        FROM data 
        WHERE stationId = :sid 
        ORDER BY timestamp DESC
    """)
    result = db.execute(query, {"sid": station_id}).fetchall()
    return result
