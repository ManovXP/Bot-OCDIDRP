# Incident Report Configuration Guide

This file explains how to modify the incident report system.

## Configuration File Location
`config/incident_config.json`

## Editable Settings

### 1. Channel IDs
```json
"channels": {
  "incident_announcement": "1470451339287986388",  // Where the main embed is posted
  "incident_submissions": "1447778986439610408"    // Where reports are sent
}
```

### 2. Role IDs
```json
"roles": {
  "command_access": "1452285764384587891",  // Who can use /incidentreport command
  "button_access": "1470942285750599895"    // Who can click "File an incident report"
}
```

### 3. Mechanic Companies (Editable List)
```json
"mechanic_companies": [
  "Tokoma Astra",
  "Ferrari Variasi",
  "Signature Automotive",
  "Mestibis Motors",
  "TransUltraRacing"
]
```

**To add a company:** Add a new line with the company name in quotes, separated by commas.
**To remove a company:** Delete the entire line including the comma.

Example of adding "New Auto Shop":
```json
"mechanic_companies": [
  "Tokoma Astra",
  "Ferrari Variasi",
  "Signature Automotive",
  "Mestibis Motors",
  "TransUltraRacing",
  "New Auto Shop"
]
```

### 4. Vehicle Exempts (Editable List)
```json
"vehicle_exempts": [
  "BVE III",
  "BVE II",
  "BVE I",
  "RIVE",
  "TVE"
]
```

**To add an exempt:** Add a new line with the exempt name in quotes, separated by commas.
**To remove an exempt:** Delete the entire line including the comma.

## Important Notes

1. **JSON Format:** Make sure to keep valid JSON format (proper commas, quotes, and brackets)
2. **Restart Required:** After editing the config file, restart the bot for changes to take effect
3. **Case Sensitive:** The names are case-sensitive when users fill out the form
4. **No Trailing Commas:** Don't put a comma after the last item in a list

## Testing Your Changes

1. Edit the config file
2. Restart the bot
3. Test by filling out an incident report
4. Check that validation works with your new options

## Getting Channel/Role IDs

1. Enable Developer Mode in Discord (User Settings > Advanced > Developer Mode)
2. Right-click on a channel or role > "Copy ID"
3. Paste the ID into the config file (keep it in quotes)

## File Structure

```
commands/
  └── incident_report.py      # Main incident report logic
config/
  └── incident_config.json    # Configuration (EDIT THIS)
utils/
  └── checks.py               # Role permission checks
bot.py                        # Main bot file
```

## Troubleshooting

**Problem:** Changes not applied
- **Solution:** Restart the bot completely

**Problem:** "Invalid mechanic company" error
- **Solution:** Check spelling and case in the config file

**Problem:** Button doesn't work
- **Solution:** Verify role ID is correct in config and user has the role

**Problem:** Reports not showing up
- **Solution:** Check the submission channel ID is correct
