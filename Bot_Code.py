import discord
from discord.ext import commands
import os
import random



intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'Você logou como {bot.user}')


@bot.command()
async def botburro(ctx):
    await ctx.send('Me desculpe, eu sei que sou um bot noob feio e bobinho😭.  ')



@bot.command()
async def meme(ctx):
    arquivos = os.listdir("images")
    arquivo_aleatorio = random.choice(arquivos)

    with open(f'images/{arquivo_aleatorio}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send("Tá:", file=picture)


bot.run("TOKEN")
