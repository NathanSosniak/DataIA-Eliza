import discord
import os
from discord.ext import tasks
from datetime import datetime
from dotenv import load_dotenv

from modules.config.data_config import get_tasks_needing_reminder, mark_reminder_sent
from modules.config.data_config import award_xp
load_dotenv()
REMINDER_CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

def setup_reminder(bot: discord.Client):

    @tasks.loop(minutes=30)
    async def check_reminders():
        channel = bot.get_channel(REMINDER_CHANNEL_ID)
        
        if channel is None:
            print("Salon de rappel introuvable.")
            return

        tasks_to_remind = get_tasks_needing_reminder(hours_before=24)

        for index, task in tasks_to_remind:
            try:
                deadline = datetime.strptime(task["deadline"], "%H-%d-%m-%Y")
                now = datetime.now()
                time_left = deadline - now
                
                if now > deadline:
                    user_id = task.get("user_id")
                    if user_id:
                        result = award_xp(str(user_id), -30, f"Deadline manquée : {task['title']}")
                        
                        embed_malus = discord.Embed(
                            title="Deadline dépassée !",
                            description=f"La tâche **{task['title']}** est en retard.",
                            color=discord.Color.red()
                        )
                        embed_malus.add_field(name="Sanction", value="**-30 XP**")
                        embed_malus.set_footer(text=f"Nouveau total : {result['xp']} XP")
                        
                        await channel.send(content=f"<@{user_id}>", embed=embed_malus)
                    
                    mark_reminder_sent(index)
                    continue

                hours_left = int(time_left.total_seconds() // 3600)

                embed = discord.Embed(
                    title="Rappel de tâche !",
                    color=discord.Color.orange()
                )
                embed.add_field(name="Titre", value=task["title"], inline=False)
                embed.add_field(name="Tâche", value=task["task"], inline=False)
                embed.add_field(
                    name="Deadline dans",
                    value=f"**{hours_left}h** ({deadline.strftime('%d/%m/%Y à %Hh')})",
                    inline=False
                )

                await channel.send(embed=embed)
                
                mark_reminder_sent(index)

            except Exception as e:
                print(f"Erreur rappel tâche {index} : {e}")

    @check_reminders.before_loop
    async def before_check():
        await bot.wait_until_ready()
        
    check_reminders.start()