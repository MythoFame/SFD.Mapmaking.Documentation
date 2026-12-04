---
title: "SpawnFireCircleTrigger"
category: "Tiles.Triggers.SpawnFireCircleTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.SpawnFireCircleTrigger)"
---

# SpawnFireCircleTrigger

*Help category:* `Tiles.Triggers.SpawnFireCircleTrigger`

SpawnFireCircleTrigger:
Spawns fire in a circle when activated.

Properties:
- Fire node type. Type of fire node to spawn. Flamethrower ignite objects faster.
- Fire node speed. The speed for each fire node.
- Random fire node speed. Random speed for each fire node to make the fire more alive.
- Nodes to spawn. Total number of nodes to spawn in a circle.
- Ignite radius. Anything inside this radius that can burn will start to burn.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling SpawnItemTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![SpawnFireCircleTrigger2X](../../../assets/images/SpawnFireCircleTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.SpawnFireCircleTrigger"` (text="SpawnFireCircleTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
