import discord
import os
from flask import Flask
from threading import Thread

# --- CONFIGURAZIONE SERVER WEB PER RENDER ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
# --------------------------------------------

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

parole_vietate = ["coglione", "succhiami", "vaffanculo", "gay", "frocio", "stronzo", "negro", "nigger", "nigga", "porco dio", "dio cane", "dioporco", "diocane", "troia"] # Aggiungi qui le tue parole

@client.event
async def on_ready():
    print(f'Bot online come {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    msg = message.content.lower()
    if any(parola in msg for parola in parole_vietate):
        await message.delete()
        await message.channel.send(f"⚠️ {message.author.mention}, moderazione attiva! Non usare certe parole.")

# Avvia il server web prima del bot
keep_alive()

# Prende il Token dalle variabili d'ambiente di Render
TOKEN = os.getenv('DISCORD_TOKEN')
client.run(TOKEN)
