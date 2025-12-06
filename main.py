import os
import discord
from discord.ext import tasks
import asyncio
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))
TARGET_USER_ID = int(os.getenv("TARGET_USER_ID"))
INTERVAL_HOURS = 2
MESSAGE = "AUTOMATIC REMINDER: Give me back my spoon"

intents = discord.Intents.default()
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f'{client.user} has connected to Discord!')
    if not send_reminder.is_running():
        send_reminder.start()


@tasks.loop(seconds=INTERVAL_HOURS)
async def send_reminder():
    try:
        channel = client.get_channel(CHANNEL_ID)
        if channel is None:
            print(f"Error: Could not find server with ID {CHANNEL_ID}")
            return

        now = datetime.now()
        next_hour = (now + timedelta(hours=INTERVAL_HOURS)).replace(minute=0, second=0, microsecond=0)
        delay = (next_hour - now).total_seconds()

        await asyncio.sleep(delay)

        user_mention = f"<@{TARGET_USER_ID}>"
        await channel.send(f"{MESSAGE}, {user_mention}")
        print(f"Reminder sent to channel")

    except Exception as e:
        print(f"Error sending message: {e}")


@send_reminder.before_loop
async def before_send_reminder():
    await client.wait_until_ready()

client.run(DISCORD_TOKEN)
