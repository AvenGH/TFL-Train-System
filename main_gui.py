import customtkinter as ctk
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

ctk.set_appearance_mode("dark")  # Set dark mode again
ctk.set_default_color_theme("dark-blue")  # Set the custom color theme (or any theme)

root = ctk.CTk()

root.geometry("750x300")
root.title("TFL Train System")

frame = ctk.CTkFrame(root, width=750, height=300)
frame.pack(padx=10, pady=10)

frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=1)
frame.columnconfigure(2, weight=1)
frame.columnconfigure(3, weight=1)
frame.columnconfigure(4, weight=1)

bakerloo_line = ctk.CTkButton(frame, text="Bakerloo", fg_color="#B26300", command=lambda : main("Bakerloo"))
bakerloo_line.grid(row=1, column=0, sticky=ctk.W+ctk.E)

central_line = ctk.CTkButton(frame, text="Central", fg_color="#DC241F", command=lambda : main("Central"))
central_line.grid(row=1, column=1, sticky=ctk.W+ctk.E)

circle_line = ctk.CTkButton(frame, text="Circle", fg_color="#FFD329", command=lambda : main("Circle"))
circle_line.grid(row=1, column=2, sticky=ctk.W+ctk.E)

district_line = ctk.CTkButton(frame, text="District", fg_color="#007D32", command=lambda : main("District"))
district_line.grid(row=1, column=3, sticky=ctk.W+ctk.E)

hammersmith_and_city_line = ctk.CTkButton(frame, text="Hammersmith and City", fg_color="#F4A9BE", command=lambda : main("Hammersmith & City"))
hammersmith_and_city_line.grid(row=1, column=4, sticky=ctk.W+ctk.E)

jubilee_line = ctk.CTkButton(frame, text="Jubilee", fg_color="#A1A5A7", command=lambda : main("Jubilee"))
jubilee_line.grid(row=2, column=0, sticky=ctk.W+ctk.E)

metropolitan_line = ctk.CTkButton(frame, text="Metropolitan", fg_color="#9B0058", command=lambda : main("Metropolitan"))
metropolitan_line.grid(row=2, column=1, sticky=ctk.W+ctk.E)

northern_line = ctk.CTkButton(frame, text="Northern", fg_color="#000000", command=lambda : main("Northern"))
northern_line.grid(row=2, column=2, sticky=ctk.W+ctk.E)

piccadilly_line = ctk.CTkButton(frame, text="Piccadilly", fg_color="#0019A8", command=lambda : main("Piccadilly"))
piccadilly_line.grid(row=2, column=3, sticky=ctk.W+ctk.E)

victoria_line = ctk.CTkButton(frame, text="Victoria", fg_color="#0098D8", command=lambda : main("Victoria"))
victoria_line.grid(row=2, column=4, sticky=ctk.W+ctk.E)

waterloo_and_city_line = ctk.CTkButton(frame, text="Waterloo and City", fg_color="#93CEBA", command=lambda : main("Waterloo & City"))
waterloo_and_city_line.grid(row=3, column=2, sticky=ctk.W+ctk.E)


def main(line):



root.mainloop()