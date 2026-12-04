---
title: "AreaTrigger"
category: "Tiles.Triggers.AreaTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.AreaTrigger)"
---

# AreaTrigger

*Help category:* `Tiles.Triggers.AreaTrigger`

AreaTrigger:
Listens for objects/players entering and leaving the area and activates targeted triggers and script on enter/leave.

Properties:
- Enabled Object Types: Object types to allow activation of the area trigger. No effect if 'Filter Objects' is set. 
- Filter Objects: Specific objects/players to allow activation of the trigger. This overrides 'Enabled Object Types'.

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

![AreaTrigger2X](../../../assets/images/AreaTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.AreaTrigger"` (text="AreaTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
