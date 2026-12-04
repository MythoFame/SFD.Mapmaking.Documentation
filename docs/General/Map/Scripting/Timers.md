---
title: "Scripting Timers"
category: "General.Map.Scripting.Timers"
source: "EditorHelp_default.xml (General.Map.Scripting.Timers)"
---

# Scripting Timers

*Help category:* `General.Map.Scripting.Timers`

If you want to run some code after a specific amount of time has passed you can do it with the UpdateCallback event with a fire-and-forget style of code:
See Events.UpdateCallback detailed description in the Script API documentation for more details.

public void SomeFunction() {
    // ...
    float a = 1f;
    Events.UpdateCallback.Start((float e) => {
          if (a > 0f) {
             Game.WriteToConsole("Fire-and-forget style of code");
          }
       }, 10000, 1); // after 10 seconds, run code once
    // ...
}

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.Scripting.Timers"` (text="Scripting Timers"). Content extracted verbatim; formatting adapted to Markdown.*
