import discord
from modules.config.data_config import load_data, clear_data

def setup(bot: discord.Client):

    @bot.tree.command(name="clear_todo", description="Supprime toutes tes tâches personnelles")
    async def clear_todo(interaction: discord.Interaction):
        user_id = str(interaction.user.id)
        
        all_data = load_data()
        user_tasks = [t for t in all_data if t.get("user_id") == user_id]
        count = len(user_tasks)

        if count == 0:
            await interaction.response.send_message(
                "Ta liste est déjà vide !", 
                ephemeral=True
            )
            return

        clear_data(user_id)
        
        await interaction.response.send_message(
            f"Nettoyage terminé : **{count}** tâche(s) supprimée(s) de ta liste.", 
            ephemeral=True
        )