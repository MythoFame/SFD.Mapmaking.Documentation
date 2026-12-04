---
title: "PathZone"
category: "General.Map.PathGrid.PathZone"
source: "EditorHelp_default.xml (General.Map.PathGrid.PathZone)"
---

# PathZone

*Help category:* `General.Map.PathGrid.PathZone`

PathZone:

The path zone can block other nodes and connections and dynamically create nodes and connections. The path zone is used to define bigger objects that normally can't be pushed around or easily navigated around, like hanging crates.

Parameters:
- Follow Object: Point to an object that the path zone will attach to and follow.
- Remove With Owner: Removes the path zone with with the owner object if it is destroyed or removed.
- Disable Path Nodes: When enabled any overlapping path nodes (following another object) will be disabled. Nodes 16 world units below will also be disabled.
- Dynamic Surface: Will generate dynamic path nodes around the surface of the path zone.

Performance tip:
Only use path zones where needed.

![PathZone2XIcon](../../../../assets/images/PathZone2XIcon.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.PathGrid.PathZone"` (text="PathZone"). Content extracted verbatim; formatting adapted to Markdown.*
