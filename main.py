import discord
from discord.ext import commands
import requests
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

Token = os.getenv("TOKEN")
"""apikey = os.getenv("GENAI_API_KEY")

client = genai.Client(api_key=apikey)

response1 = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="こんにちは"
)
print(response1.text)"""

"""a = input("aaa:")
payload =  {
    "model":"qwen3:4b",
    "prompt":a,
    "stream":False,
}
response = requests.post("http://localhost:11434/api/generate", json = payload)
print(response.json()['response'])"""

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def onready():
    print(f"ログインしました:{bot.user.id}")


@bot.command()
async def ping(ctx):
    await ctx.send("pong")


"""@bot.command()
async def gemini(ctx,*,prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    await ctx.send(response.text)
    print(response.text)"""


@bot.command()
async def qwen(ctx, *, prompt):
    payload = {
        "model": "qwen3:4b",
        "prompt": prompt,
        "stream": False,
    }
    response = requests.post("http://localhost:11434/api/generate", json=payload)
    await ctx.send(response.json()["response"])


@bot.command()
async def gemma(ctx, *, prompt):
    payload = {
        "model": "gemma3:4b",
        "prompt": prompt,
        "stream": False,
    }
    response = requests.post("http://localhost:11434/api/generate", json=payload)
    await ctx.send(response.json()["response"])


bot.run(Token)
