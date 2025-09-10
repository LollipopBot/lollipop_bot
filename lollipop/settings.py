from dataclasses import dataclass
import os
from dotenv import load_dotenv

# Charge automatiquement le fichier .env
load_dotenv()

@dataclass
class Settings:
    # Token secret de ton bot
    token: str = os.getenv("BOT_TOKEN", "")
    
    # Préfixe pour les commandes classiques
    prefix: str = os.getenv("PREFIX", "$")
    
    # Mode debug pour plus d'infos dans les logs
    debug: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    # ID du serveur de développement pour synchroniser les slash commands (optionnel)
    dev_guild_id: int | None = int(os.getenv("DEV_GUILD_ID")) if os.getenv("DEV_GUILD_ID") else None

# Instance globale pour importer facilement dans tout le bot
settings = Settings()
