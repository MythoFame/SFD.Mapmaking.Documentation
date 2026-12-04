---
title: "DialogueTrigger"
category: "Tiles.Triggers.DialogueTrigger"
source: "EditorHelp_default.xml (Tiles.Triggers.DialogueTrigger)"
---

# DialogueTrigger

*Help category:* `Tiles.Triggers.DialogueTrigger`

DialogueTrigger:
Display a dialogue box when triggered.
	  
Properties:
- Text: Text to be displayed. Text that's too long will be cut.
- Display Duration: Total time (in milliseconds) the dialog box will be visible. 0=infinite duration. -1=time based on text.
- Event Duration: Total time (in milliseconds) before this trigger activates targeted triggers. 0=disabled. -1=Based on Display Duration.
- Dialogue target: The dialogue box will be displayed above this target. If targeted on a SpawnPlayer or PlayerSpawnTrigger it will be displayed over the actual spawned player from that marker.

Basic Trigger Properties:
- Activate On Startup: Controls if the trigger should be activated on startup. Default false.
- Activate Triggers: Activate selected triggers after this trigger has been activated.
- Script Method: Name of the script method to run when this trigger is activated.
- Trigger Enabled: If the trigger is enabled.

Script Method: "MyMethod"
public void MyMethod(TriggerArgs args) { }
- args.Caller: The calling ChangeBodyTypeTrigger of type IObjectTrigger.
- args.Sender: The activating trigger of type IObjectTrigger. Can be null.
- args.Handled: Flag indicating if code has handled the event completely and if any chained events should be stopped.

![PlayerSpawnTrigger](../../../assets/images/PlayerSpawnTrigger.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Triggers.DialogueTrigger"` (text="DialogueTrigger"). Content extracted verbatim; formatting adapted to Markdown.*
