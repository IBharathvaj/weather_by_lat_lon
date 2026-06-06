import requests
import re

API_KEY = "778b81c3527a4702876114405260306"


# ---------------- DMS TO DECIMAL CONVERTER ----------------
def dms_to_decimal(dms_str):
    dms_str = dms_str.strip()

    # Extract numbers
    parts = re.findall(r'\d+\.?\d*', dms_str)

    if len(parts) == 0:
        return None

    degrees = float(parts[0])
    minutes = float(parts[1]) if len(parts) > 1 else 0
    seconds = float(parts[2]) if len(parts) > 2 else 0

    decimal = degrees + minutes / 60 + seconds / 3600

    # Handle direction (N/S/E/W)
    if "S" in dms_str.upper() or "W" in dms_str.upper():
        decimal = -decimal

    return decimal


# ---------------- WEATHER FUNCTION ----------------
def get_weather(lat, lon):
    url = "http://api.weatherapi.com/v1/forecast.json"

    params = {
        "key": API_KEY,
        "q": f"{lat},{lon}",
        "days": 7,
        "aqi": "no",
        "alerts": "no"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("Error:", response.text)
        return

    data = response.json()

    location = data["location"]["name"]
    current = data["current"]

    print("\n🌍 LOCATION:", location)
    print("🌡 Temperature:", current["temp_c"], "°C")
    print("🤒 Feels like:", current["feelslike_c"], "°C")
    print("💧 Humidity:", current["humidity"], "%")
    print("🌬 Wind Speed:", current["wind_kph"], "kph")
    print("☁ Condition:", current["condition"]["text"])

    print("\n📅 7 DAY FORECAST:\n")

    for day in data["forecast"]["forecastday"]:
        day_data = day["day"]

        print("Date:", day["date"])
        print("  🌡 Avg Temp:", day_data["avgtemp_c"], "°C")
        print("  🔼 Max Temp:", day_data["maxtemp_c"], "°C")
        print("  🔽 Min Temp:", day_data["mintemp_c"], "°C")
        print("  💧 Humidity:", day_data["avghumidity"], "%")
        print("  🌬 Max Wind:", day_data["maxwind_kph"], "kph")
        print("  ☁ Condition:", day_data["condition"]["text"])
        print("-" * 40)


# ---------------- MAIN ----------------
if __name__ == "__main__":

    lat_input = input("Enter Latitude (DMS or Decimal): ")
    lon_input = input("Enter Longitude (DMS or Decimal): ")

    # Convert if DMS format
    if "°" in lat_input:
        lat = dms_to_decimal(lat_input)
    else:
        lat = float(lat_input)

    if "°" in lon_input:
        lon = dms_to_decimal(lon_input)
    else:
        lon = float(lon_input)

    get_weather(lat, lon)