import discord
from discord.ext import commands
import json
import os
import asyncio

class FerrariAcceptDeclineView(discord.ui.View):
    """View for Ferrari admin to accept or decline incident report"""
    
    def __init__(self, report_data, config):
        super().__init__(timeout=None)
        self.report_data = report_data
        self.config = config
    
    @discord.ui.button(label="Accept", style=discord.ButtonStyle.green, emoji="✅", custom_id="ferrari_accept")
    async def accept_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle accept button click"""
        # Check if user has Ferrari admin role
        ferrari_admin_role_id = int(self.config['roles']['ferrari_admin'])
        if not any(role.id == ferrari_admin_role_id for role in interaction.user.roles):
            await interaction.response.send_message(
                "❌ You don't have permission to accept reports.",
                ephemeral=True
            )
            return
        
        # Show repair details modal
        modal = FerrariRepairModal(self.report_data, self.config)
        await interaction.response.send_modal(modal)
    
    @discord.ui.button(label="Decline", style=discord.ButtonStyle.red, emoji="❌", custom_id="ferrari_decline")
    async def decline_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle decline button click"""
        # Check if user has Ferrari admin role
        ferrari_admin_role_id = int(self.config['roles']['ferrari_admin'])
        if not any(role.id == ferrari_admin_role_id for role in interaction.user.roles):
            await interaction.response.send_message(
                "❌ You don't have permission to decline reports.",
                ephemeral=True
            )
            return
        
        # Update the message to show declined status
        await interaction.response.send_message(
            f"❌ **Report Declined by {interaction.user.mention}**",
            ephemeral=False
        )
        
        # Disable buttons
        for item in self.children:
            item.disabled = True
        
        await interaction.message.edit(view=self)


