import requests
import time
import access_data as ad

lines = {}

def load_stations(stop_list, line_name):
    print(f"Line: {line_name}")
    stations = []
    for stop in stop_list:
        name = stop.get("commonName","Unknown")
        zone = "Unknown"

        for prop in stop.get("additionalProperties", []):
            if prop.get("key") == "Zone":
                zone = prop.get("value")
                break

        stations.append({"name":name, "zone":zone})

    lines[line_name] = stations
            

url = "https://api.tfl.gov.uk/Line/Mode/tube"
response = requests.get(url)

if response.status_code == 200:
    line_data = response.json()
    for line in line_data:
        line_id = line['id']
        line_name = line['name'] 

        stop_response = requests.get(f"https://api.tfl.gov.uk/Line/{line_id}/StopPoints")
        if stop_response.status_code == 200:
            stop_list = stop_response.json()
            load_stations(stop_list, line_name)
        else:
            print(f"Unable to fetch stops for line {line_name}")

        time.sleep(1)

    ad.saveData(format="txt", file="stations.json", data=lines)

    for line, stations in lines.items():
        print(f"\n{line} Line:")
        for station in stations:
            print(f"Station: {station['name']}, Zone: {station['zone']}")
    
elif response.status_code == 404:
    print(f"Error 404: Resource not found. Please check the API endpoint and URL.")
else:
    print(f"Error: {response.status_code} - {response.text}")

