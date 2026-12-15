#!/usr/bin/env python3
"""One reusable AI image formula: same face, style and light every render.

The formula is assembled from frozen lock blocks plus variable slots.
Locked text is pasted verbatim; only slots change between scenes.
Deterministic, standard library only, no network, no randomness.
"""

from pathlib import Path

# --- Frozen identity: short, concrete, checkable, always first. ---
FACE_LOCK = (
    "FACE Mara Venn,34,long-oval face,wide-set amber almond eyes,low "
    "straight brows,narrow straight nose,thin upper/full lower lip,"
    "olive skin,pores,cheek lines,dark centre-part hairline,"
    "crescent scar left jaw"
)

# --- Frozen look: medium, palette, texture and ground never drift. ---
STYLE_LOCK = "STYLE matte gouache,teal/ochre/cream,dry-brush grain,cream ground"

# --- Frozen light: direction, contrast and temperature pinned. ---
LIGHT_LOCK = (
    "LIGHT soft key 45° left,cool rim right,low contrast,4300K,"
    "catchlights upper-left"
)

LOCKS = (FACE_LOCK, STYLE_LOCK, LIGHT_LOCK)

# --- Variable slots: named, with defaults that keep the locks intact. ---
SLOTS = {
    "POSE": "3/4,chin level",
    "WARDROBE": "ochre coat",
    "CAMERA": "85mm eye-level",
    "SCENE": "studio",
}

TEMPLATE = (
    "{FACE_LOCK};{STYLE_LOCK};{LIGHT_LOCK};"
    "POSE={POSE} WARDROBE={WARDROBE} CAMERA={CAMERA} SCENE={SCENE};"
    "reference+seed fixed;"
    "negative:new face,filter,plastic skin,extra fingers"
)

# --- One character, three scenes: only slot values change. ---
SCENES = (
    "1)Mara Venn[FACE/STYLE/LIGHT LOCK] glancing back,teal raincoat,"
    "rainy market",
    "2)Mara Venn[FACE/STYLE/LIGHT LOCK] reading,cream knit,library",
    "3)Mara Venn[FACE/STYLE/LIGHT LOCK] arms folded,ochre coat,"
    "harbour dawn",
)

CHECKLIST = (
    "CHECK all PASS or change ONE slot: almond wide-set eyes? nose/lips "
    "same? scar+hairline? pores,not plastic? key left/rim right? no "
    "palette creep? grain,no noise? hands 5 fingers?"
)

HEADER = "SAME-FACE FORMULA:locks verbatim;slots only."

FOOTER = "REUSE swap FACE for new character;keep rest."


def build_formula() -> str:
    """Assemble the single reusable formula from its locked parts."""
    template = TEMPLATE.format(
        FACE_LOCK=FACE_LOCK,
        STYLE_LOCK=STYLE_LOCK,
        LIGHT_LOCK=LIGHT_LOCK,
        **SLOTS,
    )
    lines = [HEADER, template, "EXAMPLE:"]
    lines.extend(SCENES)
    lines.append(CHECKLIST)
    lines.append(FOOTER)
    return "\n".join(lines)


def verify(formula: str) -> None:
    """Fail loudly if the formula breaks its own rules."""
    assert 1 <= len(formula) <= 1000, f"length {len(formula)} outside 1-1000"
    for lock in LOCKS:
        assert lock in formula, f"lock missing verbatim: {lock[:24]}..."
    for scene in SCENES:
        assert "[FACE/STYLE/LIGHT LOCK]" in scene, "scene drops the locks"
        assert "Mara Venn" in scene, "scene drops the character"
    for slot in SLOTS:
        assert f"{slot}=" in formula, f"slot {slot} not shown with default"
    for probe in ("eyes", "scar", "hairline", "pores", "key left",
                  "rim right", "palette", "grain", "noise", "hands",
                  "PASS"):
        assert probe in CHECKLIST, f"checklist missing: {probe}"


def main() -> None:
    formula = build_formula()
    verify(formula)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(formula + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(formula + "\n", encoding="utf-8")
    print(formula)
    print(f"\n[{len(formula)} characters -> {target}]")


if __name__ == "__main__":
    main()