class FerrariCompletionView(discord.ui.View):
    """View for Ferrari mechanic to mark work as complete"""
    
    def __init__(self, config):
        super().__init__(timeout=None)
        self.config = config
    
    @discord.ui.button(label="Mark as Complete", style=discord.ButtonStyle.green, emoji="✅", custom_id="ferrari_complete")
    async def complete_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle completion button click"""
        # Check if user has Ferrari mechanic role
        ferrari_mechanic_role_id = int(self.config['roles']['ferrari_mechanic'])
        if not any(role.id == ferrari_mechanic_role_id for role in interaction.user.roles):
            await interaction.response.send_message(
                "❌ You don't have permission to mark reports as complete.",
                ephemeral=True
            )
            return
        
        # Send confirmation message
        await interaction.response.send_message(
            f"✅ **Work Completed!**\n{interaction.user.mention} has marked this repair as complete.",
            ephemeral=False
        )
        
        # Disable the button
        for item in self.children:
            item.disabled = True
        
        # Update the embed to show completed status
        try:
            embed = interaction.message.embeds[0]
            embed.color = discord.Color.blue()
            embed.title = "✅ Ferrari Variasi - Repair Completed"
            embed.set_footer(text=f"Completed by {interaction.user.display_name}")
            
            await interaction.message.edit(embed=embed, view=self)
        except Exception as e:
            print(f"Error updating completion status: {e}")


class FerrariRepairModal(discord.ui.Modal, title="Ferrari Variasi - Repair Details"):
    """Modal for Ferrari admin to fill repair details"""
    
    def __init__(self, report_data, config):
        super().__init__()
        self.report_data = report_data
        self.config = config
        
        self.add_item(discord.ui.TextInput(
            label="Damaged Parts / Repair List",
            placeholder="List all damaged parts and repairs needed...",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=1000
        ))
        
        self.add_item(discord.ui.TextInput(
            label="Thread Link",
            placeholder="Paste the thread link here",
            style=discord.TextStyle.short,
            required=True,
            max_length=500
        ))
        
        self.add_item(discord.ui.TextInput(
            label="Status",
            placeholder="Paid or No",
            style=discord.TextStyle.short,
            required=True,
            max_length=50
        ))
    
    async def on_submit(self, interaction: discord.Interaction):
        """Handle repair details form submission"""
        try:
            await interaction.response.defer(ephemeral=True)
            
            # Get form values
            damaged_parts = self.children[0].value
            thread_link = self.children[1].value
            status = self.children[2].value
            
            # Get Ferrari channel
            ferrari_channel_id = int(self.config['channels']['ferrari_channel'])
            ferrari_channel = interaction.guild.get_channel(ferrari_channel_id)
            
            if not ferrari_channel:
                await interaction.followup.send(
                    "❌ Ferrari channel not found!",
                    ephemeral=True
                )
                return
            
            # Get Ferrari mechanic role
            ferrari_mechanic_role_id = int(self.config['roles']['ferrari_mechanic'])
            ferrari_mechanic_role = interaction.guild.get_role(ferrari_mechanic_role_id)
            
            # Create final repair embed
            embed = discord.Embed(
                title="🔧 Ferrari Variasi - Repair Assignment",
                description=f"**Accepted by:** {interaction.user.mention}",
                color=discord.Color.green()
            )
            
            # Original report details
            embed.add_field(name="👤 Reporter", value=self.report_data['user'].mention, inline=True)
            embed.add_field(name="🚗 Vehicle Plate", value=self.report_data['vehicle_plate'], inline=True)
            embed.add_field(name="🏭 Vehicle Brand", value=self.report_data['vehicle_brand'], inline=True)
            embed.add_field(name="🚙 Vehicle Name", value=self.report_data['vehicle_name'], inline=True)
            embed.add_field(name="📄 Vehicle Exempt", value=self.report_data['vehicle_exempt'], inline=True)
            embed.add_field(name="📝 Accident Details", value=self.report_data['accident_details'], inline=False)
            
            # Repair details
            embed.add_field(name="🔧 Damaged Parts / Repair List", value=damaged_parts, inline=False)
            embed.add_field(name="🔗 Thread Link", value=thread_link, inline=False)
            embed.add_field(name="💰 Status", value=status, inline=False)
            
            if self.report_data.get('photo_url'):
                embed.add_field(name="📸 Photo Evidence", value=self.report_data['photo_url'], inline=False)
                # Set first image as embed image
                first_url = self.report_data['photo_url'].split('\n')[0]
                try:
                    embed.set_image(url=first_url)
                except:
                    pass
            
            # Send to Ferrari channel with mechanic mention
            mention_text = f"{ferrari_mechanic_role.mention if ferrari_mechanic_role else 'Mechanics'} - New repair assignment!"
            
            # Create completion view for mechanics
            completion_view = FerrariCompletionView(self.config)
            
            await ferrari_channel.send(content=mention_text, embed=embed, view=completion_view)
            
            # Disable buttons on original message
            try:
                for item in interaction.message.components:
                    for button in item.children:
                        button.disabled = True
                await interaction.message.edit(view=None)
            except:
                pass
            
            await interaction.followup.send(
                "✅ Repair details submitted and mechanics have been notified!",
                ephemeral=True
            )
            
        except Exception as e:
            print(f"Error in Ferrari repair modal: {e}")
            await interaction.followup.send(
                "❌ Bot Error Contact @manovtsu",
                ephemeral=True
            )


async def send_ferrari_report(bot, config, report_data):
    """Send incident report to Ferrari channel for approval"""
    try:
        # Get Ferrari channel
        ferrari_channel_id = int(config['channels']['ferrari_channel'])
        ferrari_channel = bot.get_channel(ferrari_channel_id)
        
        if not ferrari_channel:
            print(f"Ferrari channel not found: {ferrari_channel_id}")
            return
        
        # Get Ferrari admin role
        ferrari_admin_role_id = int(config['roles']['ferrari_admin'])
        ferrari_admin_role = bot.guilds[0].get_role(ferrari_admin_role_id) if bot.guilds else None
        
        # Create incident embed
        embed = discord.Embed(
            title="🚨 New Ferrari Variasi Incident Report",
            description="Please review and accept or decline this report.",
            color=discord.Color.orange()
        )
        
        embed.add_field(name="👤 Reporter", value=report_data['user'].mention, inline=True)
        embed.add_field(name="🚗 Vehicle Plate", value=report_data['vehicle_plate'], inline=True)
        embed.add_field(name="🏭 Vehicle Brand", value=report_data['vehicle_brand'], inline=True)
        embed.add_field(name="🚙 Vehicle Name", value=report_data['vehicle_name'], inline=True)
        embed.add_field(name="📄 Vehicle Exempt", value=report_data['vehicle_exempt'], inline=True)
        embed.add_field(name="📝 Accident Details", value=report_data['accident_details'], inline=False)
        
        if report_data.get('photo_url'):
            embed.add_field(name="📸 Photo Evidence", value=report_data['photo_url'], inline=False)
            # Set first image as embed image
            first_url = report_data['photo_url'].split('\n')[0]
            try:
                embed.set_image(url=first_url)
            except:
                pass
        
        # Create accept/decline view
        view = FerrariAcceptDeclineView(report_data, config)
        
        # Send to Ferrari channel with admin mention
        mention_text = f"{ferrari_admin_role.mention if ferrari_admin_role else 'Admins'} - New incident report for review!"
        await ferrari_channel.send(content=mention_text, embed=embed, view=view)
        
        print(f"✅ Sent Ferrari report to channel {ferrari_channel_id}")
        
    except Exception as e:
        print(f"Error sending Ferrari report: {e}")


# This module doesn't need a setup function as it's imported as utilities
