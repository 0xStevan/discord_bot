import discord
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"{client.user} is online!")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.lower() == "hi":
        await message.channel.send("Hello there!")
    elif message.content.lower() == "hello":
        await message.channel.send("Hi")
        

client.run(TOKEN)