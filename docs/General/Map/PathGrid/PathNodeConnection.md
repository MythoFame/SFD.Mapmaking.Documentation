---
title: "PathNodeConnection"
category: "General.Map.PathGrid.PathNodeConnection"
source: "EditorHelp_default.xml (General.Map.PathGrid.PathNodeConnection)"
---

# PathNodeConnection

*Help category:* `General.Map.PathGrid.PathNodeConnection`

PathNodeConnection:

The path node connection binds together path nodes. The connection can be of different types telling bots how to navigate between different path nodes.

Parameters:
- Connection Enabled: If this path connection is enabled.
- Path Node A: Source PathNode.
- Path Node B: Destination PathNode.
- Direction: Direction between PathNode A (source) and B (destination).
- Connection Type: Type of connection telling bots how the navigation works between nodes.
- Cost Multiplier: Range [0.0-999.0] Cost multiplier for how much this path cost to take. The normal cost for a connection is its distance. You can influence this distance by this modifier influencing bots which path to take (bots take the path with the least "cost").
- Enable With Activators: If this path connection can be enabled with activators (IObjectActivateTriggers). Bots will try to activate these if the connection isn't enabled.

![PathNodeConnection2X](../../../../assets/images/PathNodeConnection2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.PathGrid.PathNodeConnection"` (text="PathNodeConnection"). Content extracted verbatim; formatting adapted to Markdown.*
