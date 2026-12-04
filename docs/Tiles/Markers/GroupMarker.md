---
title: "GroupMarker"
category: "Tiles.Markers.GroupMarker"
source: "EditorHelp_default.xml (Tiles.Markers.GroupMarker)"
---

# GroupMarker

*Help category:* `Tiles.Markers.GroupMarker`

GroupMarker:
GroupMarker is the trigger node for groups. Groups will spawn each time the trigger is activated.

Note: Objects inside a group will only spawn together with other objects in the map if the group activates (spawn) on startup. This enables all joints and triggers outside the group to interact with objects inside the group and vice versa. 

Note: If the group activates (spawn) when activated from other triggers during runtime, interaction between joints, triggers and objects can only happen inside the group.

Note: GroupMarkers can be dynamic and welded to other moving objects before spawning the group!

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default true.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling GroupMarker of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![GroupMarker2X](../../../assets/images/GroupMarker2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers.GroupMarker"` (text="GroupMarker"). Content extracted verbatim; formatting adapted to Markdown.*
