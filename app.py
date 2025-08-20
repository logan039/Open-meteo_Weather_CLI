from location import Location
from weather import Weather


def main():
    name = input("Enter location name: ")
    geo = Location(name)
    output = geo.geocode()

    current_weather = Weather(output)
    current_weather.get_weather()

if __name__ == "__main__": 
    main()