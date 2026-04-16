import discord
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Zalogowano jako {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.lower() == "ping":
        await message.channel.send("Pong!")

client.run(MTQ2NjE2NjMyNTYyMDY0MTkzNA.GDf5rk.FGULqPxVbQldF3TeniAMKa_ljWkFLadzWVrLCs)