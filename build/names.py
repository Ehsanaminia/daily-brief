"""File and tag names per episode.
Two slots have their own numbering (meta "number" 1, 2, 3 ...), so they never collide with the course
episodes written by the 00:17 writer:
  F = The Flow (FLOW.md, folders episodes/flow-NNN), S = Stories (STORIES.md, from 14 Dec 2026, folders episodes/story-NNN),
  K = The Shelf, Sunday book episode (SHELF.md, from 3 Jan 2027, folders episodes/book-NNN),
  P = The Company File, weekday company profile (COMPANY_FILE.md, from 31 Dec 2026, folders episodes/company-NNN),
  R = The Paper, Friday research paper (PAPERS.md, from 8 Jan 2027, folders episodes/paper-NNN).
Everything else keeps the old names (episodes/NNN, ep-NNN, daily-brief-NNN.mp3)."""

# slot -> (file prefix, label letter, art tagline)
OWN = {"F": ("flow", "F", "THE FLOW"), "S": ("story", "S", "STORIES"), "K": ("book", "K", "THE SHELF"),
       "P": ("company", "P", "COMPANY FILE"), "R": ("paper", "R", "THE PAPER")}


def own(meta):
    return OWN.get(meta.get("slot") or "")


def is_flow(meta):
    return (meta.get("slot") or "") == "F"


def is_story(meta):
    return (meta.get("slot") or "") == "S"


def label(meta):
    """Number as shown in titles and art: 042, F003, S003, K003 or P003."""
    o = own(meta)
    return f"{o[1]}{meta['number']:03d}" if o else f"{meta['number']:03d}"


def tag(meta):
    """GitHub Release tag."""
    o = own(meta)
    return f"{o[0]}-{meta['number']:03d}" if o else f"ep-{meta['number']:03d}"


def mp3_name(meta):
    o = own(meta)
    return f"road-to-cio-{o[0]}-{meta['number']:03d}.mp3" if o else f"daily-brief-{meta['number']:03d}.mp3"


def art_name(meta):
    o = own(meta)
    return f"rtc-{o[0]}-{meta['number']:03d}.png" if o else f"rtc-{meta['number']:03d}.png"


def guid(meta):
    o = own(meta)
    return f"road-to-cio-{o[0]}-{meta['number']:03d}" if o else f"daily-brief-{meta['number']:03d}"


def tagline(meta):
    """Word on the art badge instead of the slot letter (None: use the slot letter)."""
    o = own(meta)
    return o[2] if o else None


# order inside one day: The Flow first, then the Company File (P), then A to E (E, the spaced review),
# then the Story (or on Fridays the Paper, R), then the Sunday book (K)
SLOT_ORDER = "FPABCDESRK"


def slot_rank(meta):
    """F=0, P=1, A=2 ... E=6, S=7, R=8, K=9; a missing or unknown slot sorts with A."""
    slot = meta.get("slot") or "A"
    return SLOT_ORDER.find(slot if slot in SLOT_ORDER else "A")
