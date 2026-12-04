---
title: "SpawnTarget"
category: "Tiles.Markers.SpawnTarget"
source: "EditorHelp_default.xml (Tiles.Markers.SpawnTarget)"
---

# SpawnTarget

*Help category:* `Tiles.Markers.SpawnTarget`

SpawnTarget marker:

With this tile you can spawn a specific object over and over.

Properties:
- Target Object: Controls which object to spawn. By default a new object will spawn as soon as the selected object is destroyed.
- Spawn Type: Delayed will spawn a new object after the selected object is destroyed. Interval will spawn a new object as soon as the time has run out and then repeat itself.
- Time (ms): You can delay the spawn by setting a delay time. You can spawn objects in intervals by setting a interval time.

Note: When interval is selected the minimum valid time is 200 ms! You should be careful with many SpawnTargets on your map as it will create more objects to handle. The map may end up unplayable if used careless.

![SpawnTarget2X](../../../assets/images/SpawnTarget2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers.SpawnTarget"` (text="SpawnTarget"). Content extracted verbatim; formatting adapted to Markdown.*
