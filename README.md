    # Discord Bot

A fully functional Discord bot built with discord.py, ready for custom commands.

## Features

- ✅ Basic bot setup with proper event handling
- ✅ Command prefix: `!`
- ✅ Built-in commands: `!ping` and `!info`
- ✅ Error handling
- ✅ Status display
- ✅ Ready to add custom commands

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- A Discord account
- A Discord bot token

### 2. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" tab and click "Add Bot"
4. Under the bot's username, click "Reset Token" to get your bot token
5. **Important**: Enable these Privileged Gateway Intents:
   - Presence Intent
   - Server Members Intent
   - Message Content Intent
6. Go to OAuth2 > URL Generator:
   - Select `bot` scope
   - Select permissions you need (Administrator for full access, or specific permissions)
   - Copy the generated URL and open it in your browser to invite the bot

### 3. Install Dependencies

Open a terminal in the bot directory and run:

```bash
pip install -r requirements.txt
```

### 4. Configure the Bot

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Open `.env` and replace `your_bot_token_here` with your actual bot token:
   ```
   DISCORD_TOKEN=your_actual_token_here
   ```

### 5. Run the Bot

```bash
python bot.py
```

You should see a message saying the bot has connected to Discord!

## Built-in Commands

### Prefix Commands
- `!ping` - Check bot latency
- `!info` - Display bot information
- `!help` - Show all available commands

### Slash Commands
- `/incidentreport` - Post incident report information and button (Restricted to specific role)

## Incident Report System

The bot includes a full incident report system with:
- Slash command to post incident report information
- Interactive button for users to file reports
- Multi-step form with validation
- Auto-submission to designated channel

**Configuration:** Edit `config/incident_config.json` to customize:
- Channel IDs
- Role IDs
- Mechanic companies list (add/remove)
- Vehicle exempts list (add/remove)

See commands/
│   ├── __init__.py
│   └── incident_report.py    # Incident report command & modals
├── config/
│   ├── __init__.py
│   └── incident_config.json  # Editable configuration
├── utils/
│   ├── __init__.py
│   └── checks.py             # Permission checks
├── bot.py                    # Main bot file
├── requirements.txt          # Python dependencies
├── .env                      # Your bot token (don't share this!)
├── .env.example              # Example environment file
├── .gitignore                # Git ignore rules
├── CONFIG_GUIDE.md           # Configuration guide
└── README.md       y` using the `@bot.command()` decorator:

```python
@bot.command(name='hello', help='Say hello')
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}!')
```

### Slash Commands
Create a new file in the `commands/` folder:

```python
from discord import app_commands
from discord.ext import commands

class MyCommand(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="mycommand", description="My custom command")
    async def my_command(self, interaction):
        await interaction.response.send_message("Hello!")

async def setup(bot):
    await bot.add_cog(MyCommand(bot))
```

Then load it in `bot.py` by adding to the `load_cogs()` function.

## Project Structure

```
Bot OCDIDRP/
├── bot.py              # Main bot file
├── requirements.txt    # Python dependencies
├── .env               # Your bot token (don't share this!)
├── .env.example       # Example environment file
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Troubleshooting

### Bot doesn't respond to commands
- Make sure Message Content Intent is enabled in Discord Developer Portal
- Check that the bot has permission to read and send messages in the channel

### "DISCORD_TOKEN not found" error
- Make sure you created a `.env` file (not `.env.example`)
- Make sure the token is on the line starting with `DISCORD_TOKEN=`

### Import errors
- Make sure you installed dependencies: `pip install -r requirements.txt`
- Make sure you're using Python 3.8 or higher

## Support

For issues with:
- discord.py: https://discordpy.readthedocs.io/
- Discord Developer Portal: https://discord.com/developers/docs

## License

Free to use and modify for your needs!
