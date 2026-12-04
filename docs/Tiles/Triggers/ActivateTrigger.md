---
title: "ActivateTrigger"
category: "Tiles.Triggers.ActivateTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.ActivateTrigger)"
---

# ActivateTrigger

*Help category:* `Tiles.Triggers.ActivateTrigger`

ActivateTrigger:

Properties:
- Highlight Object: Object to highlight when a player can activate the button trigger.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling ButtonTrigger of type IObjectTrigger.
- args.Sender: The player activating the button of type IPlayer or the activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![ActivateTrigger2X](../../../assets/images/ActivateTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.ActivateTrigger"` (text="ActivateTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
