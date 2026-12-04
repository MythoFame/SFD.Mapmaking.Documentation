---
title: "DoOnceTrigger"
category: "Tiles.Triggers.DoOnceTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.DoOnceTrigger)"
---

# DoOnceTrigger

*Help category:* `Tiles.Triggers.DoOnceTrigger`

DoOnceTrigger:	 
Can only be activated once.
	  
Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling DoOnceTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![DoOnceTrigger2X](../../../assets/images/DoOnceTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.DoOnceTrigger"` (text="DoOnceTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
