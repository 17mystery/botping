import discord
from discord.ext import commands
import os

# Get token from environment variable
TOKEN = os.getenv('DISCORD_TOKEN')

if not TOKEN:
    raise ValueError("DISCORD_TOKEN environment variable not set!")

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.guild_messages = True
intents.members = True

client = commands.Bot(command_prefix='!', intents=intents)

# Configuration
ROLE_ID = 1501799816034779190  # Your role ID
ROLE_NAME = 'Teamer Ping'
RESPONSE_MESSAGES = [
    'Please Provide a way to join such as a Link, Your Roblox username, server code, and tell us the name of the teamer'
]

@client.event
async def on_ready():
    print(f'Logged in as {client.user.tag}')
    print(f'Watching for pings to role: {ROLE_NAME}')
    print(f'Bot is ready to use!')

@client.event
async def on_message(message):
    if message.author.bot:
        return
    
    try:
        # Check if the message mentions the specific role
        if ROLE_ID in [role.id for role in message.role_mentions]:
            response = RESPONSE_MESSAGES[0]
            await message.reply(f"{message.author.mention} {response}")
            print(f'Responded to {message.author} in #{message.channel.name}')
    except Exception as error:
        print(f'Error processing message: {error}')

# Run the bot
client.run(TOKEN)