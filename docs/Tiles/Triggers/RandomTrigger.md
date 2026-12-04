---
title: "RandomTrigger"
category: "Tiles.Triggers.RandomTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.RandomTrigger)"
---

# RandomTrigger

*Help category:* `Tiles.Triggers.RandomTrigger`

RandomTrigger:
Activates one random trigger when activated.

Properties:
- Random Triggers: Randomizes one trigger to be activated.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling RandomTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![RandomTrigger2X](../../../assets/images/RandomTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.RandomTrigger"` (text="RandomTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
