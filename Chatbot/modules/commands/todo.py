import discord
from modules.embed.todo import build_embed  # pas d'import de bot ici !

def setup(bot: discord.Client):  # on passe bot en paramètre, pas d'import circulaire

    @bot.tree.command(name="todo", description="Liste les tâches à faire")
    async def todo(interaction: discord.Interaction):
        await interaction.response.send_message(embed=build_embed(str(interaction.user.id)))