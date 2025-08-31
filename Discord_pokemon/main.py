import os 
from dotenv import load_dotenv 
load_dotenv()

TOKEN = os.environ.get("DISCORD_TOKEN")

import discord
from discord.ext import commands

intents = discord.Intents.all()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("bot hazır")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.startswith("hello"):
        await message.channel.send(f"hello I am {bot.user.name}")
    if message.content.startswith("merhaba"):
        await message.channel.send(f"merhaba ben {bot.user.name}")

bot.run(TOKEN)