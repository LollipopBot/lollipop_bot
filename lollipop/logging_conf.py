import logging

# Création du logger principal
logger = logging.getLogger("lollipop")
logger.setLevel(logging.DEBUG)  # DEBUG pour tout voir

# Format des logs : timestamp | niveau | nom du logger | message
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Handler console : affichage dans la console
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

# Ajouter le handler au logger
logger.addHandler(console_handler)

# -------------------------------
# Exemple de log à utiliser dans le bot :
# from logging_conf import logger
# logger.info("Ceci est un log d'information")
# logger.debug("Ceci est un log debug détaillé")
# logger.warning("Ceci est un warning")
# logger.error("Ceci est une erreur")
# logger.critical("Ceci est critique")
# -------------------------------

# Fonction utilitaire pour logs détaillés d'événements Discord
def log_event(action: str, user_from, user_to=None, extra=""):
    """
    Logger détaillé pour les événements du bot.

    Parameters:
        action (str) : type d'action, ex: HUG, SLAP
        user_from (discord.User) : utilisateur qui déclenche l'action
        user_to (discord.User, optional) : utilisateur cible
        extra (str) : informations supplémentaires (ex: GIF, message)
    """
    if user_to:
        msg = (f"{action} | De: {user_from.name}#{user_from.discriminator} "
               f"(ID: {user_from.id}) → "
               f"A: {user_to.name}#{user_to.discriminator} (ID: {user_to.id})")
    else:
        msg = f"{action} | Par: {user_from.name}#{user_from.discriminator} (ID: {user_from.id})"
    
    if extra:
        msg += f" | {extra}"
    
    logger.info(msg)
