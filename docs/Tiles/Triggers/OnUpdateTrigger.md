---
title: "OnUpdateTrigger"
category: "Tiles.Triggers.OnUpdateTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.OnUpdateTrigger)"
---

# OnUpdateTrigger

*Help category:* `Tiles.Triggers.OnUpdateTrigger`

OnUpdateTrigger:
Is activated each time the game is updated.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling OnUpdateTrigger of type IObjectTrigger.
- args.Sender: The removed/killed player of type IPlayer. Can be null if activated by other triggers.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![OnUpdateTrigger2X](../../../assets/images/OnUpdateTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.OnUpdateTrigger"` (text="OnUpdateTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
