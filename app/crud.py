from schemas import Task
from helpers import check_db_exists, generate_id, list_tasks, write_db, DB_PATH
import json
from datetime import datetime

def create_task(description: str, status: str):
    #Verify if database exists
    check_db_exists()
    
    new_task: Task = {
        'id': generate_id(),
        'description': description,
        'status': status,
        'createdAt': datetime.now(),
        'updatedAt': datetime.now()
    }
    
    task_list = list_tasks()
    
    task_list.tasks.append(new_task)
    
    write_db(task_list.model_dump_json)
    
    print(f"New task {description} was sucessfuly added")

create_task("Teste de nova tarefa", "done")

        
    
    



