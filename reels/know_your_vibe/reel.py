"""Know Your Vibe — friend's Gen Z matrimony app + its free personality test (GRWM A-roll)."""

AROLL = "src/aroll.mp4"
SRT = None
ASR_JSON = "build/asr_cut.json"
WORD_FIX = {(14, 'psychometric'): 23.96, (17, 'Kundli'): 31.99, (17, 'whatever'): 32.16, (17, 'you'): 32.35, (20, 'like'): 40.7, (20, 'MBTI'): 41.0, (20, 'and', 1): 41.63, (20, 'it', 0): 41.72}   # ASR timing fixes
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

SEGS = [  # (source start, source end, speed) — tight: voice onset -0.04 s, tail at last word +~0.05 s, no breath pad; base 1.11x, lists 1.22x
    (0.21, 3.24, 1.11),
    (3.67, 4.65, 1.22),
    (4.8, 6.76, 1.11),
    (6.89, 8.92, 1.11),
    (9.28, 11.88, 1.11),
    (12.2, 13.9, 1.11),
    (14.26, 15.91, 1.11),
    (16.43, 17.57, 1.11),
    (17.7, 20.05, 1.11),
    (20.71, 24.08, 1.11),
    (24.38, 25.38, 1.11),
    (25.96, 27.35, 1.11),
    (27.72, 29.2, 1.11),
    (29.4, 30.95, 1.11),
    (31.25, 35.43, 1.22),     # list line
    (35.91, 37.92, 1.11),
    (38.25, 40.76, 1.11),
    (41.05, 43.23, 1.22),     # throwaway list
    (43.54, 47.9, 1.11),
    (48.09, 49.73, 1.11),
    (49.8, 56.26, 1.11),
    (57.0, 59.08, 1.11),     # tail trimmed before her hands go to her hair
    (59.75, 62.02, 1.11),
    (62.31, 64.17, 1.11),     # recording ends at 64.27
]

WALL = None                      # B-roll wall: None = brand blue; or a texture in assets/textures (e.g. "orange_soft.jpg")
INTRO = None                     # optional intro card, e.g.:
# INTRO = dict(line=2, frames="build/intro_frames", label="Day 6", title="Series title here", bg=(112, 136, 178))
#   line = index of the spoken line it covers; frames from assets/intro/build_intro.py
HOOK_END = ("cut", 1)            # text hook "Matrimony / for GenZ" clears at the cut into line 2

POPS = [
    # text hook: pale pink (#ffa6de) Poppins Bold "Matrimony" + white Margarine "for GenZ" (no chip), right-aligned, no pop sound
    dict(img="img/00_hook_text.png", at=0, until=("cut", 1), x=540, y=300, sfx=False),
    # report screenshot (vibe identity card, status bar + CTA/browser bar cropped) lands on "this", stays to the end
    dict(img="img/21_report_identity_crop.png", at=("w", 21, "this"), until=999, x=850, y=930, w=410, r=28),
]
BROLL = [
    # dict(src="src/04_scroll.mov", at=("cut", 2), until=("cut", 3), start=0.0, speed=1.0, width=620, y=800, cap_y=1445),
]
CAP_FONT = ("Outfit-ExtraBold.ttf", 1.07)      # normal captions
BIG_FONT = ("Margarine-Regular.ttf", 1.08)     # weighted words (butter)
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
