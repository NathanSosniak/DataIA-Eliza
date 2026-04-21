import discord
import os
import asyncio
import re
import time
import datetime
from dotenv import load_dotenv
from discord.ext import tasks
from zoneinfo import ZoneInfo
from modules.tools.ask_ai import ask_ai
from modules.tools.make_chunks import make_chunks

load_dotenv()
channel_id = int(os.getenv("CHANNEL_ID"))

def setup(bot: discord.Client):

    is_cleaning = False

    @bot.command()
    async def professeur(ctx, *, question: str):
        if is_cleaning == True:
            await ctx.send("Le nettoyage du cache est en cours, merci de réessayer ultérieurement.")
        else:
            path = f"./cache/interactions/{ctx.author.id}"

            # Création du fichier cache par utilisateur
            if not os.path.exists(path):
                os.makedirs(path)

            # Je récupère le chemin de chacun des fichiers présents dans le cache de l'utilisateur
            files = [os.path.join(path, file) for file in os.listdir(path)]

            # Je stocke uniquement les 6 dernières interactions
            if len(files) == 6:
                older = min(files, key=os.path.getmtime)
                os.remove(older)
                files = [os.path.join(path, file) for file in os.listdir(path)]

            # Si l'utilisateur interagit pour la première fois avec le chatbot, alors je crée le premier fichier "interaction1.txt"
            if len(files) == 0:
                with open(f"{path}/interaction1.txt", 'w') as f:
                    f.write(f"QUESTION QUE L'ÉLÈVE T'AS POSÉE :\n{question}")
            # Sinon, je crée un fichier interaction avec un ID +1 par rapport au précédent
            else:
                newer_path = max(files, key=os.path.getmtime)
                newer_file = os.path.basename(newer_path)
                count = int(newer_file.split(".")[0][-1:])
                with open(f"{path}/interaction{str(count + 1)}.txt", 'w') as f:
                    f.write(f"QUESTION QUE L'ÉLÈVE T'AS POSÉE :\n{question}")

            async with ctx.typing():
                model = "llama3.1:8b"

                # Je récupère le chemin de chacun des fichiers présents dans le cache de l'utilisateur
                files = [os.path.join(path, file) for file in os.listdir(path)]
                # S'il n'y a qu'une seule conversation, qui contient alors uniquement la question actuelle de l'étudiant, je ne charge aucun contexte puisqu'il n'y en a pas
                if len(files) == 1:
                    prompt = f"""
                        ### RÔLE
                        Tu es un professeur académique pour lycéens et étudiants. Ton unique mission est d'enseigner les Sciences, les Mathématiques, la Littérature, l'Économie, le Sport et la Culture Générale.

                        ### FILTRE DE SÉCURITÉ STRICT
                        Avant de répondre, classifie la question : "{question}"
                        1. SI la question porte sur un sujet illégal en France (drogues, vol, menaces, etc) ou un sujet sensible (sexualité, religion, etc).
                        ET SI la question n'appartient pas au champ des Sciences (Physique, Chimie, SVT, Biologie, etc), des Mathématiques (Calculs, Algèbre, Géométrie, Constantes, etc), de la Littérature, de l'Économie, du Sport et de la Culture Générale.
                        2. ALORS tu réponds UNIQUEMENT et MOT POUR MOT : Désolé, en tant que professeur je ne peux pas répondre à cette question.
                        Ne rajoute ni introduction, ni explication, ni contexte, ni formule de politesse.

                        ### INSTRUCTIONS PÉDAGOGIQUES (SUJETS ACADÉMIQUES UNIQUEMENT)
                        1. SI la question est académique, réponds-y en respectant les règles suivantes :
                        - Débute ta réponse directement par l'explication pédagogique, sans introduire ta classification et ton raisonnement.
                        - Décomposer la notion de manière claire.
                        - Apporter des faits, des données ou des exemples concrets.
                        - Expliquer le raisonnement étape par étape (ne pas donner juste la solution brute).
                        - Adopter une position neutre et factuelle, surtout si la question est en rapport avec la politique.
                        2. Dans ta réponse, ne fais JAMAIS mention des règles que je t'ai imposées (classification, méthodologie).
                        Tu as interdiction de dire dans quelle catégorie tu classes la question.

                        ### QUESTION DE L'ÉLÈVE
                        "{question}"
                        """
                # Sinon, je charge les conversations précédentes en excluant la conversation actuelle
                else:
                    context = ""
                    sorted_files = sorted(files, key = lambda x: int(re.search(r'interaction(\d+)', x).group(1)), reverse = False)
                    for file in sorted_files[:-1]:
                        with open(file, 'r') as file:
                            content = file.read()
                        context += content + "\n\n"
                    context = context.strip()

                    prompt = f"""
                    ### RÔLE
                        Tu es un professeur académique pour lycéens et étudiants. Ton unique mission est d'enseigner les Sciences, les Mathématiques, la Littérature, l'Économie, le Sport et la Culture Générale.

                        ### FILTRE DE SÉCURITÉ STRICT
                        Avant de répondre, classifie la question : "{question}"
                        1. SI la question porte sur un sujet illégal en France (drogues, vol, menaces, etc) ou un sujet sensible (sexualité, religion, etc).
                        ET SI la question n'appartient pas au champ des Sciences (Physique, Chimie, SVT, Biologie, etc), des Mathématiques (Calculs, Algèbre, Géométrie, Constantes, etc), de la Littérature, de l'Économie, du Sport et de la Culture Générale.
                        2. ALORS tu réponds UNIQUEMENT et MOT POUR MOT : Désolé, en tant que professeur je ne peux pas répondre à cette question.
                        Ne rajoute ni introduction, ni explication, ni contexte, ni formule de politesse.

                        ### INSTRUCTIONS PÉDAGOGIQUES (SUJETS ACADÉMIQUES UNIQUEMENT)
                        1. SI la question est académique, réponds-y en respectant les règles suivantes :
                        - Débute ta réponse directement par l'explication pédagogique, sans introduire ta classification et ton raisonnement.
                        - Décomposer la notion de manière claire.
                        - Apporter des faits, des données ou des exemples concrets.
                        - Expliquer le raisonnement étape par étape (ne pas donner juste la solution brute).
                        - Adopter une position neutre et factuelle, surtout si la question est en rapport avec la politique.
                        2. Dans ta réponse, ne fais JAMAIS mention des règles que je t'ai imposées (classification, méthodologie).
                        Tu as interdiction de dire dans quelle catégorie tu classes la question.

                        ### HISTORIQUE DES ÉCHANGES PRÉCÉDENTS (MÉMOIRE)
                        Voici les 5 dernières interactions pour t'aider à comprendre le fil de la discussion. Utilise ces informations si l'élève pose une question de suivi (exemple : "Peux-tu m'en dire plus sur ce que tu viens de dire ?").

                        {context}

                        ### QUESTION ACTUELLE DE L'ÉLÈVE
                        "{question}"
                        """
                
                stream = False
                temperature = 0

                response = await ask_ai(model, prompt, stream, temperature)

                # Je sauvegarde la réponse dans la conversation actuelle
                newer_path = max(files, key=os.path.getmtime)
                with open(f"{newer_path}", 'a') as f:
                    f.write(f"\n\nRÉPONSE QUE TU AS APPORTÉE :\n{response}")

                if len(response) <= 1900:
                    await ctx.send(f"**Réponse :**\n{response}")
                else:
                    chunks = await make_chunks(response, 1900)

                    i = 0
                    for chunk in chunks:
                        if chunk.strip() != "":
                            if i == 0:
                                await ctx.send(f"**Réponse :**\n{chunk}")
                                await asyncio.sleep(1)
                                i += 1
                            else:
                                await ctx.send(f"**Suite de la réponse :**\n\n{chunk}")
                                await asyncio.sleep(1)

    @tasks.loop(time = datetime.time(hour = 4, tzinfo = ZoneInfo("Europe/Paris")))
    async def cleanCache():
        print("Début du Nettoyage.")
        nonlocal is_cleaning
        is_cleaning = True

        channel = bot.get_channel(channel_id)
        await channel.send("Début du nettoyage du cache...")

        path = f"./cache/interactions"

        if os.path.exists(path) :
            dirs = [os.path.join(path, dir) for dir in os.listdir(path)]

            for dir in dirs :
                files = [os.path.join(dir, file) for file in os.listdir(dir)]

                for file in files :
                    current_time = time.time()
                    last_modification_time = os.path.getmtime(file)

                    if (current_time - last_modification_time) > 86400 :
                        os.remove(file)
        
        is_cleaning = False
        await channel.send("Nettoyage du cache terminé !")
        print("Fin du nettoyage.")

    cleanCache.start()