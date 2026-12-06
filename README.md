# SFD Mapmaking Documentation

In-game map editor Help from **Superfighters Deluxe**, extracted into Markdown.

## Source

- Game: `Superfighters Deluxe` (Steam)
- Decompiled with `ilspycmd` (`SFD.MapEditor.MapEditorHelp`, `SFD.MapEditor.SFDHelpDialog`) to locate the help backend.
- Help content lives in `Content/Data/Misc/Language/EditorHelp_default.xml` (`<EditorHelp>/<EditorEntries>/<Entry category="..." text="...">` with ordered `<Text>` / `<Picture>` items).
- `SFDHelpDialog.ShowEntry()` renders each `<Text>` as a label and each `<Picture>` either from `Content/Data/Misc/HelpImages/<name>` or from the game's tile/texture store (`Textures.TryGetTexture(name)`).
- This repo preserves each unique `Entry` (`category` attribute) as one Markdown file, with `<Text>` content verbatim and `<Picture>` converted to `![]()` image links. Two exact-duplicate entries in the XML (`Tiles.Triggers.DestroyTrigger`, `Tiles.Triggers.PlayerSpawnTrigger.PlayerProfileInfo`) are stored once.
- Images are copied under `docs/assets/images/` (only images actually referenced by `<Picture>` in the help — 16 files from `Content/Data/Misc/HelpImages/` plus every referenced editor/tile icon resolved under `Content/Data/Images/`, 81 PNGs total).

## Contents — 94 help sections

Path mirrors the in-game help `category` (dots → folders). Example: `General.Map.Layers` → `docs/General/Map/Layers.md`.

