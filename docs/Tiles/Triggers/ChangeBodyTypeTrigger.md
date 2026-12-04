---
title: "ChangeBodyTypeTrigger"
category: "Tiles.Triggers.ChangeBodyTypeTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.ChangeBodyTypeTrigger)"
---

# ChangeBodyTypeTrigger

*Help category:* `Tiles.Triggers.ChangeBodyTypeTrigger`

ChangeBodyTypeTrigger:
Changes the body type of the targeted objects when activated.
	  
Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling ChangeBodyTypeTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![ChangeBodyTypeTrigger2X](../../../assets/images/ChangeBodyTypeTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.ChangeBodyTypeTrigger"` (text="ChangeBodyTypeTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
