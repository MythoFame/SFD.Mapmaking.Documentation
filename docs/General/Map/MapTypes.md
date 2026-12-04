---
title: "Map Types"
category: "General.Map.MapTypes"
source: "EditorHelp_default.xml (General.Map.MapTypes)"
---

# Map Types

*Help category:* `General.Map.MapTypes`

Map Types:

There are five different main map types: Versus, Survival, Campaign, Custom and Challenge.

A versus map is a basic map with default victory conditions enabled where you need to defeat all other opponents to win.
As a map maker you should:
- Place at least 8 player spawn markers in your map.

A survival map is a map where the players will face increasingly difficult waves, facing off some opponents. The players have two retries (or extra lives) before the game is over.
As a map maker you should:
- Define max total players in the map's world properties  (official maps use 4).
- Handle the IGame.SurvivalWave property or use the CheckMapWaveTrigger to determine what to do in the current wave.
- Handle the survival score by increasing the Game.TotalScore property upon kills or progress.
- Call Game.SetGameOver() or activate a GameOverTrigger when the wave is over (any surviving players means the wave was completed).

A campaign map is a map that consist of multiple parts (or chapters) the players will play through.
As a map maker you should:
- Define max total players in the map's world properties (official maps use 4).
- Handle when the players should progress to any other part by calling IGame.SetCampaignMapPart or activate a SetMapPartTrigger.
- Handle when the campaign is completed by calling IGame.SetGameOver() or activate a GameOverTrigger.

A custom map has no rules. It's up to the map maker what rules apply. 
As a map maker you should:
- Handle when the map is over by calling IGame.SetGameOver() or activate a GameOverTrigger.

A challenge map is a map that can only be played offline. A challenge map can be played solo or local coop up to four players. A challenge map is only considered fully beaten if played alone (singleplayer).
As a map maker you should:
- Allow your challenge to be played for 1 to 4 players (local coop).
- A challenge will by default use versus rules and be completed by defeating all opponents. You can disable this by setting IGame.AutoVictoryConditionEnabled to false if you need custom rules.
- Handle when the challenge is over by setting IGame.ChallengeCompleted to true/false and calling IGame.SetGameOver() or activate a GameOverTrigger.
- Handle time limit on challenges by calling IGame.SetChallengeTimeLimit(seconds). The challenge will automatically fail when time reaches zero. Snippet code to paste in your script: "public void OnStartup() { Game.SetChallengeTimeLimit(60); }"

Testing:
All maps can be tested directly through the map editor. A few extra options exist:
- To test a specific campaign part simply select that part and test the map.
- To test a specific survival wave open the test options and type in the survival wave number in the bottom of the window and test the map.

---
*Source: Superfighters Deluxe `Content/Data/Misc/Language/EditorHelp_default.xml`, Entry `category="General.Map.MapTypes"` (text="Map Types"). Content extracted verbatim; formatting adapted to Markdown.*
