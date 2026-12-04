---
title: "AlterCollisionTile"
category: "Tiles.Markers.AlterCollisionTile"
source: "EditorHelp_default.xml (Tiles.Markers.AlterCollisionTile)"
---

# AlterCollisionTile

*Help category:* `Tiles.Markers.AlterCollisionTile`

AlterCollisionTile is a marker that can change collision properties on selected target objects.

Properties:
- Target Objects: Selected objects to affect.
- Disable collision between objects: Determines if selected objects should ignore collision against each other.
- Disable projectile hit: Determines if selected objects should ignore projectile collision.
- Disable projectile hit: Determines if selected objects should ignore player melee damage.
- disable categoryBits: This alters categoryBits on the box2D body (and its fixtures) directly on marked target objects. Type FFFF to ignore everything on the map.
- disable maskBits: This alters maskBits on the box2D body (and its fixtures) directly on marked target objects. Type FFFF to ignore everything on the map.
- disable aboveBits: This alters aboveBits on the box2D body (and its fixtures) directly on marked target objects. aboveBits is something unique for SFD and makes debris mostly collide on top of objects but not underneath. Type FFFF to ignore everything on the map.

Note: Altering categoryBits and maskBits should only be used if you really know what you're doing and you have knowledge over the box2D engine and how it's used.
Note: If this marker is destroyed the properties will reset. Having multiple AlterCollisionTile targeting the same objects is not recommended.
Here's what might happen if you have two AlterCollisionTiles (A and B) to the same target (Q):
1: AlterCollisionTile A adds Q and stores old collision values for Q (full collision) and then modifies Q to disable all collisions (no collision).
2: AlterCollisionTile B adds Q and stores old collision values for Q (which now is "no collision" from step 1) and then modifies Q to disable all collisions (no collision).
3: Some time passes...
4: AlterCollisionTile A now removes Q from its targets and restores collision for Q (from current "no collision" to old stored values "full collision").
5: AlterCollisionTile B now removes Q from its targets and restores collision for Q (from current "full collision" (from step 4) to old stored values "no collision" (from step 2) as Q had that collision when Q was added to B).
You can't chain multiple AlterCollisonTiles. Instead only use 1 AlterCollisionTile on any given object at any given time.

![AlterCollisionTile2X](../../../assets/images/AlterCollisionTile2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers.AlterCollisionTile"` (text="AlterCollisionTile"). Content extracted verbatim; formatting adapted to Markdown.*
