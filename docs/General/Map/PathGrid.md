---
title: "Path Grid"
category: "General.Map.PathGrid"
source: "EditorHelp_default.xml (General.Map.PathGrid)"
---

# Path Grid

*Help category:* `General.Map.PathGrid`

Path Grid:
  
For bots to be able to navigate a map the map must have a path grid.

The path grid is made up of path nodes connected to each other using path node connections. The path grid tell bots how to navigate a map.

You can look how the path grids work in the official maps to give you an idea how they work. Sometimes changing the position of one node can make bots navigate that specific area much better.

Design: 
- PathNodes should be placed about each 24 world units (3 squares using a 8x8 grid).
- PathNodes connected with a jump can be placed further apart but should not exceed the limitations for a player's jump capabilities.
- PathNodes and PathConnections must set their navigation type to match the layout of the map.
- Keep the navigation design simple. Bots won't be able to perform tricky moves or precise jumps.
- If two PathNodes are too far between bots might get stuck between two nodes as they can't figure out where they are standing.
- Avoid changing the path grid too often or too fast. Bots remember their chosen path for some time before re-evaluating it. If the path keeps changing the bots might not know what to do.
- Bots will not take paths they can't navigate, it may be because it's blocked or faulty designed.
- Don't overlap PathNodes as bots will only analyze the first PathNode they find and it's abritary which one it is.

Shortcut Controls:
- Use Ctrl+Drag on a single PathNode to easily create a new PathNode with a default connection. This will speed up the process of creating a path grid.
- Use Ctrl+1-9 to change PathNode type or PathNodeConnection type quickly. Only works when all selected objects are of the same type (PathNodes or PathNodeConnections). This will speed up the process of creating a path grid.
- You can also Ctrl+Drag a single PathNode to another (existing) PathNode to create a connection between them.

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.PathGrid"` (text="Path Grid"). Content extracted verbatim; formatting adapted to Markdown.*
