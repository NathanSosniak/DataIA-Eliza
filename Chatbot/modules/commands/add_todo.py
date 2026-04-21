import discord

from datetime import datetime
from modules.embed.todo import build_embed
from modules.config.data_config import save_data, load_data

def setup(bot: discord.Client):

    @bot.tree.command(name="add_todo", description="Ajoute une tâche à la liste")
    async def add_todo(
        interaction: discord.Interaction,
        title: str,
        task: str,
        deadline: str = None,
        repeat_reminder: bool = False
    ):
        if deadline is not None:
            try:
                datetime.strptime(deadline, "%H-%d-%m-%Y")
            except ValueError:
                await interaction.response.send_message(
                    "Format de date invalide ! Utilise `Heures-Jours-Mois-Années` (ex: `14-15-04-2026`)",
                    ephemeral=True
                )
                return
            
        u_id = str(interaction.user.id)

        save_data(name=title, value=task, deadline=deadline, repeat_reminder=repeat_reminder, user_id=u_id)        
        try:
            await interaction.response.send_message(embed=build_embed(str(interaction.user.id))) 
        except Exception as e:
            print(f"Erreur lors de l'envoi : {e}")
            await interaction.response.send_message("Une erreur est survenue.", ephemeral=True)
