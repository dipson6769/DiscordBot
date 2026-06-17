import discord
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Load environment variables from .env file
Bot_Token=os.getenv("Bot_Token")
# Enable intents
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"✅ Logged in as {client.user}")

    # Set the bot's status and activity
    await client.change_presence(
        status=discord.Status.offline,
        activity=discord.Game(name="Helping users!")
    )

@client.event
async def on_message(message):
    # Ignore messages from bots
    if message.author.bot:
        return

    await message.channel.send(
        f"Hi {message.author.mention}! 👋\n"
        "Thank you for your message.\n"
        "The main person is currently unavailable.\n"
        "They'll reply as soon as possible!"
    )

# Replace with your bot token
client.run(Bot_Token)