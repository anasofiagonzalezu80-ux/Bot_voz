from discord.ext import commands
import discord
import requests
from voz import vocaloid

TOKEN = ''  # Coloca aquí tu token

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.command()
async def hola(ctx):
    await ctx.send('¡Hola!')

def get_dato():
    url = f"https://uselessfacts.jsph.pl/random.json?language=es"
    try:
        res = requests.get(url)
        #if res.ok:
        if res.status_code == 200:
            return res.json().get("text","No se encontro tu dato interesante.")
    except requests.RequestException:
        pass
    return "No se encontro tu dato interesante."
@bot.command()
async def dato(ctx):
    facto = get_dato()
    vocaloid(facto)
    await ctx.send(facto)


bot.run(TOKEN)
 