- [Controls](docs/General/Controls.md) — `General.Controls`
- [Layers](docs/General/Map/Layers.md) — `General.Map.Layers`
- [Limits (and bugs)](docs/General/Map/Limits.md) — `General.Map.Limits`
- [Map Types](docs/General/Map/MapTypes.md) — `General.Map.MapTypes`
- [PathNode](docs/General/Map/PathGrid/PathNode.md) — `General.Map.PathGrid.PathNode`
- [PathNodeConnection](docs/General/Map/PathGrid/PathNodeConnection.md) — `General.Map.PathGrid.PathNodeConnection`
- [PathZone](docs/General/Map/PathGrid/PathZone.md) — `General.Map.PathGrid.PathZone`
- [Path Grid](docs/General/Map/PathGrid.md) — `General.Map.PathGrid`
- [Placing Tiles](docs/General/Map/PlacingTiles.md) — `General.Map.PlacingTiles`
- [World Start Commands](docs/General/Map/Properties/World-Start-Commands.md) — `General.Map.Properties.World Start Commands`
- [Map Properties](docs/General/Map/Properties.md) — `General.Map.Properties`
- [Debugging](docs/General/Map/Scripting/Debugging.md) — `General.Map.Scripting.Debugging`
- [Scripting Events](docs/General/Map/Scripting/Events.md) — `General.Map.Scripting.Events`
- [Scripting Timers](docs/General/Map/Scripting/Timers.md) — `General.Map.Scripting.Timers`
- [Scripting](docs/General/Map/Scripting.md) — `General.Map.Scripting`
- [Map Thumbnail](docs/General/Map/Thumbnail.md) — `General.Map.Thumbail`
- [Map](docs/General/Map.md) — `General.Map`
- [Superfighters Deluxe Map Editor](docs/General.md) — `General`
- [Background Tiles](docs/Tiles/BackgroundTiles.md) — `Tiles.BackgroundTiles`
- [Coloring](docs/Tiles/Coloring.md) — `Tiles.Coloring`
- [Far Background Tiles](docs/Tiles/FarBackgroundTiles.md) — `Tiles.FarBackgroundTiles`
- [Foreground Tiles](docs/Tiles/ForegroundTiles.md) — `Tiles.ForegroundTiles`
- [AlterCollisionTile](docs/Tiles/Markers/AlterCollisionTile.md) — `Tiles.Markers.AlterCollisionTile`
- [BgText](docs/Tiles/Markers/BgText.md) — `Tiles.Markers.BgText`
- [ConvertTileType](docs/Tiles/Markers/ConvertTileType.md) — `Tiles.Markers.ConvertTileType`
- [ConveyorBeltValueTrigger](docs/Tiles/Markers/ConveyorBeltValueTrigger.md) — `Tiles.Markers.ConveyorBeltValueTrigger`
- [DestroyTargets](docs/Tiles/Markers/DestroyTargets.md) — `Tiles.Markers.DestroyTargets`
- [DistanceJoint](docs/Tiles/Markers/DistanceJoint.md) — `Tiles.Markers.DistanceJoint`
- [EditorText](docs/Tiles/Markers/EditorText.md) — `Tiles.Markers.EditorText`
- [ElevatorAttachmentJoint](docs/Tiles/Markers/ElevatorAttachmentJoint.md) — `Tiles.Markers.ElevatorAttachmentJoint`
- [ElevatorAttachmentJointValueTrigger](docs/Tiles/Markers/ElevatorAttachmentJointValueTrigger.md) — `Tiles.Markers.ElevatorAttachmentJointValueTrigger`
- [ElevatorPathJoint](docs/Tiles/Markers/ElevatorPathJoint.md) — `Tiles.Markers.ElevatorPathJoint`
- [GibZone](docs/Tiles/Markers/GibZone.md) — `Tiles.Markers.GibZone`
- [GroupMarker](docs/Tiles/Markers/GroupMarker.md) — `Tiles.Markers.GroupMarker`
- [PullJoint](docs/Tiles/Markers/PullJoint.md) — `Tiles.Markers.PullJoint`
- [PulleyEndJoint](docs/Tiles/Markers/PulleyEndJoint.md) — `Tiles.Markers.PulleyEndJoint`
- [PulleyJoint](docs/Tiles/Markers/PulleyJoint.md) — `Tiles.Markers.PulleyJoint`
- [RailAttachmentJoint](docs/Tiles/Markers/RailAttachmentJoint.md) — `Tiles.Markers.RailAttachmentJoint`
- [RailAttachmentJointValueTrigger](docs/Tiles/Markers/RailAttachmentJointValueTrigger.md) — `Tiles.Markers.RailAttachmentJointValueTrigger`
- [RailJoint](docs/Tiles/Markers/RailJoint.md) — `Tiles.Markers.RailJoint`
- [RevoluteJoint](docs/Tiles/Markers/RevoluteJoint.md) — `Tiles.Markers.RevoluteJoint`
- [RevoluteJointValueTrigger](docs/Tiles/Markers/RevoluteJointValueTrigger.md) — `Tiles.Markers.RevoluteJointValueTrigger`
- [SoundArea](docs/Tiles/Markers/SoundArea.md) — `Tiles.Markers.SoundArea`
- [SpawnPlayer](docs/Tiles/Markers/SpawnPlayer.md) — `Tiles.Markers.SpawnPlayer`
- [SpawnTarget](docs/Tiles/Markers/SpawnTarget.md) — `Tiles.Markers.SpawnTarget`
- [SpawnUnknown](docs/Tiles/Markers/SpawnUnknown.md) — `Tiles.Markers.SpawnUnknown`
- [SpawnWeapon](docs/Tiles/Markers/SpawnWeapon.md) — `Tiles.Markers.SpawnWeapon`
- [SpawnWeaponArea](docs/Tiles/Markers/SpawnWeaponArea.md) — `Tiles.Markers.SpawnWeaponArea`
- [SpawnWeaponAreaCeiling](docs/Tiles/Markers/SpawnWeaponAreaCeiling.md) — `Tiles.Markers.SpawnWeaponAreaCeiling`
- [TargetObjectJoint](docs/Tiles/Markers/TargetObjectJoint.md) — `Tiles.Markers.TargetObjectJoint`
- [Text](docs/Tiles/Markers/Text.md) — `Tiles.Markers.Text`
- [WeldJoint](docs/Tiles/Markers/WeldJoint.md) — `Tiles.Markers.WeldJoint`
- [Markers and Joints](docs/Tiles/Markers.md) — `Tiles.Markers`
- [Supply Crate](docs/Tiles/MiscTiles/SupplyCrate00.md) — `Tiles.MiscTiles.SupplyCrate00`
- [Other Tiles](docs/Tiles/MiscTiles.md) — `Tiles.MiscTiles`
- [Portals](docs/Tiles/SolidTiles/Portals.md) — `Tiles.SolidTiles.Portals`
- [Solid Tiles](docs/Tiles/SolidTiles.md) — `Tiles.SolidTiles`
- [ActivateTrigger](docs/Tiles/Triggers/ActivateTrigger.md) — `Tiles.Triggers.ActivateTrigger`
- [AlternatingTrigger](docs/Tiles/Triggers/AlternatingTrigger.md) — `Tiles.Triggers.AlternatingTrigger`
- [AreaTrigger](docs/Tiles/Triggers/AreaTrigger.md) — `Tiles.Triggers.AreaTrigger`
- [Buttons (ButtonTrigger)](docs/Tiles/Triggers/Button00.md) — `Tiles.Triggers.Button00`
- [CameraAreaTrigger](docs/Tiles/Triggers/CameraAreaTrigger.md) — `Tiles.Triggers.CameraAreaTrigger`
- [ChangeBodyTypeTrigger](docs/Tiles/Triggers/ChangeBodyTypeTrigger.md) — `Tiles.Triggers.ChangeBodyTypeTrigger`
- [CheckAliveTrigger](docs/Tiles/Triggers/CheckAliveTrigger.md) — `Tiles.Triggers.CheckAliveTrigger`
- [DestroyTrigger](docs/Tiles/Triggers/DestroyTrigger.md) — `Tiles.Triggers.DestroyTrigger`
- [DialogueTrigger](docs/Tiles/Triggers/DialogueTrigger.md) — `Tiles.Triggers.DialogueTrigger`
- [DisableTrigger](docs/Tiles/Triggers/DisableTrigger.md) — `Tiles.Triggers.DisableTrigger`
- [DoOnceTrigger](docs/Tiles/Triggers/DoOnceTrigger.md) — `Tiles.Triggers.DoOnceTrigger`
- [EditorTestButton00 (ButtonTrigger)](docs/Tiles/Triggers/EditorTestButton00.md) — `Tiles.Triggers.EditorTestButton00`
- [EnableTrigger](docs/Tiles/Triggers/EnableTrigger.md) — `Tiles.Triggers.EnableTrigger`
- [ExplosionTrigger](docs/Tiles/Triggers/ExplosionTrigger.md) — `Tiles.Triggers.ExplosionTrigger`
- [Lever00 (ButtonTrigger)](docs/Tiles/Triggers/Lever00.md) — `Tiles.Triggers.Lever00`
- [MusicTrigger](docs/Tiles/Triggers/MusicTrigger.md) — `Tiles.Triggers.MusicTrigger`
- [OnDestroyedTrigger](docs/Tiles/Triggers/OnDestroyedTrigger.md) — `Tiles.Triggers.OnDestroyedTrigger`
- [OnPlayerDeathTrigger](docs/Tiles/Triggers/OnPlayerDeathTrigger.md) — `Tiles.Triggers.OnPlayerDeathTrigger`
- [OnUpdateTrigger](docs/Tiles/Triggers/OnUpdateTrigger.md) — `Tiles.Triggers.OnUpdateTrigger`
- [PlayerCommandClearTrigger](docs/Tiles/Triggers/PlayerCommandClearTrigger.md) — `Tiles.Triggers.PlayerCommandClearTrigger`
- [PlayerCommandTrigger](docs/Tiles/Triggers/PlayerCommandTrigger.md) — `Tiles.Triggers.PlayerCommandTrigger`
- [PlayerProfileInfo](docs/Tiles/Triggers/PlayerSpawnTrigger/PlayerProfileInfo.md) — `Tiles.Triggers.PlayerSpawnTrigger.PlayerProfileInfo`
- [PlayerSpawnTrigger](docs/Tiles/Triggers/PlayerSpawnTrigger.md) — `Tiles.Triggers.PlayerSpawnTrigger`
- [PopupMessageTrigger](docs/Tiles/Triggers/PopupMessageTrigger.md) — `Tiles.Triggers.PopupMessageTrigger`
- [RandomTrigger](docs/Tiles/Triggers/RandomTrigger.md) — `Tiles.Triggers.RandomTrigger`
- [RemoveAreaTrigger](docs/Tiles/Triggers/RemoveAreaTrigger.md) — `Tiles.Triggers.RemoveAreaTrigger`
- [ScriptTrigger](docs/Tiles/Triggers/ScriptTrigger.md) — `Tiles.Triggers.ScriptTrigger`
- [SetFrameTrigger](docs/Tiles/Triggers/SetFrameTrigger.md) — `Tiles.Triggers.SetFrameTrigger`
- [SetStickyFeetTrigger](docs/Tiles/Triggers/SetStickyFeetTrigger.md) — `Tiles.Triggers.SetStickyFeetTrigger`
- [SpawnFireCircleTrigger](docs/Tiles/Triggers/SpawnFireCircleTrigger.md) — `Tiles.Triggers.SpawnFireCircleTrigger`
- [SpawnFireNodeTrigger](docs/Tiles/Triggers/SpawnFireNodeTrigger.md) — `Tiles.Triggers.SpawnFireNodeTrigger`
- [SpawnItemTrigger](docs/Tiles/Triggers/SpawnItemTrigger.md) — `Tiles.Triggers.SpawnItemTrigger`
- [SpawnObjectTrigger](docs/Tiles/Triggers/SpawnObjectTrigger.md) — `Tiles.Triggers.SpawnObjectTrigger`
- [StartupTrigger](docs/Tiles/Triggers/StartupTrigger.md) — `Tiles.Triggers.StartupTrigger`
- [TimerTrigger](docs/Tiles/Triggers/TimerTrigger.md) — `Tiles.Triggers.TimerTrigger`
- [Triggers](docs/Tiles/Triggers.md) — `Tiles.Triggers`
- [Tiles](docs/Tiles.md) — `Tiles`

