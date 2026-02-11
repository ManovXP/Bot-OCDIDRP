import discord
from discord import app_commands

def has_role_id(role_id: int):
    """Check if user has a specific role by ID"""
    async def predicate(interaction: discord.Interaction) -> bool:
        if not interaction.guild:
            return False
        
        role = interaction.guild.get_role(role_id)
        if role is None:
            return False
        
        return role in interaction.user.roles
    
    return app_commands.check(predicate)
