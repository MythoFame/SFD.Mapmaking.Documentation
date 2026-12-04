---
title: "SetStickyFeetTrigger"
category: "Tiles.Triggers.SetStickyFeetTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.SetStickyFeetTrigger)"
---

# SetStickyFeetTrigger

*Help category:* `Tiles.Triggers.SetStickyFeetTrigger`

SetFrameTrigger:
Changes the sticky feet property on the targeted objects when activated. 
Sticky feet will make the player stick to the object when the object changes velocity suddenly.
This should be set on elevators or other things that the player can stand on.

Activate this trigger through a startup trigger to assign sticky feet on objects at startup of the map.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling SetFrameTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![SetStickyFeetTrigger2X](../../../assets/images/SetStickyFeetTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.SetStickyFeetTrigger"` (text="SetStickyFeetTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
