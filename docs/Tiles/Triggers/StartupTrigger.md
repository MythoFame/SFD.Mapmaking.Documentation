---
title: "StartupTrigger"
category: "Tiles.Triggers.StartupTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.StartupTrigger)"
---

# StartupTrigger

*Help category:* `Tiles.Triggers.StartupTrigger`

StartupTrigger:
Is run during the start of the game.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default true.
- Activate After Startup: Controls if the trigger should be activated after startup. This will be run after all on startup triggers are run. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated (on startup or after startup).
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method TriggerArgs:Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling StartupTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

Note: The game will always try to call "public void OnStartup()" if it exist during the startup with our without StartupTriggers.
Note: The game will always try to call "public void AfterStartup()" if it exist after the startup with our without StartupTriggers.

![StartupTrigger2X](../../../assets/images/StartupTrigger2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.StartupTrigger"` (text="StartupTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
