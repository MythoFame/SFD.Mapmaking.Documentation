---
title: "PlayerSpawnTrigger"
category: "Tiles.Triggers.PlayerSpawnTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.PlayerSpawnTrigger)"
---

# PlayerSpawnTrigger

*Help category:* `Tiles.Triggers.PlayerSpawnTrigger`

PlayerSpawnTrigger:
Spawns a blank player when activated. The player instance is by default not controlled by any user or AI when spawned.
	  
Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(CreateTriggerArgs args) { }
- args.Caller: The calling PlayerSpawnTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.CreatedObject: The created object of type IPlayer. IPlayer createdPlayer = (IPlayer)args.CreatedObject;
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![PlayerSpawnTrigger](../../../assets/images/PlayerSpawnTrigger.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.PlayerSpawnTrigger"` (text="PlayerSpawnTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
