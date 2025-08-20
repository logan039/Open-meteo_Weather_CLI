import requests as r

class Location:
    def __init__(self, place):
        place = place.strip()
        self.url = "https://geocoding-api.open-meteo.com/v1/search"
        self.params = {"name" : place, "count" : 100}

    def geocode(self):
        response = r.get(self.url, params=self.params, timeout=10)

        if response.status_code == 200:
            data = response.json()
        else: 
            print("Error. Status code:", response.status_code)
            return None
        
        results = data.get('results', [])
        if not results:
            print("Empty list")
            return None
        
        if len(results) == 1:
            select = results[0]
            return {"name": select['name'], "admin1": select.get('admin1', ""),"lat": select['latitude'], "lon": select['longitude'], "timezone": select['timezone']}
        else:
            print("Enter an int to select location: ")
            for i,item in enumerate(results):
                print(i, item.get('name'), ' - ', item.get('admin1'), ' - ', item.get('country_code'))


        choice = -1
        while choice < 0 or choice > len(results) - 1: 
            raw = input("Enter choice (enter 'exit' to cancel): ").strip()
            if raw.lower() == 'exit':
                print("User cancellation.")
                return None
            try:
                choice = int(raw)
            except ValueError:
                print("Enter a valid integer")
                continue
            if 0 <= choice <= len(results) - 1:
                select = results[choice]
                break
            else:
                print("Enter a valid option.")

        #print("type of select",type(select), "\n")
        #print("select:\n", select)

        return {"name": select['name'], "admin1": select.get('admin1', ""), "lat": select['latitude'], "lon": select['longitude'], "timezone": select['timezone']}

def main():
    name = input("Enter location name:")
    geo = Location(name)
    output = geo.geocode()

    print("Output:\n", output)

if __name__ == "__main__": 
    main()