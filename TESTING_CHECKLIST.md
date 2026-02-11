# Testing Checklist for Incident Report System

Use this checklist to verify your bot is working correctly.

## Before Testing

- [ ] Installed dependencies: `pip install -r requirements.txt`
- [ ] Created `.env` file with your Discord token
- [ ] Enabled required intents in Discord Developer Portal:
  - [ ] Presence Intent
  - [ ] Server Members Intent
  - [ ] Message Content Intent
- [ ] Invited bot to your server with proper permissions
- [ ] Updated channel IDs in `config/incident_config.json` (if needed)
- [ ] Updated role IDs in `config/incident_config.json` (if needed)

## Start the Bot

- [ ] Run `python bot.py`
- [ ] Bot connects successfully (shows "has connected to Discord!")
- [ ] Cog loads successfully (shows "✅ Loaded incident_report cog")
- [ ] Slash commands sync (shows "✅ Synced X slash command(s)")
- [ ] No error messages appear

## Test Basic Commands

- [ ] `!ping` - Bot responds with latency
- [ ] `!info` - Bot shows information embed
- [ ] `!help` - Shows help menu

## Test Incident Report Command

### Step 1: Post the Embed
- [ ] User with role ID `1452285764384587891` can see `/incidentreport` command
- [ ] Command executes successfully
- [ ] Embed appears in channel ID `1470451339287986388`
- [ ] Embed shows correct text (English and Indonesian)
- [ ] Button "File an incident report" is visible

### Step 2: Permission Check
- [ ] Users WITHOUT role ID `1470942285750599895` cannot click button (get error)
- [ ] Users WITH role ID `1470942285750599895` can click button

### Step 3: Form Part 1 (Vehicle Info)
- [ ] Clicking button opens first modal
- [ ] Modal title: "Incident Report Form"
- [ ] Five fields appear:
  - [ ] Mechanic Company
  - [ ] Vehicle Plate
  - [ ] Vehicle Brand
  - [ ] Vehicle Name
  - [ ] Vehicle Exempt
- [ ] All fields are marked as required

### Step 4: Validation
- [ ] Entering invalid mechanic company shows error
- [ ] Entering valid mechanic company proceeds
- [ ] Entering invalid vehicle exempt shows error
- [ ] Entering valid vehicle exempt proceeds

Valid options (default config):
- **Companies**: Tokoma Astra, Ferrari Variasi, Signature Automotive, Mestibis Motors, TransUltraRacing
- **Exempts**: BVE III, BVE II, BVE I, RIVE, TVE

### Step 5: Form Part 2 (Accident Details)
- [ ] After valid submission, user gets "Continue" button
- [ ] Clicking "Continue - Add Details & Photo" opens second modal
- [ ] Modal title: "Accident Details"
- [ ] Two fields appear:
  - [ ] Details of the Accident (large text box)
  - [ ] Photo of the Accident (URL field)
- [ ] Both fields are required

### Step 6: Final Submission
- [ ] Submitting complete form shows success message
- [ ] Report appears in channel ID `1447778986439610408`
- [ ] Report embed contains all information:
  - [ ] Username (tagged/mentioned)
  - [ ] Mechanic Company
  - [ ] Vehicle Plate
  - [ ] Vehicle Brand
  - [ ] Vehicle Name
  - [ ] Vehicle Exempt
  - [ ] Accident Details
  - [ ] Photo URL
  - [ ] Image displays (if valid URL)
  - [ ] Timestamp
  - [ ] User ID in footer

## Test Configuration Changes

### Add a Mechanic Company
1. [ ] Edit `config/incident_config.json`
2. [ ] Add `"Test Company"` to `mechanic_companies` list
3. [ ] Restart bot
4. [ ] Fill out form with "Test Company" - should work
5. [ ] Try "Test company" (different case) - should fail

### Remove a Mechanic Company
1. [ ] Remove one company from config
2. [ ] Restart bot
3. [ ] Try to use removed company - should fail

### Add a Vehicle Exempt
1. [ ] Add `"TEST"` to `vehicle_exempts` list
2. [ ] Restart bot
3. [ ] Use "TEST" in form - should work

### Change Channel IDs
1. [ ] Change `incident_announcement` to different channel
2. [ ] Restart bot
3. [ ] Run `/incidentreport` - embed appears in new channel

## Common Issues & Solutions

| Issue | Check | Solution |
|-------|-------|----------|
| Slash command not visible | Wait time | Wait 5-10 minutes or try in different server |
| "Module not found" error | Installation | Run `pip install -r requirements.txt` |
| "Permission denied" | Role check | Verify user has correct role ID |
| "Invalid company" error | Spelling | Must match EXACTLY (case-sensitive) |
| Button doesn't work after restart | Button persistence | Create new button with `/incidentreport` |
| Image doesn't show | URL validation | Use direct image URLs (ending in .png, .jpg, etc.) |
| Reports not appearing | Channel ID | Verify channel ID in config is correct |
| Intents error | Developer portal | Enable all required intents |

## Debug Mode

To see detailed error messages:

1. Add this to `bot.py` in the `on_command_error` function:
```python
import traceback
traceback.print_exc()
```

2. Check console output when errors occur

## Need Help?

If something doesn't work:
1. Check console for error messages
2. Verify all IDs in `config/incident_config.json`
3. Ensure bot has permissions in target channels
4. Verify Discord Developer Portal settings
5. Try restarting the bot completely

## Success!

If all items are checked ✅, your incident report system is fully functional!

You can now:
- Customize the lists in the config
- Add more commands
- Modify the embed messages
- Extend functionality
