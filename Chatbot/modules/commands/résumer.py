import discord
import asyncio
from discord import app_commands
from modules.tools.ask_ai import ask_ai
from modules.tools.make_chunks import make_chunks

def setup(bot: discord.Client):

    @bot.tree.command(name="résumer", description="Génère un résumé de ton cours")
    @app_commands.describe(texte="Le texte à résumer")
    async def résumer(interaction: discord.Interaction, texte: str):

        await interaction.response.defer()

        model = "ministral-3:8b"
        prompt = f"""
            En tant qu'étudiant, j'aimerais que tu me génères un résumé de ce cours :
            \"{texte}\"
            Ce résumé doit être court tout en mettant les notions les plus importantes en valeurs.
            Il doit me faire gagner du temps dans mes révisions et doit donc être fidèle au cours original que je t'ai donné.
            Soit purement informatif et objectif, n'effectue aucun jugement de valeur.
            Le format de ce résumé doit être adapté et lisible dans un embed discord car c'est dedans qu'il sera affiché.
            SURTOUT,n'effectue aucun commentaire parasite montrant que tu as suivis mes indications, je veux uniquement l'essentiel, c'est-à-dire le résumé.
            Par exemple ne me dit pas \"Format optimisé pour affichage Discord (sans alinéas superflus).\"
            Finalement, je veux que la première ligne que tu écris suive exactement cette mise en forme : \"Résumé : {{le sujet principal du cours que tu résumes}}\".
            Ensuite, TU SAUTES UNE LIGNE puis tu écris le résumé.
        """
        stream = False
        temperature = 0

        response = await ask_ai(model, prompt, stream, temperature)
        title = response.partition('\n')[0]
        description = "\n".join(response.splitlines()[2:])

        if len(description) <= 4096: 
            embed = discord.Embed(
                title=title,
                description=description,
                color=0x71B5B3
            )

            image = discord.File("./StudAI.png", filename="StudAI.png")
            embed.set_thumbnail(url="attachment://StudAI.png")

            await interaction.followup.send(file=image, embed=embed)
        else:
            chunks = await make_chunks(description, 4096)

            i = 0
            for chunk in chunks:
                if chunk.strip() != "":
                    if i == 0:
                        embed = discord.Embed(
                            title=title,
                            description=chunk,
                            color=0x71B5B3
                        )

                        image = discord.File("./StudAI.png", filename="StudAI.png")
                        embed.set_thumbnail(url="attachment://StudAI.png")

                        await interaction.followup.send(file=image, embed=embed)
                        await asyncio.sleep(1)
                        i += 1
                    else:
                        embed = discord.Embed(
                            title=f"Suite - {title}",
                            description=chunk,
                            color=0x71B5B3
                        )

                        image = discord.File("./StudAI.png", filename="StudAI.png")
                        embed.set_thumbnail(url="attachment://StudAI.png")

                        await interaction.followup.send(file=image, embed=embed)
                        await asyncio.sleep(1)