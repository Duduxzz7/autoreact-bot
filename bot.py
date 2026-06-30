import os
import discord

TOKEN = os.getenv("TOKEN")
CANAL_ID = int(os.getenv("CANAL_ID"))

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logado como {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.id == CANAL_ID:
        await message.add_reaction("✅")

client.run(TOKEN)
