import discord
import json
import os

from datetime import datetime, timedelta

from dotenv import load_dotenv
import os

load_dotenv()
xp_file = os.getenv("XP_FILE")
task_file = os.getenv("TASK_FILE")

levels_names = ["Novice", "Apprenti", "Étudiant", "Chercheur", "Expert", "Maître"]
levels = [0, 100, 300, 600, 1000, 1500]

def load_data():
    file_path = task_file
    try:
        with open(file_path) as json_file:
            json_data = json.load(json_file)
    except FileNotFoundError:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        json_data = [] 
        with open(file_path, 'w') as json_file:
            json.dump(json_data, json_file)
    return json_data

def save_data(name: str, value: str, deadline: str = None, repeat_reminder: bool = False, user_id: str = None):
    json_data = load_data()
    
    json_data.append({
        "title": name,
        "task": value,
        "deadline": deadline,
        "repeat_reminder": repeat_reminder,
        "reminder_sent": False,
        "user_id": str(user_id)
    })
    
    with open(task_file, 'w') as json_file:
        json.dump(json_data, json_file, indent=2)
        
def clear_data(user_id: str):
    all_tasks = load_data()
    filtered_tasks = [t for t in all_tasks if t.get("user_id") != str(user_id)]
    
    with open(task_file, 'w') as json_file:
        json.dump(filtered_tasks, json_file, indent=2)
        
def finish_task(index: int, user_id: str):
    all_tasks = load_data()
    uid = str(user_id)
    
    user_indices = [i for i, t in enumerate(all_tasks) if t.get("user_id") == uid]

    if 0 <= index < len(user_indices):
        real_index = user_indices[index]
        all_tasks.pop(real_index)
        
        with open(task_file, 'w') as json_file:
            json.dump(all_tasks, json_file, indent=2)
            return True
    return False
        
def get_tasks_needing_reminder(hours_before: int = 24) -> list:
    tasks = load_data()
    now = datetime.now()
    upcoming = []
    
    for i, task in enumerate(tasks):
        if task.get("deadline") is None or task.get("reminder_sent"):
            continue
        
        try:
            deadline = datetime.strptime(task["deadline"], "%H-%d-%m-%Y")
            time_left = deadline - now
            if time_left <= timedelta(hours=hours_before):
                upcoming.append((i, task))
        except ValueError:
            continue
    
    return upcoming

def mark_reminder_sent(index: int):
    tasks = load_data()
    if 0 <= index < len(tasks):
        if not tasks[index].get("repeat_reminder"):
            tasks[index]["reminder_sent"] = True
        
        with open(task_file, 'w') as f:
            json.dump(tasks, f, indent=2)
            
## XP Manager ##

def load_data_xp():
    if not os.path.exists(xp_file):
            os.makedirs("data", exist_ok=True)
            return {}
        
    try:
        with open(xp_file, "r") as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

def save_data_xp(data):
    with open(xp_file, "w") as f:
        json.dump(data, f, indent=2)

def get_level(xp: int):
    for i in range(len(levels) - 1, -1, -1):
        if xp >= levels[i]:
            return i, levels_names[i]
    return 0, levels_names[0]

def award_xp(user_id: str, amount: int, reason: str):
    data = load_data_xp()
    uid = str(user_id)
    if uid not in data:
        data[uid] = {"xp": 0, "logs": []}
    old_level, _ = get_level(data[uid]["xp"])
    data[uid]["xp"] = max(0, data[uid]["xp"] + amount)
    new_level, level_name = get_level(data[uid]["xp"])
    data[uid]["logs"] = ([{"ts": datetime.now().strftime("%d/%m %H:%M"), "amount": amount, "reason": reason}] + data[uid]["logs"])[:10]
    save_data_xp(data)
    return {"xp": data[uid]["xp"], "level_name": level_name, "leveled_up": new_level > old_level}

def get_user(user_id: str):
    data = load_data_xp()
    uid = str(user_id)
    if uid not in data:
        return {"xp": 0, "logs": [], "level_name": levels_names[0]}
    level, level_name = get_level(data[uid]["xp"])
    return {**data[uid], "level_name": level_name}