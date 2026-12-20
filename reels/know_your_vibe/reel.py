"""Know Your Vibe — friend's Gen Z matrimony app + its free personality test (GRWM A-roll)."""

AROLL = "src/aroll.mp4"
SRT = None
ASR_JSON = "build/asr_cut.json"
WORD_FIX = {(14, "psychometric"): 25.77, (17, "Kundli"): 34.19, (17, "whatever"): 34.36, (17, "you"): 34.55,
            (20, "like"): 43.29, (20, "MBTI"): 43.59, (20, "and", 1): 44.22, (20, "it", 0): 44.31}   # ASR timing fixes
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

SEGS = [  # (source start, source end, speed) — one per spoken line; tails cut at ~-58 dB + breath
    (0.2, 3.36, 1.1),
    (3.66, 4.74, 1.2),
    (4.78, 6.87, 1.1),
    (6.89, 9.05, 1.1),
    (9.28, 12.0, 1.1),
    (12.19, 14.07, 1.1),
    (14.23, 16.04, 1.1),
    (16.43, 17.66, 1.1),
    (17.68, 20.05, 1.1),
    (20.7, 24.3, 1.1),
    (24.36, 25.55, 1.1),
    (25.96, 27.35, 1.1),
    (27.72, 29.28, 1.1),
    (29.39, 31.12, 1.1),
    (31.24, 35.49, 1.2),     # list line
    (35.89, 38.05, 1.1),
    (38.24, 40.85, 1.1),
    (41.04, 43.4, 1.2),      # throwaway list
    (43.53, 48.02, 1.1),
    (48.09, 49.78, 1.1),
    (49.8, 56.26, 1.1),      # 56.4-56.9 = clip/click noise, dropped
    (56.99, 59.32, 1.1),
    (59.73, 62.1, 1.1),
    (62.31, 64.26, 1.1),     # recording ends at 64.27
]

WALL = None                      # B-roll wall: None = brand blue; or a texture in assets/textures (e.g. "orange_soft.jpg")
INTRO = None                     # optional intro card, e.g.:
# INTRO = dict(line=2, frames="build/intro_frames", label="Day 6", title="Series title here", bg=(112, 136, 178))
#   line = index of the spoken line it covers; frames from assets/intro/build_intro.py
HOOK_END = None                  # time the hook pops clear (captions stay centred until then)

POPS = [
    # dict(img="img/01_hook_x.png", w=330, r=22, at=0.06, until=("w", 0, "are"), x=225, y=1130),
    # dict(img="img/06_x_sticker.png", w=300, outline=10, at=("w", 6, "this"), until=("cut", 6), x=225, y=840),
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
ZOOMS = []                       # optional hard punch-ins: (at, until, 1.18)
