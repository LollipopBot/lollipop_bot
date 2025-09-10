import discord
from discord import app_commands
from discord.ext import commands
import random
from ..settings import settings

class Anime(commands.Cog):
    """Commande pour obtenir un anime populaire d'un genre spécifique avec affiche."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

        # Base d'animes populaires par genre (titre, image_url)
        self.animes = {
            "romance": [
                ("Toradora!", "https://cdn.myanimelist.net/images/anime/13/21625.jpg"),
                ("Your Lie in April", "https://cdn.myanimelist.net/images/anime/3/67177.jpg"),
                ("Clannad", "https://cdn.myanimelist.net/images/anime/2/25233.jpg"),
                ("Fruits Basket (2019)", "https://cdn.myanimelist.net/images/anime/1749/101060.jpg"),
                ("Kimi ni Todoke", "https://cdn.myanimelist.net/images/anime/10/67055.jpg"),
                ("Lovely★Complex", "https://cdn.myanimelist.net/images/anime/13/21637.jpg"),
                ("Golden Time", "https://cdn.myanimelist.net/images/anime/11/21630.jpg"),
                ("Nana", "https://cdn.myanimelist.net/images/anime/4/4d/Nana_manga_volume_1.jpg"),
                ("Say I Love You", "https://cdn.myanimelist.net/images/anime/11/21635.jpg"),
                ("Snow White with the Red Hair", "https://cdn.myanimelist.net/images/anime/1/19/Snow_White_with_the_Red_Hair_cover.jpg"),
            ],

            "action": [
                ("Attack on Titan", "https://cdn.myanimelist.net/images/anime/10/47347.jpg"),
                ("Fullmetal Alchemist: Brotherhood", "https://cdn.myanimelist.net/images/anime/1223/96541.jpg"),
                ("One Piece", "https://cdn.myanimelist.net/images/anime/6/73245.jpg"),
                ("Naruto", "https://cdn.myanimelist.net/images/anime/13/17405.jpg"),
                ("Demon Slayer", "https://cdn.myanimelist.net/images/anime/1286/99889.jpg"),
                ("Dragon Ball Z", "https://cdn.myanimelist.net/images/anime/2/23/Dragon_Ball_Z_manga.jpg"),
                ("Jujutsu Kaisen", "https://cdn.myanimelist.net/images/anime/7/7e/Jujutsu_Kaisen_manga_volume_1.jpg"),
                ("One Punch Man", "https://cdn.myanimelist.net/images/anime/12/76049.jpg"),
                ("Black Clover", "https://cdn.myanimelist.net/images/anime/3/35/Black_Clover_Volume_1.jpg"),
                ("My Hero Academia", "https://cdn.myanimelist.net/images/anime/10/78745.jpg"),
            ],

            "comédie": [
                ("Gintama", "https://cdn.myanimelist.net/images/anime/4/72097.jpg"),
                ("One Punch Man", "https://cdn.myanimelist.net/images/anime/12/76049.jpg"),
                ("KonoSuba", "https://cdn.myanimelist.net/images/anime/12/74951.jpg"),
                ("Saiki Kusuo no Psi-nan", "https://cdn.myanimelist.net/images/anime/5/83285.jpg"),
                ("Nichijou", "https://cdn.myanimelist.net/images/anime/9/92/Nichijou_cover.jpg"),
                ("The Devil is a Part-Timer!", "https://cdn.myanimelist.net/images/anime/8/8f/Hataraku_Maou-sama_volume_1.jpg"),
                ("Ouran High School Host Club", "https://cdn.myanimelist.net/images/anime/e/e7/Ouran_High_School_Host_Club_cover.jpg"),
                ("Daily Lives of High School Boys", "https://cdn.myanimelist.net/images/anime/6/71587.jpg"),
                ("Grand Blue", "https://cdn.myanimelist.net/images/anime/9/87432.jpg"),
                ("School Rumble", "https://cdn.myanimelist.net/images/anime/4/79645.jpg"),
            ],

            "fantasy": [
                ("Sword Art Online", "https://cdn.myanimelist.net/images/anime/11/39717.jpg"),
                ("Fairy Tail", "https://cdn.myanimelist.net/images/anime/5/42407.jpg"),
                ("Re:Zero", "https://cdn.myanimelist.net/images/anime/11/83255.jpg"),
                ("Made in Abyss", "https://cdn.myanimelist.net/images/anime/7/85301.jpg"),
                ("No Game No Life", "https://cdn.myanimelist.net/images/anime/6/6f/No_Game_No_Life_volume_1_cover.jpg"),
                ("The Rising of the Shield Hero", "https://cdn.myanimelist.net/images/anime/13/109195.jpg"),
                ("Mushoku Tensei", "https://cdn.myanimelist.net/images/anime/13/116451.jpg"),
                ("Grimgar: Ashes and Illusions", "https://cdn.myanimelist.net/images/anime/10/91823.jpg"),
                ("Made in Abyss: Dawn of the Deep Soul", "https://cdn.myanimelist.net/images/anime/10/109315.jpg"),
                ("Goblin Slayer", "https://cdn.myanimelist.net/images/anime/7/89273.jpg"),
            ],

            "horreur": [
                ("Tokyo Ghoul", "https://cdn.myanimelist.net/images/anime/5/64497.jpg"),
                ("Parasyte", "https://cdn.myanimelist.net/images/anime/6/74597.jpg"),
                ("Another", "https://cdn.myanimelist.net/images/anime/13/39377.jpg"),
                ("Higurashi", "https://cdn.myanimelist.net/images/anime/4/85712.jpg"),
                ("Elfen Lied", "https://cdn.myanimelist.net/images/anime/5/75601.jpg"),
                ("Shiki", "https://cdn.myanimelist.net/images/anime/3/75602.jpg"),
                ("School Days", "https://cdn.myanimelist.net/images/anime/10/75503.jpg"),
                ("Corpse Party", "https://cdn.myanimelist.net/images/anime/13/75404.jpg"),
                ("Yamishibai: Japanese Ghost Stories", "https://cdn.myanimelist.net/images/anime/10/75488.jpg"),
                ("Blood-C", "https://cdn.myanimelist.net/images/anime/5/76543.jpg"),
                ("Hellsing Ultimate", "https://cdn.myanimelist.net/images/anime/5/67189.jpg"),
                ("Akudama Drive", "https://cdn.myanimelist.net/images/anime/13/106398.jpg"),
                ("Ghost Hunt", "https://cdn.myanimelist.net/images/anime/13/67829.jpg"),
                ("Mononoke", "https://cdn.myanimelist.net/images/anime/10/77245.jpg"),
                ("Ayakashi: Samurai Horror Tales", "https://cdn.myanimelist.net/images/anime/11/78843.jpg"),
            ],

            "drame": [
                ("Vivy: Fluorite Eye's Song", "https://cdn.myanimelist.net/images/anime/3/34/Vivy_cover.jpg"),
                ("Erased", "https://cdn.myanimelist.net/images/anime/2/25/Erased_cover.jpg"),
                ("Anohana", "https://cdn.myanimelist.net/images/anime/13/93688.jpg"),
                ("Your Lie in April", "https://cdn.myanimelist.net/images/anime/3/67177.jpg"),
                ("Clannad: After Story", "https://cdn.myanimelist.net/images/anime/5/75879.jpg"),
                ("Plastic Memories", "https://cdn.myanimelist.net/images/anime/12/75409.jpg"),
                ("Orange", "https://cdn.myanimelist.net/images/anime/9/81409.jpg"),
                ("5 Centimeters per Second", "https://cdn.myanimelist.net/images/anime/12/76415.jpg"),
                ("I Want to Eat Your Pancreas", "https://cdn.myanimelist.net/images/anime/11/83831.jpg"),
                ("Tokyo Magnitude 8.0", "https://cdn.myanimelist.net/images/anime/4/75043.jpg"),
                ("Your Name", "https://cdn.myanimelist.net/images/anime/5/87048.jpg"),
                ("A Silent Voice", "https://cdn.myanimelist.net/images/anime/5/72844.jpg"),
                ("Nagi no Asukara", "https://cdn.myanimelist.net/images/anime/13/11223.jpg"),
                ("Angel Beats!", "https://cdn.myanimelist.net/images/anime/10/75823.jpg"),
                ("Vivy: Fluorite Eye's Song 2", "https://cdn.myanimelist.net/images/anime/3/34/Vivy_cover.jpg"),
            ],

            "slice-of-life": [
                ("Barakamon", "https://cdn.myanimelist.net/images/anime/6/77785.jpg"),
                ("March Comes in Like a Lion", "https://cdn.myanimelist.net/images/anime/5/75585.jpg"),
                ("Honey and Clover", "https://cdn.myanimelist.net/images/anime/13/75480.jpg"),
                ("The Pet Girl of Sakurasou", "https://cdn.myanimelist.net/images/anime/4/4b/Sakurasou_no_Pet_na_Kanojo_cover.jpg"),
                ("Non Non Biyori", "https://cdn.myanimelist.net/images/anime/9/75843.jpg"),
                ("Usagi Drop", "https://cdn.myanimelist.net/images/anime/6/79409.jpg"),
                ("Flying Witch", "https://cdn.myanimelist.net/images/anime/7/83131.jpg"),
                ("Silver Spoon", "https://cdn.myanimelist.net/images/anime/11/76343.jpg"),
                ("Shirobako", "https://cdn.myanimelist.net/images/anime/10/81535.jpg"),
                ("Hanasaku Iroha", "https://cdn.myanimelist.net/images/anime/12/75333.jpg"),
                ("Laid-Back Camp", "https://cdn.myanimelist.net/images/anime/12/84945.jpg"),
                ("Tamayura", "https://cdn.myanimelist.net/images/anime/10/83023.jpg"),
                ("A Place Further than the Universe", "https://cdn.myanimelist.net/images/anime/10/80491.jpg"),
                ("K-On!", "https://cdn.myanimelist.net/images/anime/11/75817.jpg"),
                ("March Comes in Like a Lion 2nd Season", "https://cdn.myanimelist.net/images/anime/5/75587.jpg"),
            ],

            "sport": [
                ("Haikyuu!!", "https://cdn.myanimelist.net/images/anime/6/79665.jpg"),
                ("Kuroko's Basketball", "https://cdn.myanimelist.net/images/anime/10/79663.jpg"),
                ("Yuri on Ice", "https://cdn.myanimelist.net/images/anime/6/81937.jpg"),
                ("Free!", "https://cdn.myanimelist.net/images/anime/7/70/Free%21_cover.jpg"),
                ("Prince of Tennis", "https://cdn.myanimelist.net/images/anime/10/75687.jpg"),
                ("Hajime no Ippo", "https://cdn.myanimelist.net/images/anime/11/76405.jpg"),
                ("Ping Pong the Animation", "https://cdn.myanimelist.net/images/anime/13/80567.jpg"),
                ("Big Windup!", "https://cdn.myanimelist.net/images/anime/12/75309.jpg"),
                ("Captain Tsubasa", "https://cdn.myanimelist.net/images/anime/5/75433.jpg"),
                ("Eyeshield 21", "https://cdn.myanimelist.net/images/anime/10/75333.jpg"),
                ("Initial D", "https://cdn.myanimelist.net/images/anime/9/75797.jpg"),
                ("Diamond no Ace", "https://cdn.myanimelist.net/images/anime/12/76451.jpg"),
                ("Run with the Wind", "https://cdn.myanimelist.net/images/anime/12/81305.jpg"),
                ("All Out!!", "https://cdn.myanimelist.net/images/anime/12/82711.jpg"),
                ("Baby Steps", "https://cdn.myanimelist.net/images/anime/12/81523.jpg"),
            ],

            "psychologique": [
                ("Death Note", "https://cdn.myanimelist.net/images/anime/9/9453.jpg"),
                ("Monster", "https://cdn.myanimelist.net/images/anime/1/31491.jpg"),
                ("Steins;Gate", "https://cdn.myanimelist.net/images/anime/5/73199.jpg"),
                ("Psycho-Pass", "https://cdn.myanimelist.net/images/anime/11/70286.jpg"),
                ("Ergo Proxy", "https://cdn.myanimelist.net/images/anime/5/75543.jpg"),
                ("Paranoia Agent", "https://cdn.myanimelist.net/images/anime/11/73855.jpg"),
                ("Serial Experiments Lain", "https://cdn.myanimelist.net/images/anime/12/75823.jpg"),
                ("Perfect Blue", "https://cdn.myanimelist.net/images/anime/11/75433.jpg"),
                ("Kaiji", "https://cdn.myanimelist.net/images/anime/6/75301.jpg"),
                ("Paprika", "https://cdn.myanimelist.net/images/anime/11/75345.jpg"),
                ("The Tatami Galaxy", "https://cdn.myanimelist.net/images/anime/10/75312.jpg"),
                ("Mirai Nikki", "https://cdn.myanimelist.net/images/anime/12/75323.jpg"),
                ("Zankyou no Terror", "https://cdn.myanimelist.net/images/anime/11/75431.jpg"),
                ("Texhnolyze", "https://cdn.myanimelist.net/images/anime/11/75412.jpg"),
                ("Boogiepop Phantom", "https://cdn.myanimelist.net/images/anime/11/75345.jpg"),
            ],

            "magie": [
                ("Black Clover", "https://cdn.myanimelist.net/images/anime/3/35/Black_Clover_Volume_1.jpg"),
                ("Cardcaptor Sakura", "https://cdn.myanimelist.net/images/anime/5/50/Cardcaptor_Sakura_Volume_1.jpg"),
                ("Little Witch Academia", "https://cdn.myanimelist.net/images/anime/7/80328.jpg"),
                ("Fairy Tail", "https://cdn.myanimelist.net/images/anime/5/42407.jpg"),
                ("Magi: The Labyrinth of Magic", "https://cdn.myanimelist.net/images/anime/11/75892.jpg"),
                ("Blue Exorcist", "https://cdn.myanimelist.net/images/anime/12/68037.jpg"),
                ("The Ancient Magus' Bride", "https://cdn.myanimelist.net/images/anime/10/82345.jpg"),
                ("Konosuba: God's Blessing on this Wonderful World!", "https://cdn.myanimelist.net/images/anime/12/74951.jpg"),
                ("Cautious Hero", "https://cdn.myanimelist.net/images/anime/10/100423.jpg"),
                ("How Not to Summon a Demon Lord", "https://cdn.myanimelist.net/images/anime/9/95567.jpg"),
                ("Little Witch Academia 2nd Season", "https://cdn.myanimelist.net/images/anime/12/83345.jpg"),
                ("Seirei Tsukai no Blade Dance", "https://cdn.myanimelist.net/images/anime/10/75355.jpg"),
                ("Mahouka Koukou no Rettousei", "https://cdn.myanimelist.net/images/anime/5/75397.jpg"),
                ("Grimgar: Ashes and Illusions", "https://cdn.myanimelist.net/images/anime/10/91823.jpg"),
                ("Zero no Tsukaima", "https://cdn.myanimelist.net/images/anime/12/75403.jpg"),
            ],
        }

    @app_commands.command(name="anime", description="Obtenir un anime populaire d'un genre spécifique")
    @app_commands.describe(genre="Genre de l'anime (ex: romance, action, comédie...)")
    async def anime(self, interaction: discord.Interaction, genre: str):
        genre = genre.lower()
        if genre not in self.animes:
            await interaction.response.send_message(
                "❌ Genre invalide. Genres disponibles : " + ", ".join(self.animes.keys()),
                ephemeral=True
            )
            return

        title, image_url = random.choice(self.animes[genre])
        embed = discord.Embed(title=title, color=discord.Color.purple())
        embed.set_image(url=image_url)
        embed.set_footer(text=f"Genre : {genre.capitalize()} | Lollipop 💜")

        await interaction.response.send_message(embed=embed)

# --- Setup Cog ---
async def setup(bot: commands.Bot):
    cog = Anime(bot)
    await bot.add_cog(cog)
    if hasattr(bot, "tree") and settings.dev_guild_id:
        guild = discord.Object(id=settings.dev_guild_id)
        bot.tree.add_command(cog.anime, guild=guild)
