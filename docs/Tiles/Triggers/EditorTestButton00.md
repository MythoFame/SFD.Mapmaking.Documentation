---
title: "EditorTestButton00 (ButtonTrigger)"
category: "Tiles.Triggers.EditorTestButton00"
source: "EditorHelp_default.xml (Tiles.Triggers.EditorTestButton00)"
---

# EditorTestButton00 (ButtonTrigger)

*Help category:* `Tiles.Triggers.EditorTestButton00`

EditorTestButton00:
A test button only available when testing your map in the editor. If won't be visible or useable in real games.

Properties:
- Use count: Times the trigger can be activated. 0 for infinite times.
- Delay: Delay before the button can be activated again.
- Use type: Global or individual use. When set to individual the use count and cooldown is per player activating this trigger.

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

![Button00](../../../assets/images/Button00.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.EditorTestButton00"` (text="EditorTestButton00 (ButtonTrigger)"). Content extracted verbatim; formatting adapted to Markdown.*
