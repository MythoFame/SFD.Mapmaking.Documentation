---
title: "PathNode"
category: "General.Map.PathGrid.PathNode"
source: "EditorHelp_default.xml (General.Map.PathGrid.PathNode)"
---

# PathNode

*Help category:* `General.Map.PathGrid.PathNode`

PathNode:

The path node together with path node connections are the primary building blocks to create a path grid. The path node can be of several different types telling bots how it can navigate at a certain path node.

Parameters:
- Node Enabled: If this path node is enabled.
- Node Type: Type of node telling bots how the navigation works at the specific node.
- Follow Object: Point to an object that the path node will attach to and follow.
- Remove With Owner: Removes the path node with with the owner object if it is destroyed or removed.
- Choke Point: Used by (ceratin) bots to determine flanking routes when working in the same team.
- Dynamic Connections: Dynamic connections scan the nearby area after suitable connections to setup. Useful for dynamic objects that can move around after spawning.
- Elevator Node: If this path node should be considered as an elevator that's going back and forth that bots might have to wait for before being able to navigate.

![PathNode2X](../../../../assets/images/PathNode2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.PathGrid.PathNode"` (text="PathNode"). Content extracted verbatim; formatting adapted to Markdown.*
