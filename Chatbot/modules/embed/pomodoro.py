
import discord
from datetime import datetime, timedelta
from modules.config.data_config import load_data 

def build_embed(status: str, duration_minutes: int, color: discord.Color) -> discord.Embed:
    end_time = datetime.now() + timedelta(minutes=duration_minutes)
    timestamp_unix = int(end_time.timestamp())
    
    embed = discord.Embed(
        title="Session Pomodoro",
        description=f"**État :** {status}",
        color=color
    )
    embed.add_field(
        name="Fin de l'étape", 
        value=f"Prévue <t:{timestamp_unix}:R> (à <t:{timestamp_unix}:t>)", 
        inline=False
    )
    embed.set_footer(text="Reste concentré !")
    return embed