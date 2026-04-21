import discord
import os
import shutil

def setup(bot: discord.Client):

    @bot.tree.command(name="données_accéder", description="Accède à l'entièreté de tes données mises en cache")
    async def données_accéder(interaction: discord.Interaction):
        await interaction.response.defer()

        path = f"./cache/interactions/{interaction.user.id}"

        if not os.path.exists(path) or len(os.listdir(path)) == 0:
            await interaction.followup.send("Vous n'avez aucune donnée en cache")
        else:
            zip_path = shutil.make_archive(f"./cache/zips/{interaction.user.id}", "zip", path)
            file_to_send = discord.File(zip_path, filename="mon_cache.zip")

            try:
                await interaction.user.send(file=file_to_send)
                await interaction.followup.send("Données envoyées en MP !")
                print(f"Message envoyé à l'utilisateur {interaction.user.name}.")
            except discord.Forbidden:
                await interaction.followup.send("Impossible d'envoyer les données en MP.\nVeuillez autoriser les messages provenant des autres utilisateurs d'un serveur.")
                print(f"Impossible d'envoyer un MP à {interaction.user.name}.")

            os.remove(f"./cache/zips/{interaction.user.id}.zip")