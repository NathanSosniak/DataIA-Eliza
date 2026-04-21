import discord
import os
import shutil

def setup(bot: discord.Client):

    @bot.tree.command(name="données_nettoyer", description="Supprime toutes tes données enregistrées en cache")
    async def données_nettoyer(interaction: discord.Interaction):
        await interaction.response.defer()

        path = f"./cache/interactions/{interaction.user.id}"

        if os.path.exists(path):
            shutil.rmtree(path)
            await interaction.followup.send("Votre cache a bien été supprimé.")
        else:
            await interaction.followup.send("Vous n'avez aucun cache à supprimer.")