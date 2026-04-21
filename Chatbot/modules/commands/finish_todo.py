import discord
from modules.config.data_config import load_data, finish_task

def setup(bot: discord.Client):

    @bot.tree.command(name="finish_todo", description="Marque une de tes tâches comme terminée")
    async def finish_todo(
        interaction: discord.Interaction,
        number: int
    ):
        user_id = str(interaction.user.id)
        
        all_data = load_data()
        user_tasks = [t for t in all_data if t.get("user_id") == user_id]

        if number < 1 or number > len(user_tasks):
            await interaction.response.send_message(
                f"Numéro de tâche invalide. Tu as **{len(user_tasks)}** tâche(s) dans ta liste.", 
                ephemeral=True
            )
            return
        
        task_title = user_tasks[number - 1]['title']
        
        finish_task(number - 1, user_id)
        
        await interaction.response.send_message(
            f"Tâche {number} ({task_title}) marquée comme terminée.", 
            ephemeral=True
        )