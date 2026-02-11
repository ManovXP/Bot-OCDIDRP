# Ferrari Variasi Handler Documentation

## Overview
This module handles the special workflow for Ferrari Variasi incident reports with an approval system.

## Files
- **commands/ferrari_handler.py** - Ferrari-specific approval and repair workflow
- **config/incident_config.json** - Updated with Ferrari channels and roles

## How It Works

### 1. User Submits Incident Report
When a user selects **Ferrari Variasi** as their mechanic company and submits their incident report:

### 2. Ferrari Admin Review
- Report is sent to channel ID: `1338470200852484148`
- Role `1196818966216188007` (Ferrari Admin) is mentioned
- Embed shows full incident details with **Accept** and **Decline** buttons

### 3. Admin Actions

**If ACCEPT clicked:**
- Opens a form with 3 fields:
  - **Damaged Parts / Repair List** (long text field)
  - **Thread Link** (link to repair thread)
  - **Status** (Paid or No)
  
**If DECLINE clicked:**
- Marks report as declined
- Disables buttons
- No further action taken

### 4. Final Assignment
After admin fills out repair details:
- New embed sent to same channel (`1338470200852484148`)
- Role `1196818966203596878` (Ferrari Mechanic) is mentioned
- Contains original report + repair details
- Buttons on original message are disabled

## Configuration

### Channel IDs
```json
"ferrari_channel": "1338470200852484148"  // Where reports go for approval
```

### Role IDs
```json
"ferrari_admin": "1196818966216188007"     // Can accept/decline reports
"ferrari_mechanic": "1196818966203596878"  // Gets mentioned for repairs
```

## Flow Diagram

```
User Chooses Ferrari Variasi
           ↓
    Submits Report
           ↓
Ferrari Channel + Admin Mention
           ↓
    [Accept] [Decline]
           ↓
    (If Accepted)
           ↓
 Admin Fills Repair Form:
 - Damaged Parts
 - Thread Link  
 - Status (Paid/No)
           ↓
Ferrari Channel + Mechanic Mention
           ↓
    Mechanic Fixes
```

## Permissions Required

**Ferrari Admin Role** (`1196818966216188007`):
- Can click Accept/Decline buttons
- Can fill out repair details form

**Bot Permissions:**
- Send Messages in Ferrari channel
- Embed Links
- Mention Roles
- Manage Messages

## Testing Checklist

- [ ] User selects Ferrari Variasi
- [ ] Report appears in Ferrari channel
- [ ] Ferrari admin role is mentioned
- [ ] Only users with admin role can click buttons
- [ ] Accept button opens repair form
- [ ] Form has all 3 fields (Damaged Parts, Thread Link, Status)
- [ ] After submission, mechanic role is mentioned
- [ ] Final embed contains all details
- [ ] Original buttons are disabled after accept

## Debugging

If reports aren't showing up:
1. Check channel ID is correct in config
2. Verify bot has permissions in Ferrari channel
3. Check console output for error messages
4. Ensure role IDs are correct

If buttons don't work:
1. Verify user has Ferrari admin role
2. Check role ID matches config
3. Look for permission errors in console

If mentions don't work:
1. Check role IDs are correct
2. Verify bot can mention the roles
3. Ensure roles are mentionable or bot has permission

## Editing

To change Ferrari channel or roles, edit `config/incident_config.json`:

```json
{
  "channels": {
    "ferrari_channel": "YOUR_CHANNEL_ID"
  },
  "roles": {
    "ferrari_admin": "YOUR_ADMIN_ROLE_ID",
    "ferrari_mechanic": "YOUR_MECHANIC_ROLE_ID"
  }
}
```

Then restart the bot.

## Other Mechanic Companies

Reports for other companies (Tokoma Astra, Signature Automotive, etc.) still go to the regular submission channel (`1447778986439610408`) without approval workflow.

Only **Ferrari Variasi** has the special approval process.
