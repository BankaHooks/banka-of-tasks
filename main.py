from pathlib import Path
import json
from datetime import date
import tkinter as tk
from tkinter import ttk

# def first_startup() -> dict:
# 	username = input("Введи свое имя или прозвище, пожалуйста: ")
# 	save_folder = input("Введи путь до папки, куда будут сохраняться твои планы: (В формате: C:\\Users\\{username}\\...) ")
# 	user_data = {
# 		"name" : username,
# 		"folder_to_save" : save_folder
# 	}
# 	return user_data
#
# file_path = Path("user_data.json")
#
# def save_user_data(data) -> None:
# 	with open(file_path , "w" , encoding="utf-8") as file:
# 		json.dump(data , file , indent=2)
#
# if not file_path.is_file():
# 	user_data = first_startup()    # If we havent json -> we will create, else -> we will read data
# 	save_user_data(user_data)
# else:
# 	print("We already have .json file")
# 	with open(file_path , "r" , encoding="utf-8") as file:
# 		user_data = json.load(file)
#
# is_running = True; # - flag to control app work
#
# def save_tasks(tasks , day_file) -> None:
# 	with open (day_file , 'w' , encoding="utf-8") as file:
# 		json.dump(tasks , file)
#
# def add_task(tasks , text) -> list:
# 	new_task = {'task' : text , 'status' : False}
# 	tasks.append(new_task)
# 	return tasks
#
# def load_tasks(day_file) -> list:
# 	with open(day_file , 'r' , encoding="utf-8") as file:
# 		tasks = json.load(file)
# 	return tasks
#
#
# def init_day_file(user_data) -> Path:
# 	today = Path(user_data["folder_to_save"]) / f'{date.today().isoformat()}.json'
#
# 	if not today.exists():
# 		with open(today, 'w', encoding="utf-8") as fp:
# 			save_tasks([], today)
#
# 	return today
#
# today_file = init_day_file(user_data)
# tasks = load_tasks(today_file)

root = tk.Tk()
root.geometry("400x450")
root.configure(background="light blue")
va
tasks = []
task_for_output = tk.StringVar(value="")

def output_task() -> None:
	pass
	

def save_new_task() -> None:
	new_task = entry.get()
	tasks.append(new_task)

entry = tk.Entry(root, width=40)
entry.grid(row=0, column=1, padx=10, pady=10)
button = tk.Button(text="Submit task", command=save_new_task)
button.grid(row=0, column=2, padx=10 , pady=10)

text = tk.Label(root, textvariable=task)
text.grid(row=1, column=1, padx=10 , pady=10)

root.mainloop()
