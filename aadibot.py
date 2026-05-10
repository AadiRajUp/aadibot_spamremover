import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

from flask import Flask
from threading import Thread

app = Flask("")

@app.route("/")
def home():
    return "Bot is alive!"

def run_server():
    app.run(host="0.0.0.0", port=8080)

Thread(target=run_server, daemon=True).start()




load_dotenv()

SECRET_TOKEN=os.getenv("DISCORD_KEY")
intents = discord.Intents.default()
intents.message_content=True
intents.members=True
bot = commands.Bot(command_prefix='!',intents=intents)

@bot.event
async def on_ready():
    # Tell the type checker that User is filled up at this point
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')
"""
@bot.command()
async def hello(ctx):
	await ctx.send(f"HELLO {ctx.author.mention}")
"""
@bot.command()
@commands.has_permissions(manage_messages=True)
async def remove_spam(ctx, user : discord.Member):
	await ctx.message.delete()
	for channel in ctx.guild.text_channels:
		try:
			async for message in channel.history(limit=2):
				if message.author==user:
					await message.delete()
					print(f"message deleted")
		except discord.Forbidden:
			pass
"""
@bot.command()
async def echo_history(ctx):
	async for message in ctx.channel.history(limit = 5):
		await ctx.send(f"{message.author}:{message.content}")
		if message.attachments:
			for attachment in message.attachments:
				await ctx.send(f"{message.author}:{attachment.content_type}")

				await ctx.send(f"{message.author}:{attachment.filename}")

				await ctx.send(f"{message.author}:{attachment.url}")
"""
bot.run(SECRET_TOKEN)
