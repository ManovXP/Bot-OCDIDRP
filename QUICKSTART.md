# Quick Start Guide - Incident Report System

## First Time Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure your bot token:**
   - Copy `.env.example` to `.env`
   - Add your Discord bot token

3. **Enable Required Intents:**
   Go to Discord Developer Portal > Your App > Bot:
   - ✅ Presence Intent
   - ✅ Server Members Intent  
   - ✅ Message Content Intent

4. **Bot Permissions Required:**
   When inviting the bot, ensure these permissions:
   - Send Messages
   - Embed Links
   - Use Slash Commands
   - Manage Messages (optional, for cleanup)

5. **Run the bot:**
   ```bash
   python bot.py
   ```

## Using the Incident Report System

### Step 1: Post the Incident Report Embed
1. Make sure you have the role with ID `1452285764384587891`
2. Type `/incidentreport` in any channel
3. The bot will post the embed in channel ID `1470451339287986388`

### Step 2: Users File Reports
1. Users with role ID `1470942285750599895` can click "File an incident report"
2. They fill out the form in two steps:
   - **Step 1:** Vehicle information
   - **Step 2:** Accident details and photo URL
3. Reports are sent to channel ID `1447778986439610408`

## Customizing the System

### Edit Mechanic Companies or Vehicle Exempts
Open `config/incident_config.json` and modify the lists:

```json
"mechanic_companies": [
  "Tokoma Astra",
  "Ferrari Variasi",
  "Your New Company"  // Add new companies here
],
"vehicle_exempts": [
  "BVE III",
  "BVE II",
  "Your New Exempt"  // Add new exempts here
]
```

**Remember:** Restart the bot after editing!

### Change Channel or Role IDs
Edit the IDs in `config/incident_config.json`:

```json
"channels": {
  "incident_announcement": "YOUR_CHANNEL_ID",
  "incident_submissions": "YOUR_CHANNEL_ID"
},
"roles": {
  "command_access": "YOUR_ROLE_ID",
  "button_access": "YOUR_ROLE_ID"
}
```

## How Users Submit Reports

1. Click "File an incident report" button
2. Fill out **Form 1** (Vehicle Info):
   - Mechanic Company (must match list)
   - Vehicle Plate
   - Vehicle Brand  
   - Vehicle Name
   - Vehicle Exempt (must match list)

3. Click "Continue - Add Details & Photo"
4. Fill out **Form 2** (Accident Info):
   - Accident Details (what happened)
   - Photo URL (link to image)

5. Submit - report is sent to submissions channel!

## Image URL Instructions for Users

Since Discord doesn't allow file uploads in forms, users need to provide image URLs:

**Option 1 - Upload to Discord First:**
1. Upload image to any Discord channel
2. Right-click the image > "Copy Link"
3. Paste the link in the form

**Option 2 - Use Imgur:**
1. Go to imgur.com
2. Upload image
3. Copy image URL
4. Paste in the form

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Slash command not showing | Wait a few minutes for Discord to sync, or restart bot |
| "You don't have permission" | Check user has the correct role ID |
| "Invalid mechanic company" | User must type EXACTLY as shown in config (case-sensitive) |
| Reports not appearing | Verify submission channel ID is correct |
| Button stops working after restart | This is normal - run `/incidentreport` again to create a new button |

## File Locations

- **Main logic:** `commands/incident_report.py`
- **Configuration:** `config/incident_config.json`
- **Role checks:** `utils/checks.py`
- **Main bot:** `bot.py`

## Getting Help

If you need to debug:
1. Check console output for error messages
2. Verify all IDs in config are correct
3. Make sure bot has proper permissions in channels
4. Ensure required Discord intents are enabled

## Next Steps

You can now add more commands! The bot is structured with separate files so each feature is easy to find and modify.
