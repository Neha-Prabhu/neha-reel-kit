"""Know Your Vibe — friend's Gen Z matrimony app + its free personality test (GRWM A-roll)."""

AROLL = "src/aroll.mp4"
SRT = None
ASR_JSON = "build/asr_cut.json"
WORD_FIX = {(14, 'psychometric'): 24.19, (17, 'Kundli'): 32.32, (17, 'whatever'): 32.49, (17, 'you'): 32.68, (20, 'like'): 41.12, (20, 'MBTI'): 41.42, (20, 'and', 1): 42.05, (20, 'it', 0): 42.14}   # ASR timing fixes
LINES = [  # offline transcript (Whisper) — lines marked ? to confirm with Neha
    "I'm at that age where my mom is going to make matrimony profiles for me.",
    "And let's be honest,",
    "that's not how we want to find partners anymore.",
    "I mean, who's picking someone based on just a horoscope?",
    "I want someone I can have fun with for the rest of my life",
    "yet have the same core values.",
    "Someone who likes same things as me.",
    "And even if they don't,",
    "we can do our own thing with zero resentment.",
    "And that's exactly what most matrimony apps are missing these days.",
    "So my friend built one.",
    "Both are IITian engineer friends.",   # ? unclear
    "It's a next-gen matrimony app",
    "built only for Gen Zs.",
    "It uses psychometric tests, AI, ML and a bunch of other stuff to find a person who",
    "matches your vibe, your personality.",
    "But at the same time also ticks your mom's boxes",
    "like Jatak, Kundli, whatever you call it.",   # ? spelling
    "They've just opened a beta registration and they're sponsoring the first few meetups made through the app.",
    "And now a piece of it is live and free.",
    "It's called Know Your Vibe and it's a personality test kind of like MBTI and it gives you a whole report on your personality as a partner.",
    "I tried it and my report looks something like this.",
    "So if you wanna try, link is in the description",
    "or you can type VIBE and I'll send it to you.",   # ? keyword
]

SEGS = [  # (source start, source end, speed) — tight: voice onset -0.04 s, tail at last word +~0.05 s, no breath pad
    (0.21, 3.24, 1.1),
    (3.67, 4.65, 1.2),
    (4.8, 6.76, 1.1),
    (6.89, 8.92, 1.1),
    (9.28, 11.88, 1.1),
    (12.2, 13.9, 1.1),
    (14.26, 15.91, 1.1),
    (16.43, 17.57, 1.1),
    (17.7, 20.05, 1.1),
    (20.71, 24.08, 1.1),
    (24.38, 25.38, 1.1),
    (25.96, 27.35, 1.1),
    (27.72, 29.2, 1.1),
    (29.4, 30.95, 1.1),
    (31.25, 35.43, 1.2),     # list line
    (35.91, 37.92, 1.1),
    (38.25, 40.76, 1.1),
    (41.05, 43.23, 1.2),     # throwaway list
    (43.54, 47.9, 1.1),
    (48.09, 49.73, 1.1),
    (49.8, 56.26, 1.1),
    (57.0, 59.08, 1.1),     # tail trimmed before her hands go to her hair
    (59.75, 62.02, 1.1),
    (62.31, 64.17, 1.1),     # recording ends at 64.27
]

WALL = None                      # B-roll wall: None = brand blue; or a texture in assets/textures (e.g. "orange_soft.jpg")
INTRO = None                     # optional intro card, e.g.:
# INTRO = dict(line=2, frames="build/intro_frames", label="Day 6", title="Series title here", bg=(112, 136, 178))
#   line = index of the spoken line it covers; frames from assets/intro/build_intro.py
HOOK_END = ("cut", 1)            # text hook "Matrimony / for GenZ" clears at the cut into line 2

POPS = [
    # text hook on frame 1, no pop sound: "Matrimony" big, "for GenZ" right-aligned under it, top zone
    dict(img="img/00_hook_text.png", at=0, until=("cut", 1), x=540, y=300, sfx=False),
]
BROLL = [
    # dict(src="src/04_scroll.mov", at=("cut", 2), until=("cut", 3), start=0.0, speed=1.0, width=620, y=800, cap_y=1445),
]
WEIGHTED = [   # (line, first word, n words, centre x, centre y)   negative y = one row
    (3, "horoscope?", 1, 540, -1380),
    (5, "core", 2, 540, -1380),
    (8, "zero", 2, 540, -1380),
    (13, "Gen", 2, 540, -1380),
    (14, "psychometric", 2, 540, 1360),
    (20, "Know", 3, 540, -1380),
    (20, "MBTI", 1, 540, -1380),
    (23, "VIBE", 1, 540, -1380),
]
URL = ""                         # leave empty if the reel doesn't end on a link
URL_AT = ("w", 0, "here")
HOLD = 1.3
ZOOMS = [(("cut", L - 1), ("cut", L) if L < 23 else 999, 1.15) for L in [1, 3, 6, 8, 11, 13, 15, 17, 19, 21, 23]]   # hard punch-ins on alternate lines, hide the jump cuts
ZOOM_ANCHOR = (540, 740)         # her face
