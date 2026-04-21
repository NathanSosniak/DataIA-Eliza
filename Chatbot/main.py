import discord
import os
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD = os.getenv("GUILD")

intents = discord.Intents.default()

intents.members = True
intents.presences = True
intents.message_content = True

class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Enregistre les commandes depuis le module
        from modules.commands.todo import setup
        from modules.commands.add_todo import setup as setup_add_todo
        from modules.commands.clear_todo import setup as setup_clear_todo
        from modules.commands.finish_todo import setup as setup_finish_todo
        from modules.embed.reminder import setup_reminder
        from modules.commands.pomodoro import setup as setup_pomodoro
        from modules.commands.xp import setup as setup_xp
        from modules.commands.résumer import setup as setup_résumer
        from modules.commands.professeur import setup as setup_professeur
        from modules.commands.données_accéder import setup as setup_données_accéder
        from modules.commands.données_nettoyer import setup as setup_données_nettoyer
        
        setup(self)
        setup_add_todo(self)
        setup_clear_todo(self)
        setup_finish_todo(self)
        setup_reminder(self)
        setup_pomodoro(self)
        setup_xp(self)
        setup_résumer(self)
        setup_professeur(self)
        setup_données_accéder(self)
        setup_données_nettoyer(self)

bot = MyBot()

@bot.event
async def on_ready():
    print("Bot allumé !")

    try:
        synced = await bot.tree.sync()
        print(f"Slash commandes synchronisées : {len(synced)}")
    except Exception as e:
        print(e)

@bot.event
async def on_message(message: discord.Message):
    if not message.author.bot:
        if message.content.lower() == "peux-tu m'aider ?":
            channel = message.channel
            await channel.send("Oui, je suis ton assistant productivité !")

        await bot.process_commands(message)
    else:
        return
    
@bot.event
async def on_member_join(member: discord.Member):
    embed = discord.Embed(
        title=f"Bienvenue sur le serveur, {member.name} ! 👋",
        description="Je suis **StudAI**, ton assistant de révision intelligent.\n",
        color=0x71B5B3
    )

    image = discord.File("./StudAI.png", filename="StudAI.png")
    embed.set_thumbnail(url="attachment://StudAI.png")
    
    embed.add_field(
        name="📝 Créer sa to-do list", 
        value="Améliore ton organisation en triant tes tâches par importance avec les commandes :\n- `/add_todo` : Ajoute une tâche\n- `/finish_todo` : Marque une tâche comme terminée\n- `/clear_todo` : Supprime toutes tes tâches\n- `/todo` : Visualise toute ta to-do list\n", 
        inline=False
    )
    embed.add_field(
        name="⏱️ Le timer Pomodoro", 
        value="Améliore ta productivité grâce à la commande `/pomodoro` (25min ON / 5min OFF)\n", 
        inline=False
    )
    embed.add_field(
        name="📚 Résumer un cours", 
        value="Utilise `/résumer` suivi de ton texte pour obtenir une synthèse structurée.\n", 
        inline=False
    )
    embed.add_field(
        name="👨‍🏫 Poser une question", 
        value="Utilise `!professeur [ta question]` pour obtenir des explications détaillées par notre chatbot.\n", 
        inline=False
    )
    embed.add_field(
        name="🔒 Protection de tes données", 
        value="Uniquement tes 6 derniers messages sont sauvegarder afin d'apporter une mémoire à ton professeur.\n- Supprime tes données avec la commande `/données_nettoyer` ou attend 48H pour qu'elles soient effacées automatiquement !\n- Utilise la commande `/données_accéder` pour y accéder à tout moment.\n", 
        inline=False
    )
    
    embed.set_footer(text="Bonnes révisions !")

    try:
        await member.send(file=image, embed=embed)
        print(f"Message envoyé à l'utilisateur {member.name}.")
    except discord.Forbidden:
        print(f"Impossible d'envoyer un MP à {member.name}.")

bot.run(TOKEN)