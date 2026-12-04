---
title: "SpawnPlayer"
category: "Tiles.Markers.SpawnPlayer"
source: "EditorHelp_default.xml (Tiles.Markers.SpawnPlayer)"
---

# SpawnPlayer

*Help category:* `Tiles.Markers.SpawnPlayer`

SpawnPlayer marker:

Players will as default spawn in the center of the world. Placing SpawnPlayer markers force a player to spawn at a random SpawnPlayer marker.
SpawnPlayer markers will be reused if there are more players than SpawnPlayer-makers placed. So it's important to place at least 8 (or more) markers for diversity.

Properties:
- Spawn Order: Determines the spawn order for the players. Player 1 will spawn at a random SpawnPlayer marked with Spawn Order 1. Player 2 will spawn at a random SpawmPlayer marked with Spawn Order 2, etc... If no Spawn Order is defined it will default to a random SpawnPlayer in the world.
- Spawn Team: Initial team the player will have upon spawn in campaing mode. In other modes determines where teams can spawn. Team 1 will spawn at SpawnPlayer marked with Team 1, Team 2 at Team 2, etc...
- Profile Info: Profile info to apply to player. Not applicable in versus mode.

![SpawnPlayer](../../../assets/images/SpawnPlayer.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers.SpawnPlayer"` (text="SpawnPlayer"). Content extracted verbatim; formatting adapted to Markdown.*
