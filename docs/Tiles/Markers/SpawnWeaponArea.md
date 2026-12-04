---
title: "SpawnWeaponArea"
category: "Tiles.Markers.SpawnWeaponArea"
source: "EditorHelp_default.xml (Tiles.Markers.SpawnWeaponArea)"
---

# SpawnWeaponArea

*Help category:* `Tiles.Markers.SpawnWeaponArea`

SpawnWeaponArea marker:

Specifies a target area where supply crates (SupplyCrate00) can spawn. The supply crates will spawn as high up as possible under the nearest static tile that the supply crate can collide with while still being able to land in the SpawnWeaponArea (but not outside the border area of your map).

Place the SpawnWeaponAreas slightly above the ground for best effect as the game's spawn manager will try to avoid spawning directly on top of players and other items already overlapping any SpawnWeaponAreas.

Note: You can rotate SpawnWeaponAreas in order to cover longer stairs and other slopes more efficient.
Note: You can make the SpawnWeaponArea dynamic and weld it to elevators or other dynamic objects.

![SpawnWeaponArea](../../../assets/images/SpawnWeaponArea.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers.SpawnWeaponArea"` (text="SpawnWeaponArea"). Content extracted verbatim; formatting adapted to Markdown.*
