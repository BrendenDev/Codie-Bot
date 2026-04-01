import discord
from discord.ext import commands
from discord import app_commands
import logging
from dotenv import load_dotenv
import os
from datetime import timedelta

# Load environment variables from .env
load_dotenv()
token = os.getenv('DISCORD_TOKEN')

# Configure logging to a local file for debugging
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')

# Intents tell Discord what events and data this bot can access
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# Create the bot instance with command prefix and intents
bot = commands.Bot(command_prefix="!", intents=intents)

GUILD_ID = 1485589969488580641
synced = False

member_role = "Member"

# Event: runs once when the bot has connected
@bot.event
async def on_ready():
    global synced
    if not synced:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        synced_commands = await bot.tree.sync(guild=guild)
        print(f"Synced {len(synced_commands)} commands to guild {GUILD_ID}")
        synced = True

    print(f"We are ready to go in, {bot.user.name}")
    
# Event: runs when a new member joins the server
@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the server, {member.name}!")
    
# Event: runs on every message the bot can read
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    if "kys" in message.content.lower():
        await message.delete()
        await message.channel.send(f"{message.author.mention}, that's a harmful phrase. Please be mindful of your words.")
        
    # Keep this so commands still work when on_message is overridden
    await bot.process_commands(message)
    
# Command: simple hello for teaching command basics
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.mention}!")
    
# Command: assign a role to the command author
@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=member_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention}, you have been assigned the {member_role} role!")
    else:
        await ctx.send("Role doesn't exist")
        
# Command: remove a role from the command author
@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=member_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention}, the {member_role} role has been removed from you.")
    else:
        await ctx.send("Role doesn't exist")
        
# Command with permission gate: requires Member role
@bot.command()
@commands.has_role(member_role)
async def programmer(ctx):
    await ctx.send("Welcome to the secret command, only for programmers!")
    
# Error handler for the programmer command
@programmer.error
async def programmer_error(ctx, error):
    if isinstance(error, commands.MissingRole):
        await ctx.send("You don't have permission to do that!")

# Command: DM the author with their message
@bot.command()
async def dm(ctx, *, msg):
    await ctx.author.send(f"You said: {msg}")
    
# Command: demonstrate reply behavior
@bot.command()
async def reply(ctx):
    await ctx.reply("This is a reply to your message!")
    
# Command: create a one-hour poll
@bot.command()
async def poll(ctx, *, question):
    poll = discord.Poll(question=question, duration=timedelta(hours=1))
    poll.add_answer(text="Yes")
    poll.add_answer(text="No")
    await ctx.send(poll=poll)

@bot.command()
async def test(ctx, *args):
    arguments = ', '.join(args)
    await ctx.send(f'{len(args)} arguments: {arguments}')

@bot.hybrid_command(name="hybrid", description="A command that works as both a prefix and slash command")
async def hybrid(ctx):
    await ctx.send("This command can be used as both a prefix and slash command!")

@bot.tree.command(name="ping", description="Replies with pong!")
async def ping(interaction: discord.Interaction):
    # Interaction must be responded to
    await interaction.response.send_message("Pong!")

    
bot.run(token, log_handler=handler, log_level=logging.DEBUG)