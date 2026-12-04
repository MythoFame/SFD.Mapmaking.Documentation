---
title: "CameraAreaTrigger"
category: "Tiles.Triggers.CameraAreaTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.CameraAreaTrigger)"
---

# CameraAreaTrigger

*Help category:* `Tiles.Triggers.CameraAreaTrigger`

CameraAreaTrigger:
Defines a camera area for the end users.
The white borders around the CameraAreaTrigger when selected in the editor shows the maximum possible area that can be visible depending on the end user's resolution.

Properties:
- Primary focus target: The primary focus target the camera will always cover as long as it's within the camera area. Defaults to the end user's own player.
- Secondary focus targets: The secondary focus targets the camera will try to cover as long as they can be within the screen and camera area. Defaults to other players.
- Info targets: The info targets to be visible when close enough to the primary target. Defaults to supply crates and other nearby important objects.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default true.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling CameraAreaTrigger of type IObjectTrigger.
- args.Sender: The activating object of type BaseObject. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![CameraAreaTrigger2X](../../../assets/images/CameraAreaTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.CameraAreaTrigger"` (text="CameraAreaTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
