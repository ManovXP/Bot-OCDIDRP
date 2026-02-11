import discord
from discord import app_commands
from discord.ext import commands
import json
import os
from datetime import datetime
import asyncio
from commands.ferrari_handler import send_ferrari_report

class IncidentReport(commands.Cog):
    """Incident Report System"""
    
    def __init__(self, bot):
        self.bot = bot
        self.config = self.load_config()
        self.last_post_time = {}  # Track last post time per channel to prevent duplicates
    
    def load_config(self):
        """Load configuration from JSON file"""
        config_path = os.path.join('config', 'incident_config.json')
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ Config file not found: {config_path}")
            return None
        except json.JSONDecodeError as e:
            print(f"❌ Error parsing config file: {e}")
            return None
    
    @app_commands.command(name="incidentreport", description="Post the incident report embed with button")
    async def incident_report(self, interaction: discord.Interaction):
        """Post incident report embed (Admin only)"""
        
        # Check if user has the required role
        allowed_role_id = int(self.config['roles']['command_user'])
        if not any(role.id == allowed_role_id for role in interaction.user.roles):
            await interaction.response.send_message(
                "❌ You don't have permission to use this command.",
                ephemeral=True
            )
            return
        
        # Create embed
        embed = discord.Embed(
            title="**__Incident reports__**",
            description=(
                "🇬🇧\n"
                "An incident report is where you record any accidents involving your vehicle, such as overturning, "
                "falling off a cliff, or catching fire. Civilians are required to submit their reports here; it is not optional. "
                "The mechanic company will be managed by Ferrari Variasi or another mechanic company. Prices range from "
                "100,000 to 1,000,000 IDR, depending on the vehicle type.\n\n"
                "Fires can cost up to 750,000 - 2 million IDR.\n\n"
                "**INCIDENT REPORTS ARE ONLY FOR VEHICLES THAT OVERTURN, FALL OFF A CLIFF, OR BREAK FIRE.\n"
                "NOTE: For certain roleplays, such as mountain roleplays, this report is canceled due to the potential for chaos.**\n\n"
                "🇮🇩\n"
                "Incident report adalah tempat Anda mencatat kecelakaan apa pun yang melibatkan kendaraan Anda, "
                "seperti terbalik, jatuh dari tebing, atau terbakar. Warga sipil wajib mengirimkan laporan mereka di sini; "
                "ini bukan pilihan. Perusahaan mekanik akan dikelola oleh Ferrari Variasi atau perusahaan mekanik lainnya. "
                "Harga berkisar antara 100.000 hingga 1.000.000 IDR, tergantung jenis kendaraan.\n\n"
                "Kebakaran dapat menelan biaya hingga 750.000 - 2 juta IDR.\n\n"
                "**LAPORAN INSIDEN HANYA UNTUK KENDARAAN YANG TERBALIK, JATUH DARI TEBING, ATAU TERBAKAR.\n"
                "CATATAN: Untuk roleplay tertentu, seperti roleplay pegunungan, laporan ini dibatalkan karena potensi kekacauan.**"
            ),
            color=discord.Color.red()
        )
        
        # Add mechanics information field
        embed.add_field(
            name="**AVAILABLE MECHANICS:**",
            value=(
                "*You can pick one of this mechanics to handle your vehicle.*\n\n"
                "**Tokoma Astra** : https://discord.gg/dPZzkfkjsN\n"
                "**Ferrari Variasi:** (Accepts every vehicle): https://discord.gg/vtWD3A9vrn\n"
                "**Signature Automotive:**  (Accepts every vehicle) https://discord.gg/p4kyHeQMAF\n"
                "**Mestibis Motors**: https://discord.gg/aZAkf9q3qu\n"
                "**TransUltraRacing**: https://discord.gg/txZNjg4hAK (Accepts B1, B2, Modified TVE/non TVE vehicle, Diesel vehicles.)\n\n"
                "**COMPANY REGISTRATION INCIDENT REPORT CLOSED**"
            ),
            inline=False
        )
        
        # Create view with button
        view = IncidentReportView(self.bot, self.config)
        
        # Get the target channel
        target_channel_id = int(self.config['channels']['embed_channel'])
        target_channel = interaction.guild.get_channel(target_channel_id)
        
        if not target_channel:
            await interaction.response.send_message(
                f"❌ Could not find channel with ID: {target_channel_id}",
                ephemeral=True
            )
            return
        
        # Check if we just posted (prevent double execution)
        import time
        current_time = time.time()
        if target_channel_id in self.last_post_time:
            if current_time - self.last_post_time[target_channel_id] < 5:  # Within 5 seconds
                await interaction.response.send_message(
                    "⚠️ An embed was just posted. Please wait a moment before posting again.",
                    ephemeral=True
                )
                return
        
        # Respond to user first
        await interaction.response.send_message(
            f"✅ Posting incident report embed in {target_channel.mention}",
            ephemeral=True
        )
        
        # Delete ALL old incident report embeds from the bot
        try:
            messages_to_delete = []
            async for message in target_channel.history(limit=100):
                if message.author == self.bot.user and message.embeds:
                    for embed_msg in message.embeds:
                        if embed_msg.title and "incident report" in embed_msg.title.lower():
                            messages_to_delete.append(message)
                            break
            
            for msg in messages_to_delete:
                try:
                    await msg.delete()
                except:
                    pass
        except Exception as e:
            print(f"Error deleting old messages: {e}")
        
        # Update last post time
        self.last_post_time[target_channel_id] = current_time
        
        # Send embed to target channel
        await target_channel.send(embed=embed, view=view)


