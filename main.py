from pathlib import Path
import json
from datetime import date


def first_startup() -> dict:
	username = input("Введи свое имя или прозвище, пожалуйста: ")
	save_folder = input("Введи путь до папки, куда будут сохраняться твои планы: (В формате: C:\\Users\\{username}\\...) ")
	user_data = {
		"name" : username,
		"folder_to_save" : save_folder
	}
	return user_data

file_path = Path("user_data.json")

def save_user_data(data) -> None:
	with open(file_path , "w" , encoding="utf-8") as file:
		json.dump(data , file , indent=2)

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
			save_tasks([] , today)
	
	return today

today_file = init_day_file(user_data)

def save_tasks(tasks , day_file) -> None:
	with open (day_file , 'w' , encoding="utf-8") as file:
		json.dump(tasks , file)
	
def add_task(tasks , text) -> list:
	new_task = {'task' : text , 'status' : False}
	tasks.append(new_task)
	return tasks

def load_tasks(day_file) -> list:
	with open(day_file , 'r' , encoding="utf-8") as file:
		tasks = json.load(file)
	return tasks
	
tasks = load_tasks(today_file)
	
while is_running:	
	pass
