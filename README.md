# Reflection Begone

A plugin for **The Elder Scrolls IV: Oblivion Remastered** that takes the reflect damage, spell reflection and spell absorption away from atronachs, clannfears and liches.
Each of them gets a plain defence in its place, so they stay tough without turning your own hits and spells against you.

## Features
| Creatures | Before | After |
|---|---|---|
| Flame, Frost and Storm Atronachs | 15% Reflect Damage | 15 pts Shield |
| Clannfears | 20% Reflect Damage | 20% Resist Normal Weapons |
| Liches | 25% Resist Magic, 25% Spell Absorption, 25% Reflect Spell | 75% Resist Magic |
| Nether Liches | 25% Resist Magic, 25% Spell Absorption | 75% Resist Magic |

### Who is affected
The plugin changes the creature abilities themselves, not the creatures. Every creature that has one of these abilities changes with it, quest creatures and **your own summoned atronachs, Clannfear and Lich** included.
Flesh Atronachs from the Shivering Isles have their own abilities and are not changed.

## Installation
### Requirements
- None besides the game. This is not an OBSE plugin
- Not yet tested in game

### Setup
1) Copy `ReflectionBegone.esp` into `Oblivion Remastered\OblivionRemastered\Content\Dev\ObvData\Data\`
2) Add the line `ReflectionBegone.esp` to `Plugins.txt` in that folder, below `AltarESPMain.esp`

### Compatibility
- No incompatibilities known

## Build
### Requirements
- Python 3.9 or newer

### Building the plugin
1) `git clone https://github.com/Sokkero/OblivionReflectionBegone.git`
2) Run `python tools/make_esp.py` in the project root
3) The plugin is written to `release\OblivionRemastered\Content\Dev\ObvData\Data\ReflectionBegone.esp`

The records are copies of the versions in `AltarESPMain.esp`, with only their effects changed. The new effects are set at the top of `tools/make_esp.py`.

## Credits
Directly based on [**Reflect Begone**](https://www.nexusmods.com/oblivion/mods/51734) by gratuitousHair (2022), the same mod for the original The Elder Scrolls IV: Oblivion. That plugin does not work with the Remastered, so this one recreates it on top of the Remastered's data.

## Licence
GPL-3.0-or-later, see `LICENSE` and `NOTICE.md`.
