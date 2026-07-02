from database import connection
import datacomp as dc
import sql_operations as sql
import access_data as ad
import time
import keyboard
import msvcrt

lines = ad.loadData(format="txt", file="C:/Users/avnik/OneDrive/Documents/Python/Projects/TFL Train System/stations.json")

zone_fares = ad.loadData("txt", "C:/Users/avnik/OneDrive/Documents/Python/Projects/TFL Train System/zone_fares.json")

standard_zone_fares = zone_fares["standard"]
premium_zone_fares = zone_fares["premium"]


def clear_input():
    while msvcrt.kbhit():
        msvcrt.getch()


def load_stations(line):
    stations = []

    for station in lines[line]:
        stations.append(station)

    return stations


def ride_train(stations):
    for station in stations:
        print(f"Stopping at station: {station['name']}. Press (E) to get off")
        for _ in range(50):
            if keyboard.is_pressed('e'):
                print(f"Got off at station: {station['name']}")
                touch_out(station['zone'])
            time.sleep(0.1)


def is_split_zone(zone):
    zone = str(zone)
    if len(zone) != 3:
        return False
    if not dc.is_int(zone[0]) or not dc.is_int(zone[2]):
        return False
    if zone[1] not in "/+":
        print(zone[1])
        return False
    
    return True


def calculate_smallest_zone_difference(zoneA, zoneB):
    zone_difference = ""

    if dc.is_int(zoneA) and is_split_zone(zoneB):
        zoneA = int(zoneA)
        zone_difference = zoneA - int(zoneB[2]) if int(zoneB[0]) < zoneA else int(zoneB[0]) - zoneA

    elif is_split_zone(zoneA) and dc.is_int(zoneB):
        zoneB = int(zoneB)
        zone_difference = zoneB - int(zoneA[2]) if int(zoneA[0]) < zoneB else int(zoneA[0]) - zoneB

    elif is_split_zone(zoneA) and is_split_zone(zoneB):
        if zoneA != zoneB:
            zone_difference = int(zoneB[0]) - int(zoneA[2]) if int(zoneB[2]) > int(zoneA[2]) else int(zoneA[0]) - int(zoneB[2])
        else:
            zone_difference = 0

    else:
        print("Error: Invalid Start or Destination Zone.")
        return

    return zone_difference


def calculate_fare(ending_zone, starting_zone):
    print(f"Start zone: {starting_zone} | End zone: {ending_zone}")
    if dc.is_int(starting_zone) and dc.is_int(ending_zone):
        zone_difference = str(abs(int(ending_zone) - int(starting_zone)))
    else:
        zone_difference = str(calculate_smallest_zone_difference(starting_zone, ending_zone))

    print("Standard:")
    print(standard_zone_fares)
    print("\nPremium:")
    print(premium_zone_fares)

    return premium_zone_fares[zone_difference] if (str(ending_zone)=='1' or str(starting_zone)=='1') else standard_zone_fares[zone_difference]


def touch_in(departure_station, stations, line):
    card_id = input("Scan your oyster card id: ")
    if not card_id:
        print("Oyster card ID must not be blank.")
        return
    elif sql.select_record(card_id):
        print("That card has already been scanned.")
        return
    
    sql.scan_in(card_id, departure_station['name'], departure_station['zone'])
    print("Touched in card successfully. You may now enter the station.")

    print("\nAvailable trains:")
    print(f"1. {line} train to {stations[0]['name']}")
    print(f"2. {line} train to {stations[-1]['name']}")

    departure_station_index = ""
    stops = []

    print(stations)

    for index, station in enumerate(stations):
        if station['name'] == departure_station['name']:
            departure_station_index = index
            break

    while True:
        direction = input("\nPlease choose your train: ")

        if direction == '1':
            stops = stations[departure_station_index : : -1]
            break
        elif direction == '2':
            stops = stations[departure_station_index : len(stations) : +1]
            break
        else:
            print("Unknown train!")

    ride_train(stops)


def touch_out(zone):
    clear_input()
    card_id = input("Scan your oyster card id: ")
    if not card_id:
        print("Oyster card ID must not be blank.")
    elif sql.select_record(card_id):
        prev_zone = sql.select_record(card_id)['departureZone']       
        fare = calculate_fare(zone, prev_zone)
        print(f"Paid £{fare :.2f} successfully.")
        sql.scan_out(card_id)
        print("Touched out card successfully. You may now leave the station.")  
    else:
        print("Maximum fare charge of £10! You did not touch in your card.")
    exit()


def main():
    line = input("Which line would you like to travel via?")
    print(line)

    if line not in lines:
        print("Unknown Line!")
        main()

    stations = load_stations(line)
    station_names = [station['name'] for station in stations]  
    
    station_name = input("Enter the station: ")

    if not station_name:
        print("Error: Station name cannot be blank.")
        main()

    if station_name not in station_names:
        print(station_names)
        print("Unknown station!") 
        main()

    for station in stations:
        if station['name'] == station_name:
            departure_station = station
            break

    while True:
        print("MAIN MENU:")
        print("1. Touch in")
        print("2. Touch out")
        print("3. Leave station")
        option = input("Enter your option: ")
        
        if option=='1':
            touch_in(departure_station, stations, line)
                
        elif option=='2':
            touch_out(departure_station['zone'])

        elif option=='3':
            print("Goodbye!")
            break

        else:
            print("Invalid option!")


if __name__ == '__main__':
    main()


