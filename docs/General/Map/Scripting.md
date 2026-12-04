---
title: "Scripting"
category: "General.Map.Scripting"
source: "EditorHelp_default.xml (General.Map.Scripting)"
---

# Scripting

*Help category:* `General.Map.Scripting`

Scripting:

OBS: Scripting is targeted for users who knows a bit of C#. If you don't know anything about programming or C# you can find many great tutorials for beginners on the internet and start writing your first lines of code quickly.

Scripting allows you to control the map in different ways by writing your own code. 
You can open the script window by pressing the Script-tab in the upper right corner of the map editor.

![ScriptButtonLocation.png](../../../assets/images/ScriptButtonLocation.png)

![ScriptEditor.png](../../../assets/images/ScriptEditor.png)

Pressing the help button in the Script Editor will open up the Superfighters Deluxe Script API. Here you can navigate the available API for SFD. 
By default a page to "GameScriptInterface Class Reference" will be opened. It's in this class all your code in the Script Editor will be compiled into. Here you can see you have access to one property called "Game" which gives you access to the SFD Script API and all its methods and properties.

The game will be able to call methods in your script through different triggers. Each trigger implements a method to run when a certain condition is fulfilled for the trigger. 
The most basic trigger is the StartupTrigger that calls a method of your choice when the map starts. If you tell a StartupTrigger to run Script Method "MyCustomMethod" you must have the following public method implemented in your script:
public void MyCustomMethod(TriggerArgs args) { /* Method body here */ }
If any trigger calls a method that's not in the script the script for the map will stop with a warning but the game will continue.

![ScriptEditorStartupExample.png](../../../assets/images/ScriptEditorStartupExample.png)

All methods called by triggers in your code must have the following signature:
public void MyMethod(TriggerArgs args) { /* Method body here */ }

TriggerArgs args
- args.Caller is the calling trigger (of type BaseObject). Cast it as required.
- args.Sender is the object that activated the trigger (of type BaseObject). Cast it as required. Can be null.
- args.Handled is a flag indicating if user has handled the event completely and if any chained events should be stopped.

Most triggers can also activate other triggers through the property 'Activate Triggers'. So you can set a StartupTrigger to activate a TimerTrigger that after 20 seconds activates a DestroyTrigger that destroys something in your map.
Note: Triggers don't have to call a custom method - you can leave it blank.
Note: Triggers don't have to activate other triggers - you can leave it blank.
If you in your script set args.Handled = true; in a custom method you tell the trigger calling your method that you have handled all events and that any following triggers to activate should be ignored.

Triggers is just a simple way to make things happen in your map based on certain input and conditions implemented by the different triggers. You will be able to do a lot more with custom scripts than with triggers alone.

Game functions:
The game will always call the following method "public void OnStartup() { }" during a map start (or script activates). No triggers required. This is run before triggers that activate on startup (and before OnStartup triggers).
The game will always call the following method "public void AfterStartup() { }" after a map start (or script activates). No triggers required. This is run after triggers that activate on startup (and after OnStartup triggers).
The game will always call the following method "public void OnUpdate(float ms) { }" each update. No triggers required.
The game will always call the following method "public void OnShutdown() { }" before a map restart (or script deactivates). Perform some cleanup here or store some final information to Game.Data if needed.

Note: See the official maps for some examples how to use scripting.
Note: The script window is a plain-text editor and does not provide any visual aid in your code.

Warning: Scripts that get stuck in an infinite loop will end the map within a few seconds.

Known limitations: Scripts that cause StackOverflowExceptions will terminate SFD completely as these kind of exceptions can't be handled.

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.Scripting"` (text="Scripting"). Content extracted verbatim; formatting adapted to Markdown.*
