import calculator
from da import save_weather_record, get_latest_weather_by_station
from fastapi import HTTPException
from model import WeatherUpload


def process_weather_upload(db, station_id: str, data: WeatherUpload):
    data.dewPoint = calculator.calculate_dew_point(data.temperature, data.humidity)
    data.heatIndex = calculator.calculate_heat_index(data.temperature, data.humidity)
    record = save_weather_record(db, station_id, data)
    return {"message": "Data stored successfully", "uuid": record.uuid}


def process_get_weather(db, station_id: str):
    results = get_latest_weather_by_station(db, station_id)

    if not results:
        raise HTTPException(status_code=404, detail="No data found for this stationId")

    # Logic: Transform raw rows into the specific required JSON format
    # We only want the first (latest) instance of each type
    weather_map = {}
    for row in results:
        w_type, w_value, w_time = row
        if w_type not in weather_map:
            weather_map[w_type] = w_value

    return {
        "stationId": station_id,
        "temperature": weather_map.get("TEMPERATURE"),
        "pressure": weather_map.get("PRESSURE"),
        "humidity": weather_map.get("HUMIDITY")
    }
