import discord
import asyncio
from modules.embed.pomodoro import build_embed
from modules.config.data_config import award_xp

def is_gaming(member: discord.Member):
    return any(
        isinstance(a, discord.Game) or
        (hasattr(a, "type") and a.type == discord.ActivityType.playing)
        for a in member.activities
    )

def setup(bot: discord.Client):
    @bot.tree.command(name="pomodoro", description="Lance un cycle Pomodoro avec plusieurs répétitions")
    async def pomodoro(interaction: discord.Interaction, cycles: int = 1):
        await interaction.response.send_message(f"Lancement de **{cycles} cycle(s)** Pomodoro !", ephemeral=True)
        
        for i in range(1, cycles + 1):
            embed_work = build_embed(f"Travail (Cycle {i}/{cycles})", 25, discord.Color.red())
            await interaction.channel.send(embed=embed_work)
            
            await asyncio.sleep(25*60)
            
            member = interaction.guild.get_member(interaction.user.id)
            if member.status == discord.Status.offline:
                await interaction.channel.send(f"{interaction.user.mention} Hors ligne pendant le pomodoro — pas d'XP.")
            elif is_gaming(member):
                game = next((a.name for a in member.activities if isinstance(a, discord.Game)), "un jeu")
                await interaction.channel.send(f"{interaction.user.mention} Tu jouais à **{game}** — pas d'XP !")
            else:
                result = award_xp(str(interaction.user.id), 50, f"Pomodoro cycle {i}")
                await interaction.channel.send(
                    f"{interaction.user.mention} **+50 XP** — Total : **{result['xp']} XP** ({result['level_name']})"
                    + ("\n**Niveau supérieur !**" if result["leveled_up"] else "")
                )
            
            if i < cycles:                
                embed_break = build_embed(f"Pause après Cycle {i}", 5, discord.Color.green())
                await interaction.channel.send(embed=embed_break)
                
                await asyncio.sleep(5*60)
            else:
                final_embed = discord.Embed(
                    title="Session terminée !",
                    description=f"Félicitations {interaction.user.mention} ! Tu as accompli tes **{cycles}** cycles de travail.",
                    color=discord.Color.gold()
                )
                await interaction.channel.send(embed=final_embed)