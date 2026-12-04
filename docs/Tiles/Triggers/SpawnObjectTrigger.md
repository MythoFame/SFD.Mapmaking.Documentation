---
title: "SpawnObjectTrigger"
category: "Tiles.Triggers.SpawnObjectTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.SpawnObjectTrigger)"
---

# SpawnObjectTrigger

*Help category:* `Tiles.Triggers.SpawnObjectTrigger`

SpawnObjectTrigger:
Spawns an object when activated.
	  
Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(CreateTriggerArgs args) { }
- args.Caller: The calling SpawnObjectTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.CreatedObject: The created object of type IObject. IObject createdObject = args.CreatedObject;
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![SpawnObjectTrigger2X](../../../assets/images/SpawnObjectTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.SpawnObjectTrigger"` (text="SpawnObjectTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
