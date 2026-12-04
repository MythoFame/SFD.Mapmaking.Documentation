---
title: "PlayerCommandClearTrigger"
category: "Tiles.Triggers.PlayerCommandClearTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.PlayerCommandClearTrigger)"
---

# PlayerCommandClearTrigger

*Help category:* `Tiles.Triggers.PlayerCommandClearTrigger`

PlayerCommandClearTrigger:
	  
Used to clear and reset all queued player commands.

Properties:
- Command source player - The player spawned from a PlayerSpawnTrigger or a SpawnPlayer.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling PlayerCommandClearTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![PlayerProfileInfo](../../../assets/images/PlayerProfileInfo.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.PlayerCommandClearTrigger"` (text="PlayerCommandClearTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
