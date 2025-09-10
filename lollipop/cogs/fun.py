import random
import discord
from discord.ext import commands
from discord import app_commands
from ..settings import settings
from ..logging_conf import logger, log_event

class Fun(commands.Cog):
    """Commandes fun pour Lollipop."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

        # GIFs d'anime pour chaque action (liens Giphy fiables)
        self.hug_gifs = [
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOXJwcXZjOXIxcGl2OHNyYzV5cnh4c3E5bTFpeXNjZXBvdDBudHMwNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/GMFUrC8E8aWoo/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOXJwcXZjOXIxcGl2OHNyYzV5cnh4c3E5bTFpeXNjZXBvdDBudHMwNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/lrr9rHuoJOE0w/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOXJwcXZjOXIxcGl2OHNyYzV5cnh4c3E5bTFpeXNjZXBvdDBudHMwNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/LIqFOpO9Qh0uA/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNWoyNHByNHBuMHUyZmd4MWRnemw5cDNiNjIxMzU2Z2JwdXhiczBubSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/NgA5xoalnq0RlBLAnq/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNWoyNHByNHBuMHUyZmd4MWRnemw5cDNiNjIxMzU2Z2JwdXhiczBubSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/IRUb7GTCaPU8E/giphy.gif"
        ]
        self.slap_gifs = [
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbnAwdDFvczEwaXQzbmIzZmp0ZjA0OHQ3eDR6enN1ZXZ4cHBiemFnayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/xUNd9HZq1itMkiK652/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3NXNheTU1aXpycnhycXNuMGlxMTE1cDdxNm9qdG10cmFiYTdwMWs4NyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Zau0yrl17uzdK/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3NXNheTU1aXpycnhycXNuMGlxMTE1cDdxNm9qdG10cmFiYTdwMWs4NyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Gf3AUz3eBNbTW/giphy.gif"
        ]
        self.clap_gifs = [
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbzdmOHhtNzh2YTRxa3c5enNlcHJ1bHVmNXBjbGFmZmJ3djByNHg4NCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Diym3aZO1dHzO/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbzdmOHhtNzh2YTRxa3c5enNlcHJ1bHVmNXBjbGFmZmJ3djByNHg4NCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Gn5E6WOBnEAGQ/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3cmp2NHl2bjBvYXNoNDg1M2g1aHVjemhhanVycXF3ZzEzMGtnNmxzaSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/jjvH0DXVzsCVkCnALH/giphy.gif"
        ]
        self.cry_gifs = [
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZWx3N25kdjVwcjVrZmNjZWRtcWswdzQwZHd0dnZ0N2U1cmp6eWJubiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/59d1zo8SUSaUU/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZWx3N25kdjVwcjVrZmNjZWRtcWswdzQwZHd0dnZ0N2U1cmp6eWJubiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/TRgyI2f0hRHBS/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZWx3N25kdjVwcjVrZmNjZWRtcWswdzQwZHd0dnZ0N2U1cmp6eWJubiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3ov9jUBdDA5FFFITOU/giphy.gif"
        ]
        self.kiss_gifs = [
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdGF4ejA5eW4yN2FmOXNhbW9tcHg1cnU5eWg0cXJud2kwZmd0NHNraSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/FqBTvSNjNzeZG/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdGF4ejA5eW4yN2FmOXNhbW9tcHg1cnU5eWg0cXJud2kwZmd0NHNraSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Ka2NAhphLdqXC/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdGF4ejA5eW4yN2FmOXNhbW9tcHg1cnU5eWg0cXJud2kwZmd0NHNraSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/KmeIYo9IGBoGY/giphy.gif"
        ]
        self.dance_gifs = [
            "https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExc240dGxmYTBzdnAzYTFwaWN6ZjlxbDNta2E1dzM3dHNpaTRjbDNxYSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/LML5ldpTKLPelFtBfY/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExaHo0MnRnbHVxbzZnMHNobXRhbXlnYWxlOTAxNXI1OWp2Ynh3OGtnZSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/ss9NqmOeQxRKg/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExaHo0MnRnbHVxbzZnMHNobXRhbXlnYWxlOTAxNXI1OWp2Ynh3OGtnZSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/k7J8aS3xpmhpK/giphy.gif"
        ]
        self.angry_gifs = [
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExY2pocGswMnAxYWc5dzJkcmhhbzdxcG5zOHJtMnFoeGsycWtjbTczOCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/nnIfvLqA2SbuGr3VAL/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExY2pocGswMnAxYWc5dzJkcmhhbzdxcG5zOHJtMnFoeGsycWtjbTczOCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/hCm6h7PinjD2g/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExY2pocGswMnAxYWc5dzJkcmhhbzdxcG5zOHJtMnFoeGsycWtjbTczOCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/IpgWb2qil06GI/giphy.gif",
            "https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3MnJvYzJsb2RtcGRldzhrbXVzamIzbTRuaTMxbjF4cnAzbzgybWR6MyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3ohjUOpLsuAoBuryp2/giphy.gif"
        ]   

    # -----------------------------
    # Méthode générique pour envoyer un embed avec un GIF
    # -----------------------------
    async def send_gif(self, interaction: discord.Interaction, gifs: list, desc: str):
        gif_url = random.choice(gifs)
        embed = discord.Embed(
            description=desc,
            color=discord.Color.purple()
        )
        embed.set_image(url=gif_url)
        embed.set_footer(text="Lollipop 💜")
        await interaction.response.send_message(embed=embed)
        log_event(desc.split()[0].upper(), interaction.user, extra=f"GIF: {gif_url}")

    # -----------------------------
    # Slash commands
    # -----------------------------
    @app_commands.command(name="hug", description="Fais un câlin à quelqu'un")
    @app_commands.describe(user="Utilisateur à câliner")
    async def hug(self, interaction: discord.Interaction, user: discord.Member):
        await self.send_gif(interaction, self.hug_gifs, f"{interaction.user.mention} fait un câlin à {user.mention} 🤗")

    @app_commands.command(name="angry", description="Montre que tu es en colère 😡")
    @app_commands.describe(user="(Optionnel) quelqu'un contre qui tu es en colère")
    async def angry(self, interaction: discord.Interaction, user: discord.Member = None):
        desc = f"{interaction.user.mention} est en colère contre {user.mention} 😡" if user else f"{interaction.user.mention} est en colère 😡"
        await self.send_gif(interaction, self.angry_gifs, desc)

    @app_commands.command(name="slap", description="Donne une gifle à quelqu'un pour rigoler")
    @app_commands.describe(user="Utilisateur à gifler")
    async def slap(self, interaction: discord.Interaction, user: discord.Member):
        await self.send_gif(interaction, self.slap_gifs, f"{interaction.user.mention} gifle {user.mention} ! 😱")

    @app_commands.command(name="clap", description="Applaudit quelqu'un")
    @app_commands.describe(user="Utilisateur à applaudir")
    async def clap(self, interaction: discord.Interaction, user: discord.Member):
        await self.send_gif(interaction, self.clap_gifs, f"{interaction.user.mention} applaudit {user.mention} 👏")

    @app_commands.command(name="cry", description="Pleure (devant quelqu'un ou non)")
    @app_commands.describe(user="(Optionnel) utilisateur devant qui pleurer")
    async def cry(self, interaction: discord.Interaction, user: discord.Member = None):
        desc = f"{interaction.user.mention} pleure devant {user.mention} 😭" if user else f"{interaction.user.mention} pleure tout seul 😭"
        await self.send_gif(interaction, self.cry_gifs, desc)

    @app_commands.command(name="kiss", description="Embrasse quelqu'un")
    @app_commands.describe(user="Utilisateur à embrasser")
    async def kiss(self, interaction: discord.Interaction, user: discord.Member):
        await self.send_gif(interaction, self.kiss_gifs, f"{interaction.user.mention} embrasse {user.mention} 😘")

    @app_commands.command(name="dance", description="Danse (avec quelqu'un ou non)")
    @app_commands.describe(user="(Optionnel) utilisateur avec qui danser")
    async def dance(self, interaction: discord.Interaction, user: discord.Member = None):
        desc = f"{interaction.user.mention} danse avec {user.mention} 💃" if user else f"{interaction.user.mention} danse tout seul 💃"
        await self.send_gif(interaction, self.dance_gifs, desc)

    @app_commands.command(name="8ball", description="Pose une question à la boule magique 🎱")
    @app_commands.describe(question="La question que tu veux poser à la 8ball")
    async def eight_ball(self, interaction: discord.Interaction, question: str):
        responses = [
            "C'est certain ✅",
            "Sans aucun doute 🌟",
            "Tu peux compter là-dessus 😉",
            "Oui, absolument 🙌",
            "Probablement 🤔",
            "Oui 👍",
            "C'est flou, essaye encore 🔮",
            "Demande plus tard ⏳",
            "Concentre-toi et redemande 🌀",
            "Ne compte pas là-dessus ❌",
            "Ma réponse est non 🚫",
            "Très improbable 👎",
            "J'en doute fort 😬"
        ]
        answer = random.choice(responses)
        embed = discord.Embed(
            title="🎱 La boule magique a parlé !",
            description=f"**Question :** {question}\n**Réponse :** {answer}",
            color=discord.Color.purple()
        )
        embed.set_footer(text="Lollipop 💜")
        await interaction.response.send_message(embed=embed)
        log_event("8BALL", interaction.user, extra=f"Q: {question} | R: {answer}")


# -----------------------------
# Setup cog
# -----------------------------
async def setup(bot: commands.Bot):
    cog = Fun(bot)
    await bot.add_cog(cog)

    # Sync des slash commands dans la dev guild pour test rapide
    if settings.dev_guild_id:
        guild = discord.Object(id=settings.dev_guild_id)
        bot.tree.add_command(cog.hug, guild=guild)
        bot.tree.add_command(cog.slap, guild=guild)
        bot.tree.add_command(cog.clap, guild=guild)
        bot.tree.add_command(cog.cry, guild=guild)
        bot.tree.add_command(cog.kiss, guild=guild)
        bot.tree.add_command(cog.dance, guild=guild)
        bot.tree.add_command(cog.eight_ball, guild=guild)
        bot.tree.add_command(cog.angry, guild=guild)
