---
title: "ScriptTrigger"
category: "Tiles.Triggers.ScriptTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.ScriptTrigger)"
---

# ScriptTrigger

*Help category:* `Tiles.Triggers.ScriptTrigger`

ScriptTrigger:
Used to run a script when activated and activate other triggers.
	  
Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling ScriptTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![ScriptTrigger2X](../../../assets/images/ScriptTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.ScriptTrigger"` (text="ScriptTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
