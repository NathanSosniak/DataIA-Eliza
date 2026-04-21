import discord

from datetime import datetime, timedelta
from modules.config.data_config import load_data

def format_deadline(deadline_str: str) -> str:
    dt = datetime.strptime(deadline_str, "%H-%d-%m-%Y")
    return dt.strftime("%d/%m/%Y à %Hh")

def build_embed(user_id: int) -> discord.Embed:
    embed = discord.Embed(title="Todo List", color=discord.Color.blurple())
    data = [task for task in load_data() if task.get("user_id") == str(user_id)]
    
    if not data:
        embed.add_field(name="Aucune tâche", value="Aucune description", inline=False)
        return embed

    now = datetime.now()

    for i, item in enumerate(data, start=1):
        title = item.get("title", "Sans titre")
        task = item.get("task", "Sans description")
        deadline_str = item.get("deadline")

        if deadline_str:
            deadline = datetime.strptime(deadline_str, "%H-%d-%m-%Y")
            dead = deadline - now
            display = format_deadline(deadline_str)

            if deadline < now:
                label = f"{i}. {title} - {display} (En retard)"
            elif dead <= timedelta(hours=10):
                label = f"{i}. {title} - {display} (Urgent)"
            else:
                label = f"{i}. {title} - {display}"
        else:
            label = f"{i}. {title} - Pas de deadline"

        embed.add_field(name=label, value=task, inline=False)

    return embed