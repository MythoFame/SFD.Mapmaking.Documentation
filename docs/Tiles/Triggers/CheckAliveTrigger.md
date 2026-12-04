---
title: "CheckAliveTrigger"
category: "Tiles.Triggers.CheckAliveTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.CheckAliveTrigger)"
---

# CheckAliveTrigger

*Help category:* `Tiles.Triggers.CheckAliveTrigger`

CheckAliveTrigger:
Checks if targeted objects/players are alive or not and activate triggers based on condition.

Properties:
- Main Target Objects: Target objects/players to check when activated.
- Check alive type: Check alive condition type among targets.
- Activate triggers on true: Triggers to activate if condition is true.
- Activate triggers on false: Triggers to activate if condition is false.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default true.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling CheckAlive of type IObjectTrigger.
- args.Sender: The activating object of type BaseObject. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![CheckAliveTrigger2X](../../../assets/images/CheckAliveTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.CheckAliveTrigger"` (text="CheckAliveTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