class IncidentReportView(discord.ui.View):
    """View containing the File Incident Report button"""
    
    def __init__(self, bot, config):
        super().__init__(timeout=None)  # Persistent view
        self.bot = bot
        self.config = config
    
    @discord.ui.button(
        label="File an incident report",
        style=discord.ButtonStyle.danger,
        custom_id="file_incident_report",
        emoji="📋"
    )
    async def file_report_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Handle file report button click"""
        
        # Check if user has the required role
        allowed_role_id = int(self.config['roles']['button_user'])
        if not any(role.id == allowed_role_id for role in interaction.user.roles):
            await interaction.response.send_message(
                "❌ You don't have permission to file an incident report.",
                ephemeral=True
            )
            return
        
        # Show vehicle info modal
        modal = VehicleInfoModal(self.bot, self.config)
        await interaction.response.send_modal(modal)


class VehicleInfoModal(discord.ui.Modal, title="Incident Report - Vehicle Information"):
    """Modal for collecting vehicle information"""
    
    def __init__(self, bot, config):
        super().__init__()
        self.bot = bot
        self.config = config
        
        # Add mechanic company selection as text input (will validate later)
        companies = ", ".join(config['mechanic_companies'])
        self.add_item(discord.ui.TextInput(
            label="Mechanic Company",
            placeholder=f"Choose from: {companies}",
            style=discord.TextStyle.short,
            required=True,
            max_length=100
        ))
        
        self.add_item(discord.ui.TextInput(
            label="Vehicle Plate",
            placeholder="Enter your vehicle plate number",
            style=discord.TextStyle.short,
            required=True,
            max_length=50
        ))
        
        self.add_item(discord.ui.TextInput(
            label="Vehicle Brand",
            placeholder="e.g., Toyota, Honda, Ferrari",
            style=discord.TextStyle.short,
            required=True,
            max_length=50
        ))
        
        self.add_item(discord.ui.TextInput(
            label="Vehicle Name",
            placeholder="e.g., Corolla, Civic, F40",
            style=discord.TextStyle.short,
            required=True,
            max_length=50
        ))
        
        # Add vehicle exempt selection as text input (will validate later)
        exempts = ", ".join(config['vehicle_exempts'])
        self.add_item(discord.ui.TextInput(
            label="Vehicle Exempt",
            placeholder=f"Choose from: {exempts}",
            style=discord.TextStyle.short,
            required=True,
            max_length=50
        ))
    
    async def on_submit(self, interaction: discord.Interaction):
        """Handle vehicle info form submission"""
        try:
            await interaction.response.defer(ephemeral=True)
            
            # Get form values
            mechanic_company = self.children[0].value.strip()
            vehicle_plate = self.children[1].value.strip()
            vehicle_brand = self.children[2].value.strip()
            vehicle_name = self.children[3].value.strip()
            vehicle_exempt = self.children[4].value.strip()
            
            # Validate mechanic company (partial match, case-insensitive, space-insensitive)
            normalized_input_company = mechanic_company.lower().replace(' ', '')
            matched_company = None
            
            # Try to find a company that contains the user input
            for company in self.config['mechanic_companies']:
                normalized_company = company.lower().replace(' ', '')
                if normalized_input_company in normalized_company:
                    matched_company = company
                    break
            
            if not matched_company:
                await interaction.followup.send(
                    f"❌ Invalid mechanic company. Please choose from:\n{', '.join(self.config['mechanic_companies'])}",
                    ephemeral=True
                )
                return
            
            # Use the properly formatted company name
            mechanic_company = matched_company
            
            # Validate vehicle exempt (handle both Roman numerals and Arabic numbers)
            normalized_input_exempt = vehicle_exempt.lower().replace(' ', '')
            matched_exempt = None
            
            # Convert number variants to proper format
            # Support: bve1/bve2/bve3, rive1/rive2, tve1/tve2
            exempt_mapping = {
                'bve1': 'bvei',
                'bve2': 'bveii',
                'bve3': 'bveiii',
                'rive1': 'rive',
                'rive2': 'rive',
                'rive3': 'rive',
                'tve1': 'tve',
                'tve2': 'tve',
                'tve3': 'tve',
            }
            
            # Use mapping if available, otherwise use as-is
            if normalized_input_exempt in exempt_mapping:
                normalized_input_exempt = exempt_mapping[normalized_input_exempt]
            
            # Try to find exact match in exempts
            for exempt in self.config['vehicle_exempts']:
                normalized_exempt = exempt.lower().replace(' ', '')
                if normalized_input_exempt == normalized_exempt:
                    matched_exempt = exempt
                    break
            
            if not matched_exempt:
                await interaction.followup.send(
                    f"❌ Invalid vehicle exempt. Please choose from:\n{', '.join(self.config['vehicle_exempts'])}\n"
                    f"You can also use shortcuts: bve1/bve2/bve3, rive1/rive2/rive3, tve1/tve2/tve3",
                    ephemeral=True
                )
                return
            
            # Use the properly formatted exempt name
            vehicle_exempt = matched_exempt
            
            # Store data and show accident details modal
            accident_modal = AccidentDetailsModal(
                self.bot,
                self.config,
                interaction.user,
                mechanic_company,
                vehicle_plate,
                vehicle_brand,
                vehicle_name,
                vehicle_exempt
            )
            
            await interaction.followup.send(
                "✅ Vehicle information saved! Please continue with accident details...",
                ephemeral=True
            )
            
            # Create a temporary message to attach the modal to
            temp_msg = await interaction.followup.send(
                "Click the button below to continue:",
                view=ContinueView(accident_modal),
                ephemeral=True
            )
            
        except Exception as e:
            print(f"Error in vehicle info modal: {e}")
            await interaction.followup.send(
                "❌ Bot Error Contact @manovtsu",
                ephemeral=True
            )


class ContinueView(discord.ui.View):
    """View with continue button to show next modal"""
    
    def __init__(self, next_modal):
        super().__init__(timeout=300)
        self.next_modal = next_modal
    
    @discord.ui.button(label="Continue to Accident Details", style=discord.ButtonStyle.primary, emoji="➡️")
    async def continue_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(self.next_modal)


class AccidentDetailsModal(discord.ui.Modal, title="Incident Report - Accident Details"):
    """Modal for collecting accident details"""
    
    def __init__(self, bot, config, user, mechanic_company, vehicle_plate, vehicle_brand, vehicle_name, vehicle_exempt):
        super().__init__()
        self.bot = bot
        self.config = config
        self.user = user
        self.mechanic_company = mechanic_company
        self.vehicle_plate = vehicle_plate
        self.vehicle_brand = vehicle_brand
        self.vehicle_name = vehicle_name
        self.vehicle_exempt = vehicle_exempt
        self.accident_details = None
        self.photo_url = None
        
        self.add_item(discord.ui.TextInput(
            label="Details of the accident",
            placeholder="Describe what happened in detail...",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=1000
        ))
    
    async def on_submit(self, interaction: discord.Interaction):
        """Handle accident details form submission"""
        try:
            await interaction.response.defer(ephemeral=True)
            
            # Get the accident details
            accident_details = self.children[0].value
            
            # Store in instance
            self.accident_details = accident_details
            
            # Create a PRIVATE thread for photo upload
            channel = interaction.channel
            thread = await channel.create_thread(
                name=f"Incident Photos - {interaction.user.name}",
                type=discord.ChannelType.private_thread,
                auto_archive_duration=60,
                invitable=False
            )
            
            # Add the user to the private thread
            await thread.add_user(interaction.user)
            
            # Send instructions in the thread
            await thread.send(
                f"{interaction.user.mention}\n\n"
                "📸 **Please upload your accident photo(s) here**\n\n"
                "• You can upload multiple photos\n"
                "• Accepted formats: PNG, JPG, JPEG, GIF, WEBP\n"
                "• Maximum 10MB per file\n"
                "• This is a private thread\n\n"
                "**When you're done uploading, click the button below to submit your report.**"
            )
            
            # Create submit button
            submit_view = PhotoSubmitView(self, thread)
            await thread.send("Ready to submit?", view=submit_view)
            
            await interaction.followup.send(
                f"✅ A thread has been created: {thread.mention}\n"
                "Please upload your photos there and click submit when done.",
                ephemeral=True
            )
            
        except Exception as e:
            print(f"Error in accident details modal: {e}")
            await interaction.followup.send(
                "❌ Bot Error Contact @manovtsu",
                ephemeral=True
            )
    
    async def submit_report(self, thread):
        """Submit the final report"""
        try:
            # Get submission channel
            submission_channel_id = int(self.config['channels']['submission_channel'])
            submission_channel = self.bot.get_channel(submission_channel_id)
            
            if not submission_channel:
                await thread.send(
                    f"❌ Could not find submission channel with ID: {submission_channel_id}"
                )
                return
            
            # Create report embed
            embed = discord.Embed(
                title="🚨 New Incident Report",
                color=discord.Color.orange(),
                timestamp=datetime.utcnow()
            )
            
            embed.add_field(name="👤 Reporter", value=self.user.mention, inline=True)
            embed.add_field(name="🔧 Mechanic Company", value=self.mechanic_company, inline=True)
            embed.add_field(name="📋 Vehicle Plate", value=self.vehicle_plate, inline=True)
            embed.add_field(name="🚗 Vehicle Brand", value=self.vehicle_brand, inline=True)
            embed.add_field(name="🏎️ Vehicle Name", value=self.vehicle_name, inline=True)
            embed.add_field(name="📄 Vehicle Exempt", value=self.vehicle_exempt, inline=True)
            embed.add_field(name="📝 Accident Details", value=self.accident_details, inline=False)
            
            if self.photo_url:
                embed.add_field(name="📸 Photo Evidence", value=self.photo_url, inline=False)
                # Try to set the first image as the embed image
                first_url = self.photo_url.split('\n')[0]
                try:
                    embed.set_image(url=first_url)
                except:
                    pass
            
            embed.set_footer(text=f"User ID: {self.user.id}")
            
            # Send to normal submission channel (for all companies including Ferrari)
            await submission_channel.send(embed=embed)
            
            # If Ferrari Variasi, ALSO send to Ferrari channel for approval workflow
            if self.mechanic_company == "Ferrari Variasi":
                # Create report data for Ferrari handler
                report_data = {
                    'user': self.user,
                    'vehicle_plate': self.vehicle_plate,
                    'vehicle_brand': self.vehicle_brand,
                    'vehicle_name': self.vehicle_name,
                    'vehicle_exempt': self.vehicle_exempt,
                    'accident_details': self.accident_details,
                    'photo_url': self.photo_url
                }
                
                # Send to Ferrari channel for approval
                await send_ferrari_report(self.bot, self.config, report_data)
                
                # Confirm in thread
                await thread.send(
                    f"✅ {self.user.mention} Your incident report has been submitted!\n"
                )
            
        except Exception as e:
            print(f"Error submitting report: {e}")
            await thread.send(
                "❌ Bot Error Contact @manovtsu"
            )


class PhotoSubmitView(discord.ui.View):
    """View for submitting photos after upload"""
    
    def __init__(self, parent_modal, thread):
        super().__init__(timeout=600)  # 10 minute timeout
        self.parent = parent_modal
        self.thread = thread
    
    @discord.ui.button(label="Submit Report", style=discord.ButtonStyle.green, emoji="✅")
    async def submit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Submit the report with uploaded photos"""
        try:
            await interaction.response.defer()
            
            # Collect all photo attachments from the thread
            photo_urls = []
            async for message in self.thread.history(limit=50):
                if message.author.id == interaction.user.id:
                    for attachment in message.attachments:
                        if attachment.content_type and attachment.content_type.startswith('image/'):
                            photo_urls.append(attachment.url)
            
            if not photo_urls:
                await interaction.followup.send(
                    "❌ No photos found! Please upload at least one photo before submitting.",
                    ephemeral=True
                )
                return
            
            # Store photo URLs
            self.parent.photo_url = "\n".join(photo_urls)
            
            # Submit the report
            await self.parent.submit_report(self.thread)
            
            # Delete the thread after 5 seconds
            await asyncio.sleep(5)
            await self.thread.delete()
            
        except Exception as e:
            print(f"Error submitting photos: {e}")
            await interaction.followup.send(
                "❌ Bot Error Contact @manovtsu",
                ephemeral=True
            )
    
    @discord.ui.button(label="Cancel", style=discord.ButtonStyle.red, emoji="❌")
    async def cancel_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        """Cancel the report"""
        await interaction.response.send_message(
            "❌ Report cancelled. This thread will be deleted.",
            ephemeral=True
        )
        await asyncio.sleep(3)
        await self.thread.delete()


async def setup(bot):
    """Setup function for the cog"""
    await bot.add_cog(IncidentReport(bot))
