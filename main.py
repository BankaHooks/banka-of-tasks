import os
from pathlib import Path
import json
from datetime import date
# import shutil <- I'm not sure about necessary of this module

# Here will be a functional that creates log files about current day, so users can easily choosy any day and check what he have done
# If task not completed -> it moves to next day

def first_startup() -> dict:
	username = input("Введи свое имя или прозвище, пожалуйста: ")
	save_folder = input("Введи путь до папки, куда будут сохраняться твои планы: (В формате: C:\\Users\\{username}\\...) ")
	user_data = {
		"name" : username,
		"folder_to_save" : save_folder
	}
	return user_data
	
def save_user_data(data) -> None:
	with open(file_path , "w" , encoding="utf-8") as file:
		json.dump(data , file , indent=2)

file_path = Path("user_data.json")

if not file_path.is_file():
	user_data = first_startup()    # If we havent json -> we will create, else -> we will read data
	save_user_data(user_data)
else: 
	print("We already have .json file")
	with open(file_path , "r" , encoding="utf-8") as file:
		user_data = json.load(file)
		
is_running = True; # - flag to control app work


def init_day_file(user_data) -> Path:
	today = Path(user_data["folder_to_save"]) / f'{date.today().isoformat()}.json'
	
	if not today.exists():
		with open(today , 'w', encoding="utf-8") as fp:
			json.dump([] , fp)
	
	return today

today_file = init_day_file(user_data)

while is_running:	
	pass
	
	
		
