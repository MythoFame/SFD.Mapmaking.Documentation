---
title: "RevoluteJoint"
category: "Tiles.Markers.RevoluteJoint"
source: "EditorHelp_default.xml (Tiles.Markers.RevoluteJoint)"
---

# RevoluteJoint

*Help category:* `Tiles.Markers.RevoluteJoint`

RevoluteJoint:

This joint creates a rotation axis between two objects and the option to define limits and/or define a motor attach to it.

Properties:
- Target Object: First object to spin around the revolute joint.
- Target Object B: [Optional] Second object to spin around the revolute joint. Can be left blank.
- Enable Limit: If set to true the rotation will be limited by the upper/lower limits.
- Upper Limit: Upper limit in degrees if 'Enable Limit' is true.
- Lower Limit: Lower limit in degrees if 'Enable Limit' is true.
- Enable Motor: If set to true the revolute joint will rotate based on the motor speed and torque.
- Motor Speed: The speed the revolute joint should rotate with in radians per seconds.
- Max Motor Torque: Maximum motor torque to be used.

Note: By default the revolute joint will rotate around freely. Experiment with the limits and the motor values to get the result you want.
Note: Certain groups of objects may not rotate well. Rotation will be better if the revolute joint is exactly over one of the objects. If you weld together many objects consider to let the revolute joint connect to the heviest of the objects to ensure stability.
Note: Setting some values too high may cause the revolute joint to behave unexpected.

![RevoluteJoint2X](../../../assets/images/RevoluteJoint2X.png)

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="Tiles.Markers.RevoluteJoint"` (text="RevoluteJoint"). Content extracted verbatim; formatting adapted to Markdown.*
