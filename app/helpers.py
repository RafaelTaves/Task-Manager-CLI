from pathlib import Path
from schemas import TaskList
import json

DB_PATH = './DB.json'

# Functions to operate DB

def read_db(): 
    with open(DB_PATH, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

def write_db(content: str):
    filename = Path(DB_PATH) 
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(content, f) # Dump writes into a file

#------------------
# Helpers Funcitons 

def list_tasks() -> TaskList:
    
    tasks_dict = read_db() # load reads of a file
    task_list = TaskList(**tasks_dict) # transform a dict into a list of TaskList objects
        
    return task_list

#------------------
# Utility Funcitons

def check_db_exists():
    # Create a Path object
    filename = Path(DB_PATH) 
    
    # Check if the file exists
    if not filename.exists():
        write_db({"tasks": []})
            
        print(f"Json database {filename} sucessfully created")
        
def verify_last_id() -> int: 
    last_id = 0
    
    task_list = list_tasks()
        
    for task in task_list.tasks:
        if task.id > last_id:
            last_id = task.id
            
    return last_id

def generate_id() -> int:
    last_id = verify_last_id()
    new_id = last_id + 1    
    
    return new_id
    