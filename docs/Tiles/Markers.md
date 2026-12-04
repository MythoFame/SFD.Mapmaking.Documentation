---
title: "Markers and Joints"
category: "Tiles.Markers"
source: "EditorHelp_default.xml (Tiles.Markers)"
---

# Markers and Joints

*Help category:* `Tiles.Markers`

Markers and Joints:

- Placing markers such as SpawnPlayer, SpawnWeaponArea and SpawnUnknown makes your map more dynamic for each round.
- With joints, you can link tiles and objects together in many ways.
- Certain joints allow you to set your own values to customize the joint. Experiment with the values and find a value that's suitable for your map. Setting certain values too high may result in instability and crash the map!
- Use joints at your own risk! Superfighters Deluxe uses the box2D engine (and all of its limitations). From the Box2D manual:
"Stacking heavy bodies on top of much lighter bodies is not stable. Stability degrades as the mass ratio passes 10:1.
Chains of bodies connected by joints may stretch if a lighter body is supporting a heavier body. For example, a wrecking ball connect to a chain of light weight bodies may not be stable. Stability degrades as the mass ratio passes 10:1."

Note: Using joints incorrect may result in strange simulation or crashes so test your map and make sure it works.

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers"` (text="Markers and Joints"). Content extracted verbatim; formatting adapted to Markdown.*
