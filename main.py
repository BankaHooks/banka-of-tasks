import os
from pathlib import Path
import json
from datetime import date
# import shutil <- I'm not sure about necessary of this module

# Here will be a functional that creates log files about current day, so users can easily choosy any day and check what he have done
# If task not completed -> it moves to next day

user_data = {
	"name" : "None",
	"start_data" :  "None",
	"folder_to_save" : "None",
}

file_path = Path("user_data.json")

if not file_path.is_file():    # If we havent json -> we will create, else -> we will read data
	with open("user_data.json" , "w" , encoding="utf-8") as file:
		json.dump(user_data , file , indent=2)
else: 
	print("We already have .json file")
	with open("user_data.json" , "r" , encoding="utf-8") as file:
		user_data = json.load(file)
		
is_running = 1; # - flag to control app work

while is_running == 1:
	# ---- Work with date part ---------
	cur_date = date.today().strftime("%d/%m/%Y")
	if user_data.get("start_data") == "None":
		user_data["start_data"] = cur_date # change start_data to date when user has started app;
		# Then we need to check if new date > then last date --> we rewrite and will write tasks to new file (not in last)	
		
		print(user_data["start_data"])
	elif user_data.get("start_data") < cur_date:
		user_data["start_data"] = cur_date
		
	# ----- Creating new-day file part ------
	
	
		
