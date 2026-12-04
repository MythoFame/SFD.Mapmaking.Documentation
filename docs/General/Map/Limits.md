---
title: "Limits (and bugs)"
category: "General.Map.Limits"
source: "EditorHelp_default.xml (General.Map.Limits)"
---

# Limits (and bugs)

*Help category:* `General.Map.Limits`

- Unknown bugs can cause loss of data so remember to save frequently!        
        
--- Limits ---

- Superfighters Deluxe uses the box2D engine and all of its limitations.

- Use joints at your own risk! From the Box2D manual:

"Stacking heavy bodies on top of much lighter bodies is not stable. Stability degrades as the mass ratio passes 10:1.
Chains of bodies connected by joints may stretch if a lighter body is supporting a heavier body. For example, a wrecking ball connect to a chain of light weight bodies may not be stable. Stability degrades as the mass ratio passes 10:1."

- Avoid placing tiles so they overlap each other if they collide with the player. When the box2D solves overlapping it can cause weird behavior and the player's body might move too far when overlapping is solved.

- Avoid creating dynamic objects that move too fast. Fast moving objects online can look like they are teleporting. 

- If you need a dynamic tile to act as a static tile then convert it to a static tile (instead of welding it stuck).

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.Limits"` (text="Limits (and bugs)"). Content extracted verbatim; formatting adapted to Markdown.*