## Assets

- `docs/assets/images/` — 81 PNGs, only what the help uses: 16 files from `Content/Data/Misc/HelpImages/` referenced by `<Picture>` plus every referenced tile/editor icon (e.g. `DistanceJoint2X.png` ← `Content/Data/Images/Editor/Joints/DistanceJoint2X.png`, `PortalD.png` ← `Content/Data/Images/Tiles/Solid/Active/PortalD.png`).
- Markdown image links are relative (e.g. `![DistanceJoint2X](../../assets/images/DistanceJoint2X.png)`).

## Docs site (MkDocs Material)

- `mkdocs.yml` — default Material setup with light/dark palette toggle (`prefers-color-scheme`), `docs/` as `docs_dir`.
- `docs/index.md` is the site landing page; `README.md` stays the GitHub landing page.
- File names are cleaned for URLs (`World-Start-Commands.md`, `Thumbnail.md`); the original in-game `category` is always kept in frontmatter and in the page body.
- `just serve` previews locally, `just build` runs the strict build, `just verify` checks image links.
- `.github/workflows/deploy-docs.yml` builds on every push/PR and deploys to GitHub Pages (artifact) only from `master`. Enable it under repo Settings → Pages → Source: **GitHub Actions**.

## Extraction

```sh
GAME_DIR="/home/hazard/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common/Superfighters Deluxe"
ilspycmd -t "SFD.MapEditor.MapEditorHelp" "$GAME_DIR/Superfighters Deluxe.dll"
ilspycmd -t "SFD.MapEditor.SFDHelpDialog" "$GAME_DIR/Superfighters Deluxe.dll"
# → help source: Content/Data/Misc/Language/EditorHelp_default.xml
# → images: Content/Data/Misc/HelpImages/ + Content/Data/Images/ (resolved by <Picture> name)
```

Conversion kept `<Text>` verbatim (whitespace trimmed at the edges only); only Markdown headers/frontmatter and image syntax were added.
