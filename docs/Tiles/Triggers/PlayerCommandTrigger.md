---
title: "PlayerCommandTrigger"
category: "Tiles.Triggers.PlayerCommandTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.PlayerCommandTrigger)"
---

# PlayerCommandTrigger

*Help category:* `Tiles.Triggers.PlayerCommandTrigger`

PlayerCommandTrigger:
	  
Used to create a small sequence of movements and actions for a specific player to create scripted scenes in known situations.
These commands are not intended to be used to create an AI. Incorrect use of these commands can get the player stuck in a command that's impossible to complete depending on the situation and commands performed. The PlayerCommandClearTrigger can clear and reset commands if needed.
PlayerCommands only works when there are no user or AI controlling the player.

Properties:
- Command source player - The player spawned from a PlayerSpawnTrigger or a SpawnPlayer.
- Command - The command to perform.
- Command target object - Some commands can target other objects or players. Select it here.
- Command face direction - Some commands can face a certain direction. Select it here.
- Command delay time - Delay time before triggering the next command.

Types of commands. There are a few different type of commands.
- Actions: Performs one time actions before being completed. Like Roll, Dive, Kick etc...
- Continous actions: Performs an action over time that can be done in parallel with other actions such as "Start MoveToDestination" or "Start Crouch". These commands are prefixed "Start".
- Stop action: Cancels a continous actions by calling corresponding stop command prefixed "Stop" such as "Stop Move" or "Stop Crouch". These commands are prefixed "Stop".
- Wait action: Waits for a certain action to complete before triggering such as "Wait on destination reached" or "Wait on land". These commands are prefixed "Wait on".

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling PlayerCommandTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![PlayerProfileInfo](../../../assets/images/PlayerProfileInfo.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.PlayerCommandTrigger"` (text="PlayerCommandTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
