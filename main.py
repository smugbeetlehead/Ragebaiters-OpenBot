import discord
from discord.ext import tasks, commands
import asyncio
import os
from dotenv import load_dotenv, dotenv_values
from discord import app_commands
import time
import google.generativeai as genai
from collections import deque
from random import *
import re

load_dotenv("bot.env")
TOKEN = os.getenv("DISCORD_TOKEN")
load_dotenv('gemini.env')
GEMINI_API_KEY = [k.strip() for k in os.getenv("GEMINI_API_KEY").split(',') if k.strip()]
DEVELOPER_ID = 1312237771624284273
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.reactions = True
bot = commands.Bot(command_prefix="!", intents=intents)