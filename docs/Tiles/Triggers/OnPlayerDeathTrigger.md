---
title: "OnPlayerDeathTrigger"
category: "Tiles.Triggers.OnPlayerDeathTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.OnPlayerDeathTrigger)"
---

# OnPlayerDeathTrigger

*Help category:* `Tiles.Triggers.OnPlayerDeathTrigger`

OnPlayerDeathTrigger:
Activated when a player is killed or removed.

Properties:
- Source command player: Optional player to filter on. If a player is selected only that player can cause this trigger to activate.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling OnPlayerDeathTrigger of type IObjectTrigger.
- args.Sender: The removed/killed player of type IPlayer or the activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![OnPlayerDeathTrigger2X](../../../assets/images/OnPlayerDeathTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.OnPlayerDeathTrigger"` (text="OnPlayerDeathTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
