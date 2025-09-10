import asyncio
import pkgutil
import importlib

import discord
from discord.ext import commands

from .settings import settings
from .logging_conf import logger  # notre logger déjà configuré

logger.info("Démarrage du bot Lollipop…")

def iter_extensions(package="lollipop.cogs"):
    """
    Génère les noms de toutes les cogs dans le package lollipop.cogs
    pour les charger automatiquement.
    """
    pkg = importlib.import_module(package)
    for mod in pkgutil.iter_modules(pkg.__path__, pkg.__name__ + "."):
        yield mod.name

async def main():
    # Configure les intents
    intents = discord.Intents.default()
    intents.message_content = True  # lecture des messages
    intents.members = True  # pour events membre join/leave

    # Initialise le bot
    bot = commands.Bot(command_prefix=settings.prefix, intents=intents)

    # Charger toutes les cogs automatiquement
    for ext in iter_extensions():
        try:
            await bot.load_extension(ext)
            logger.info(f"Loaded extension: {ext}")
        except Exception as e:
            logger.error(f"Failed to load extension {ext}: {e}")

    @bot.event
    async def on_ready():
        logger.info(f"Logged in as {bot.user} ({bot.user.id})")
        print("✅ Le bot Lollipop est prêt à l'usage !")  # message visible dans le terminal

        # Sync des slash commands après le chargement des cogs
        if settings.dev_guild_id:
            guild = discord.Object(id=settings.dev_guild_id)
            await bot.tree.sync(guild=guild)
            logger.info(f"Slash commands synced to dev guild {settings.dev_guild_id}")
        else:
            await bot.tree.sync()
            logger.info("Slash commands synced globally")

    # Démarrer le bot
    try:
        await bot.start(settings.token)
    except KeyboardInterrupt:
        logger.info("Arrêt manuel du bot.")
    except Exception as e:
        logger.error(f"Erreur lors du démarrage du bot : {e}")
    finally:
        await bot.close()
        logger.info("Bot Lollipop arrêté.")

if __name__ == "__main__":
    asyncio.run(main())
