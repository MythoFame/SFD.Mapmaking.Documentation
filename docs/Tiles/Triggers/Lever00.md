---
title: "Lever00 (ButtonTrigger)"
category: "Tiles.Triggers.Lever00"
source: "EditorHelp_default.xml (Tiles.Triggers.Lever00)"
---

# Lever00 (ButtonTrigger)

*Help category:* `Tiles.Triggers.Lever00`

Lever00:

Properties:
- Delay: Delay before the button can be activated again.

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

![Lever00](../../../assets/images/Lever00.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.Lever00"` (text="Lever00 (ButtonTrigger)"). Content extracted verbatim; formatting adapted to Markdown.*
