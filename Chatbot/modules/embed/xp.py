
import discord
from datetime import datetime, timedelta
from modules.config.data_config import get_user

def build_embed(member: discord.Member) -> discord.Embed:
    user_id = str(member.id)
    data = get_user(user_id)
        
    embed = discord.Embed(
    title=f"Profil de {member.display_name}",
        color=discord.Color.blue()
    )
    
    embed.add_field(name="XP Total", value=f"**{data['xp']}**", inline=True)
    embed.add_field(name="Rang", value=f"**{data['level_name']}**", inline=True)
    
    history = ""
    if data.get('logs'):
        for log in data['logs'][:5]:
            signe = "+" if log['amount'] > 0 else ""
            history += f"`{log['ts']}` : **{signe}{log['amount']} XP** ({log['reason']})\n"
    else:
        history = "Aucun historique."
        
    embed.add_field(name="Dernières activités", value=history, inline=False)
    embed.set_thumbnail(url=member.display_avatar.url)
    
    return embed