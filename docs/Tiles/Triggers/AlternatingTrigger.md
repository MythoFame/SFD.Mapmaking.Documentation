---
title: "AlternatingTrigger"
category: "Tiles.Triggers.AlternatingTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.AlternatingTrigger)"
---

# AlternatingTrigger

*Help category:* `Tiles.Triggers.AlternatingTrigger`

AlternatingTrigger:
Activates triggers in order for each time the trigger is activated.

Properties:
- Alternating Triggers: Triggers to activate in order for each time this trigger is activated.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default true.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling AreaTrigger of type IObjectTrigger.
- args.Sender: The activating object of type BaseObject. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![AlternatingTrigger2X](../../../assets/images/AlternatingTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.AlternatingTrigger"` (text="AlternatingTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
