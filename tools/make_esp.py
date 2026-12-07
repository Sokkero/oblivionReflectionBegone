# SPDX-License-Identifier: GPL-3.0-or-later
# Writes release/OblivionRemastered/Content/Dev/ObvData/Data/ReflectionBegone.esp: overrides of four creature abilities,
# with their reflect / absorb effects swapped for plain defences.
#
# Each record is a copy of the version in AltarESPMain.esp (the Remastered's own plugin, which overrides Oblivion.esm),
# and only its effects are changed. FULL keeps the game's localization key, so the ability name stays translated.
# Every creature that has one of these abilities changes with it, summons included.
# Usage: python tools/make_esp.py

import pathlib
import struct

MASTERS = ["Oblivion.esm", "AltarESPMain.esp"]  # all overridden forms come from Oblivion.esm (index 0)

# effect code -> actor value the Remastered's plugin stores in EFIT
ACTOR_VALUE = {
    "SHLD": 43,  # Shield
    "RSDI": 63,  # Resist Disease
    "RSFR": 62,  # Resist Frost
    "RSMA": 64,  # Resist Magic
    "RSNW": 65,  # Resist Normal Weapons
    "RSPO": 67,  # Resist Poison
    "WAWA": 56,  # Water Walking
    "WKFI": 61,  # Weakness to Fire
}

LICH_EFFECTS = [  # was: Resist Magic 25, ..., Spell Absorption 25 and (AbLichResist only) Reflect Spell 25
    ("RSMA", 75),
    ("RSDI", 100),
    ("RSFR", 100),
    ("RSPO", 100),
    ("WAWA", 0),
    ("WKFI", 25),
]

# (form ID, editor ID, last SPIT field copied unchanged from the game, effects as (code, magnitude))
# The before/after table in README.md, nexusReadme.md and release/README.txt mirrors these values.
ABILITIES = [
    # Flame, Frost and Storm Atronachs. Was: Reflect Damage 15
    (0x02B547, "AbAtronach", 0x00410401, [("SHLD", 15), ("RSDI", 100), ("RSPO", 100)]),
    # Clannfears. Was: Reflect Damage 20
    (0x03C394, "AbClannfear", 0x00000001, [("RSNW", 20)]),
    # Liches
    (0x03C392, "AbLichResist", 0x5C65690B, LICH_EFFECTS),
    # Nether Liches: same ability without the Reflect Spell
    (0x007E4D, "AbLichNetherResist", 0x0000000B, LICH_EFFECTS),
]


def sub(tag: bytes, data: bytes) -> bytes:
    return tag + struct.pack("<H", len(data)) + data


def record(tag: bytes, form_id: int, data: bytes, flags: int = 0) -> bytes:
    # Oblivion record header: type, data size, flags, form ID, version control info
    return tag + struct.pack("<IIII", len(data), flags, form_id, 0) + data


def group(label: bytes, data: bytes) -> bytes:
    # top-level group: size includes its own 20-byte header, group type 0, stamp 0
    return b"GRUP" + struct.pack("<I", len(data) + 20) + label + struct.pack("<II", 0, 0) + data


def zstr(text: str) -> bytes:
    return text.encode("ascii") + b"\0"


def effect(code: str, magnitude: int) -> bytes:
    # EFIT: effect, magnitude, area, duration, range (0 = self), actor value
    efit = struct.pack("<4sIIIIi", code.encode(), magnitude, 0, 0, 0, ACTOR_VALUE[code])
    return sub(b"EFID", code.encode()) + sub(b"EFIT", efit)


def ability(form_id: int, editor_id: str, spit_flags: int, effects: list[tuple[str, int]]) -> bytes:
    return record(b"SPEL", form_id, b"".join([
        sub(b"EDID", zstr(editor_id)),
        sub(b"FULL", zstr(f"LOC_FN_{editor_id}")),
        sub(b"SPIT", struct.pack("<IIII", 4, 0, 0, spit_flags)),  # type 4 = ability, cost 0, level 0
        *(effect(code, magnitude) for code, magnitude in effects),
    ]))


spells = group(b"SPEL", b"".join(ability(*a) for a in ABILITIES))

header = record(b"TES4", 0, b"".join([
    sub(b"HEDR", struct.pack("<fII", 1.0, len(ABILITIES) + 1, 0x800)),  # version, records + groups, next object ID
    sub(b"CNAM", zstr("Sokkero")),
    sub(b"SNAM", zstr("Reflection Begone: atronachs, clannfears and liches no longer reflect or absorb.")),
    *(sub(b"MAST", zstr(m)) + sub(b"DATA", struct.pack("<Q", 0)) for m in MASTERS),
]))

out = pathlib.Path(__file__).resolve().parent.parent / "release" / "OblivionRemastered" / "Content" / "Dev" / "ObvData" / "Data" / "ReflectionBegone.esp"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(header + spells)
print(f"wrote {out} ({out.stat().st_size} bytes)")
