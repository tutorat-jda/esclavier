import os  
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def bonjour (ctx):
  await ctx.send(f"Bonjour {ctx.author} !")

print(os.environ.get("TOKEN_BOT"))

token = os.environ['TOKEN_BOT']
bot.run(token)