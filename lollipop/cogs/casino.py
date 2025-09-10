import random
import discord
from discord import app_commands, ui
from discord.ext import commands
import json
import os
from ..settings import settings

BALANCE_FILE = "balances.json"

# --- Fonctions utilitaires ---
def load_balances():
    if os.path.exists(BALANCE_FILE):
        with open(BALANCE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_balances(balances):
    with open(BALANCE_FILE, "w") as f:
        json.dump(balances, f, indent=4)

def get_balance(user_id):
    balances = load_balances()
    return balances.get(str(user_id), 100)

def update_balance(user_id, amount):
    balances = load_balances()
    balances[str(user_id)] = balances.get(str(user_id), 100) + amount
    save_balances(balances)

# --- Affichage cartes ---
def display_cards(cards):
    return " ".join(f"{v}{s}" for v, s in cards)

# --- Cog Casino ---
class Casino(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # --- Voir son solde ---
    @app_commands.command(name="balance", description="Voir ton solde d'argent")
    async def balance(self, interaction: discord.Interaction):
        money = get_balance(interaction.user.id)
        embed = discord.Embed(
            description=f"💰 {interaction.user.mention}, tu as **{money}** pièces.",
            color=discord.Color.purple()
        )
        embed.set_footer(text="Lollipop 💜")
        await interaction.response.send_message(embed=embed)

    # --- Coinflip ---
    @app_commands.command(name="coinflip", description="Parie une somme sur pile ou face")
    @app_commands.describe(choix="Ton choix (pile ou face)", mise="Somme à parier")
    async def coinflip(self, interaction: discord.Interaction, choix: str, mise: int):
        choix = choix.lower()
        if choix not in ["pile", "face"]:
            embed = discord.Embed(description="❌ Choisis `pile` ou `face`.", color=discord.Color.red())
            embed.set_footer(text="Lollipop 💜")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return
        balance = get_balance(interaction.user.id)
        if mise <= 0 or mise > balance:
            embed = discord.Embed(description="❌ Mise invalide ou trop élevée.", color=discord.Color.red())
            embed.set_footer(text="Lollipop 💜")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return

        result = random.choice(["pile", "face"])
        if result == choix:
            gain = mise + round(mise / 4)
            update_balance(interaction.user.id, gain)
            embed = discord.Embed(
                description=f"🎉 C'est **{result}** ! Tu gagnes {gain} pièces.",
                color=discord.Color.green()
            )
        else:
            update_balance(interaction.user.id, -mise)
            embed = discord.Embed(
                description=f"😢 C'est **{result}**... Tu perds {mise} pièces.",
                color=discord.Color.red()
            )
        embed.set_footer(text="Lollipop 💜")
        await interaction.response.send_message(embed=embed)

    # --- Slots ---
    @app_commands.command(name="slots", description="Machine à sous 🎰")
    @app_commands.describe(mise="Somme à parier")
    async def slots(self, interaction: discord.Interaction, mise: int):
        balance = get_balance(interaction.user.id)
        if mise <= 0 or mise > balance:
            embed = discord.Embed(description="❌ Mise invalide ou trop élevée.", color=discord.Color.red())
            embed.set_footer(text="Lollipop 💜")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return

        emojis = ["🍒", "🍋", "🍊", "🍇", "🔔", "⭐", "🍉"]
        result = [random.choice(emojis) for _ in range(3)]

        if len(set(result)) == 1:
            gain = mise * 5
            update_balance(interaction.user.id, gain)
            desc = f"🎉 JACKPOT {interaction.user.mention}! {' '.join(result)} → Tu gagnes {gain} pièces!"
            color = discord.Color.green()
        elif len(set(result)) == 2:
            gain = mise * 2
            update_balance(interaction.user.id, gain)
            desc = f"✨ Deux symboles identiques {interaction.user.mention} {' '.join(result)} → Tu gagnes {gain} pièces!"
            color = discord.Color.green()
        else:
            update_balance(interaction.user.id, -mise)
            desc = f"😢 Pas de chance {interaction.user.mention} {' '.join(result)} → Tu perds {mise} pièces."
            color = discord.Color.red()

        embed = discord.Embed(description=desc, color=color)
        embed.set_footer(text="Lollipop 💜")
        await interaction.response.send_message(embed=embed)

    # --- Blackjack ---
    @app_commands.command(name="blackjack", description="Joue au blackjack 🃏")
    @app_commands.describe(mise="Somme à parier")
    async def blackjack(self, interaction: discord.Interaction, mise: int):
        balance = get_balance(interaction.user.id)
        if mise <= 0 or mise > balance:
            embed = discord.Embed(description="❌ Mise invalide ou trop élevée.", color=discord.Color.red())
            embed.set_footer(text="Lollipop 💜")
            await interaction.response.send_message(embed=embed, ephemeral=True)
            return

        valeurs = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        symboles = ["♥️", "♦️", "♣️", "♠️"]
        deck = [(v, s) for v in valeurs for s in symboles]
        random.shuffle(deck)

        player_cards = [deck.pop(), deck.pop()]
        dealer_cards = [deck.pop(), deck.pop()]

        view = BlackjackView(interaction.user.id, deck, player_cards, dealer_cards, mise)
        embed = view.get_embed()
        embed.set_footer(text="Lollipop 💜 | Clique sur Hit ou Stand pour jouer")
        await interaction.response.send_message(embed=embed, view=view)


# --- Vue pour boutons Blackjack ---
class BlackjackView(ui.View):
    def __init__(self, user_id, deck, player_cards, dealer_cards, mise):
        super().__init__(timeout=120)
        self.user_id = user_id
        self.deck = deck
        self.player_cards = player_cards
        self.dealer_cards = dealer_cards
        self.mise = mise

    def value(self, card):
        v, _ = card
        if v in ["J", "Q", "K"]:
            return 10
        if v == "A":
            return 11
        return int(v)

    def total(self, cards):
        total = sum(self.value(c) for c in cards)
        aces = sum(1 for c in cards if c[0] == "A")
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    def get_embed(self, reveal_dealer=False, end=False, result_text=None):
        total_player = self.total(self.player_cards)
        total_dealer = self.total(self.dealer_cards)

        if reveal_dealer:
            dealer_display = display_cards(self.dealer_cards)
            dealer_total = f" → **Total : {total_dealer}**"
        else:
            dealer_display = f"{self.dealer_cards[0][0]}{self.dealer_cards[0][1]} 🂠"
            dealer_total = ""

        # couleur finale selon résultat
        color = (
            discord.Color.green() if end and result_text and "gagnes" in result_text
            else discord.Color.red() if end and result_text and "perds" in result_text
            else discord.Color.purple()
        )

        embed = discord.Embed(
            title="🃏 Blackjack Casino",
            description=f"💰 Mise : **{self.mise}** pièces",
            color=color
        )

        embed.add_field(name="🧑‍💼 Tes cartes", value=f"{display_cards(self.player_cards)}\n→ **Total : {total_player}**", inline=False)
        embed.add_field(name="🎲 Cartes du croupier", value=f"{dealer_display}{dealer_total}", inline=False)

        if not end:
            embed.set_footer(text="➡️ Clique sur un bouton pour jouer (Hit ou Stand) | Lollipop 💜")
        else:
            embed.add_field(name="Résultat", value=result_text, inline=False)
            embed.set_footer(text="Merci d'avoir joué au Blackjack 🎰 | Lollipop 💜")

        return embed

    async def end_game(self, interaction, result_text, gain):
        if gain != 0:
            update_balance(self.user_id, gain)
        for child in self.children:
            child.disabled = True
        embed = self.get_embed(reveal_dealer=True, end=True, result_text=result_text)
        await interaction.response.edit_message(embed=embed, view=self)

    @ui.button(label="Hit", style=discord.ButtonStyle.green)
    async def hit(self, interaction: discord.Interaction, button: ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce n'est pas ton jeu.", ephemeral=True)
            return
        self.player_cards.append(self.deck.pop())
        total_player = self.total(self.player_cards)
        if total_player > 21:
            await self.end_game(interaction, f"💥 Bust ! Tu as {total_player} → -{self.mise} pièces", -self.mise)
        else:
            embed = self.get_embed()
            await interaction.response.edit_message(embed=embed, view=self)

    @ui.button(label="Stand", style=discord.ButtonStyle.red)
    async def stand(self, interaction: discord.Interaction, button: ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("❌ Ce n'est pas ton jeu.", ephemeral=True)
            return
        total_player = self.total(self.player_cards)
        total_dealer = self.total(self.dealer_cards)

        while total_dealer < 17:
            self.dealer_cards.append(self.deck.pop())
            total_dealer = self.total(self.dealer_cards)

        if total_dealer > 21 or total_player > total_dealer:
            gain = round(self.mise * 1.5)
            result_text = f"🎉 Tu gagnes ! {total_player} vs {total_dealer} → +{gain} pièces"
        elif total_player == total_dealer:
            gain = 0
            result_text = f"😐 Égalité {total_player} vs {total_dealer} → Ta mise est conservée"
        else:
            gain = -self.mise
            result_text = f"😢 Tu perds {total_player} vs {total_dealer} → -{self.mise} pièces"

        await self.end_game(interaction, result_text, gain)


# --- Setup Cog ---
async def setup(bot: commands.Bot):
    cog = Casino(bot)
    await bot.add_cog(cog)
    if hasattr(bot, "tree") and settings.dev_guild_id:
        guild = discord.Object(id=settings.dev_guild_id)
        bot.tree.add_command(cog.balance, guild=guild)
        bot.tree.add_command(cog.coinflip, guild=guild)
        bot.tree.add_command(cog.slots, guild=guild)
        bot.tree.add_command(cog.blackjack, guild=guild)
