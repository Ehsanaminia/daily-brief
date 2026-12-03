"""File and tag names per episode. Slot F (The Flow, from 5 Dec 2026) has its own numbering
(meta "number" 1, 2, 3 ... in folders episodes/flow-NNN), so it never collides with the course episodes
written by the 00:17 writer. Everything else keeps the old names."""


def is_flow(meta):
    return (meta.get("slot") or "") == "F"


def label(meta):
    """Number as shown in titles and art: 042 or F003."""
    return f"F{meta['number']:03d}" if is_flow(meta) else f"{meta['number']:03d}"


def tag(meta):
    """GitHub Release tag."""
    return f"flow-{meta['number']:03d}" if is_flow(meta) else f"ep-{meta['number']:03d}"


def mp3_name(meta):
    return f"road-to-cio-flow-{meta['number']:03d}.mp3" if is_flow(meta) else f"daily-brief-{meta['number']:03d}.mp3"


def art_name(meta):
    return f"rtc-flow-{meta['number']:03d}.png" if is_flow(meta) else f"rtc-{meta['number']:03d}.png"


def guid(meta):
    return f"road-to-cio-flow-{meta['number']:03d}" if is_flow(meta) else f"daily-brief-{meta['number']:03d}"


# order inside one day: The Flow first, then A to E (E, the spaced review, last)
SLOT_ORDER = "FABCDE"


def slot_rank(meta):
    """F=0, A=1 ... E=5; a missing or unknown slot sorts with A."""
    slot = meta.get("slot") or "A"
    return SLOT_ORDER.find(slot) if slot in SLOT_ORDER else 1
