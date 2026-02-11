import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True

# Create bot instance
bot = commands.Bot(command_prefix='!', intents=intents)

# Load cogs
async def load_cogs():
    """Load all command cogs"""
    await bot.load_extension('commands.incident_report')
    print('✅ Loaded incident_report cog')

# Event: Bot is ready
@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    print('------')
    
    # Sync slash commands
    try:
        synced = await bot.tree.sync()
        print(f'✅ Synced {len(synced)} slash command(s)')
    except Exception as e:
        print(f'❌ Failed to sync commands: {e}')
    
    # Set bot status
    await bot.change_presence(activity=discord.Game(name="Towing skill issue civillian 🚚"))

# Event: Bot joins a server
@bot.event
async def on_guild_join(guild):
    print(f'Joined new guild: {guild.name} (ID: {guild.id})')

# Event: Bot leaves a server
@bot.event
async def on_guild_remove(guild):
    print(f'Left guild: {guild.name} (ID: {guild.id})')

# Event: Message received (for logging or custom handling)
@bot.event
async def on_message(message):
    # Ignore messages from the bot itself
    if message.author == bot.user:
        return
    
    # Process commands
    await bot.process_commands(message)

# Basic command: Ping
@bot.command(name='ping', help='Check bot latency')
async def ping(ctx):
    latency = round(bot.latency * 1000)
    await ctx.send(f'🏓 Pong! Latency: {latency}ms')

# Basic command: Info
@bot.command(name='info', help='Display bot information')
async def info(ctx):
    embed = discord.Embed(
        title="Bot Information",
        description="A Discord bot ready for your custom commands!",
        color=discord.Color.blue()
    )
    embed.add_field(name="Servers", value=len(bot.guilds), inline=True)
    embed.add_field(name="Users", value=len(bot.users), inline=True)
    embed.add_field(name="Prefix", value=bot.command_prefix, inline=True)
    embed.set_footer(text=f"Requested by {ctx.author.name}")
    await ctx.send(embed=embed)

# Error handling for regular commands
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("❌ Command not found. Use !help to see available commands.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ Missing required argument: {error.param.name}")
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ You don't have permission to use this command.")
    else:
        print(f'Error: {error}')
        await ctx.send("❌ Bot Error Contact @manovtsu")

# Error handling for slash commands
@bot.tree.error
async def on_app_command_error(interaction: discord.Interaction, error: discord.app_commands.AppCommandError):
    print(f'Slash command error: {error}')
    if interaction.response.is_done():
        await interaction.followup.send("❌ Bot Error Contact @manovtsu", ephemeral=True)
    else:
        await interaction.response.send_message("❌ Bot Error Contact @manovtsu", ephemeral=True)

# Run the bot
async def main():
    """Main function to start the bot"""
    async with bot:
        await load_cogs()
        TOKEN = os.getenv('DISCORD_TOKEN')
        if not TOKEN:
            print("Error: DISCORD_TOKEN not found in environment variables!")
            print("Please create a .env file with your bot token.")
            return
        await bot.start(TOKEN)

if __name__ == '__main__':
    asyncio.run(main())
