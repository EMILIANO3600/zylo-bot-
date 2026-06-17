import discord
import os
from keep_alive import keep_alive

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = discord.Bot(intents=intents)

@bot.event
async def on_ready():
    print(f'ZYLO BOT is ONLINE! Logged in as {bot.user}')

@bot.slash_command(name="ping", description="Test if bot dey alive")
async def ping(ctx):
    await ctx.respond("Pong! ZYLO don rise from dead! 🔥")

keep_alive()
bot.run(os.getenv('DISCORD_TOKEN'))
