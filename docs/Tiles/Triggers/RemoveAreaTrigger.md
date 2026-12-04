---
title: "RemoveAreaTrigger"
category: "Tiles.Triggers.RemoveAreaTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.RemoveAreaTrigger)"
---

# RemoveAreaTrigger

*Help category:* `Tiles.Triggers.RemoveAreaTrigger`

RemoveAreaTrigger:
Removes all objects and tiles overlapping the area. Good to unload parts of the map no longer in use.
Note: It will unload 100 tiles each 100 ms for network performance reasons. Don't assume that all objects are instantly removed as they will be removed over time in random order.
Note: Some tiles are excluded and will not be removed. CameraAreaTriggers, PlayerSpawnMarker, PlayerSpawnTrigger.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling RandomTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![RemoveAreaTrigger2X](../../../assets/images/RemoveAreaTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.RemoveAreaTrigger"` (text="RemoveAreaTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
