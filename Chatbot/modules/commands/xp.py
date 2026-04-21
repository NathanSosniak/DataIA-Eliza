import discord
from modules.embed.xp import build_embed 

def setup(bot: discord.Client):
    @bot.tree.command(name="xp", description="Affiche ton niveau et tes derniers gains")
    async def xp(interaction: discord.Interaction):
        resultat_embed = build_embed(interaction.user)
        
        await interaction.response.send_message(embed=resultat_embed)