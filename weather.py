from location import Location
import requests as r
import json


class Weather:
    def __init__(self, geo_data):
        self.location = geo_data
        self.weather_info = dict()

    def get_weather(self):
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": self.location['lat'], 
            "longitude": self.location['lon'], 
            "current": ["temperature_2m", "precipitation", "relative_humidity_2m", "wind_speed_10m", "apparent_temperature"],
	        "forecast_days": 1,
            "timezone" : 'auto'
        }
        responses = r.get(url, params=params, timeout=10)

        if responses.status_code != 200:
            print("Error fetching weather data.")
            return
        
        all_data = responses.json()
        #data = all_data['current']

        self.weather_report(all_data)

        #with open("weather_data.txt", "w") as file: 
        #    file.write(json.dumps(data, indent=2))

        #print(type(data))
        #print("Weather Json data: ", data)

    def weather_report(self, data):
        print("\n-----------------------------------------------")
        print(self.location.get('name', ""), ", ", self.location.get('admin1'), " -- ", data['current'].get('time'), f"({data.get('timezone_abbreviation')})")
        print("Current Temp: ", f"{(data['current'].get('temperature_2m') * 9/5 + 32)} F ({data['current'].get('temperature_2m')} C) | ", f"Humidity {data['current'].get('relative_humidity_2m')}%")
        print(f"Wind {(data['current'].get('wind_speed_10m') * 0.621371)} mph ({data['current'].get('wind_speed_10m')} kmh) | ", f"Precipitation now: {(data['current'].get('precipitation') / 25.4)} in ({data['current'].get('precipitation')}mm)")
        print("-----------------------------------------------")

def main():
    name = input("Enter location name:")
    geo = Location(name)
    output = geo.geocode()
    #print("Output:\n", output)

    current_weather = Weather(output)
    current_weather.get_weather()

if __name__ == "__main__": 
    main()