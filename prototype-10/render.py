"""Prototype video renderer v2: safe-zone layout + icons + micro-animation.

Reads a script JSON + timings JSON + words JSON (same inputs as v1).
Every frame is computed from the frame index only (deterministic — no
randomness, no wall-clock). Frames are piped as raw RGB to ffmpeg with
the EXISTING mixed narration WAV as audio (no re-synthesis).

Layout (factory/layout.py, TikTok In-Feed ads template on 720x1280):
safe box x 80-640, y 160-840; below y=560 text ends at x<=520, so body
content is centred on x=300, max 440 wide. Captions live in the
subtitle band (bottom-anchored at y=830) and show only the current
sentence. Captions are suppressed during ask beats (the question/clue
is already on screen as large text) and think beats (no speech).
The static explain text is gone: the spoken explanation is shown
word-by-word in the caption band instead.

Icons (factory/icons.py, original code-drawn shapes): phase icon in
the header slot, checkmark tick-draw + pop-in answer banner, pulsing
countdown number, slide/pop title.

Verification: the safe-zone checker runs on EVERY frame's recorded
text boxes. Any box outside the safe box fails the render (exit 1),
exactly like a black or frozen frame. Results go to
<out>-safezone.json next to the video.
"""
import json
import math
import os
import random
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout
import icons

import numpy as np
from PIL import Image, ImageDraw, ImageFont

script_path, timings_path, words_path, out_path = sys.argv[1:5]
with open(script_path) as f:
    spec = json.load(f)
with open(timings_path) as f:
    timings = json.load(f)
with open(words_path) as f:
    words_data = json.load(f)

W = spec["width"]
H = spec["height"]
FPS = spec["fps"]
ACCENT = tuple(spec["accent"])
GREEN = (46, 160, 90)
WHITE = (255, 255, 255)
SOFT = (225, 225, 235)
DIM = (150, 150, 165)
FAINT = (95, 95, 110)
TOTAL = timings["total_duration"]
TOTAL_FRAMES = int(math.ceil(TOTAL * FPS))
WORDS = words_data["words"]
BEATS = timings["beats"]
SPEC_BEATS = spec["beats"]

# --- per-frame text-box recording (for the safe-zone checker) ---
BOXES = []


def rec(x0, y0, x1, y1, label):
    BOXES.append((x0, y0, x1, y1, label))


def load_font(size, bold=False):
    cands = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in cands:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


F_TITLE = load_font(64, True)
F_Q = load_font(50, True)
F_BODY = load_font(36, False)
F_SMALL = load_font(28, False)
F_CAP = load_font(30, False)
F_ANS = load_font(48, True)
F_CHIP = load_font(28, True)
F_LABEL = load_font(44, True)


def gradient_bg():
    r0, g0, b0 = spec["bg"][0]
    r1, g1, b1 = spec["bg"][1]
    t = np.linspace(0, 1, H, dtype=np.float64)[:, None, None]
    c0 = np.array([r0, g0, b0], dtype=np.float64)
    c1 = np.array([r1, g1, b1], dtype=np.float64)
    arr = (c0 + (c1 - c0) * t).astype(np.uint8)
    arr = np.repeat(arr, W, axis=1)
    return Image.fromarray(arr, "RGB")


BASE_IMG = gradient_bg()
BASE_ARR = np.asarray(BASE_IMG).astype(np.int16)

STRIPE_AMP = 6
STRIPE_PERIOD = 64
STRIPE_SPEED = 150  # px/s
_stripe_table = (STRIPE_AMP * np.sin(
    2 * np.pi * np.arange(W + STRIPE_PERIOD) / STRIPE_PERIOD)).astype(np.int16)

# Drifting particles (prototype-8, synonyms round 1): a second, code-drawn
# motion layer over the stripe field. 42 soft dots drift upward at
# 8-26 px/s with a slow sideways sway and wrap around the frame, so
# the background is never the same twice — the video can never read as
# a static slideshow (the @asadquize reference used one static photo
# for its whole 136 s). Fixed seed: the particle set is identical on
# every run, and each dot's position is a pure function of the frame
# index, so re-renders stay byte-identical.
_PART_RNG = random.Random(20261127)
PARTICLES = []
for _ in range(42):
    PARTICLES.append((
        _PART_RNG.uniform(0, W), _PART_RNG.uniform(0, H),
        _PART_RNG.uniform(2, 6), _PART_RNG.uniform(8, 26),
        _PART_RNG.uniform(-6, 6), _PART_RNG.uniform(0, 6.283),
        _PART_RNG.randint(28, 70),
    ))


def frame_base(fi):
    off = int(round(STRIPE_SPEED * fi / FPS)) % STRIPE_PERIOD
    stripe = _stripe_table[off:off + W]
    arr = BASE_ARR + stripe[None, :, None]
    np.clip(arr, 0, 255, out=arr)
    img = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")
    t = fi / FPS
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for (x0, y0, r, vy, vx, ph, a) in PARTICLES:
        x = (x0 + vx * t + 10 * math.sin(0.5 * t + ph)) % W
        y = (y0 - vy * t) % H
        od.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
    return Image.alpha_composite(img, ov).convert("RGB")


def text_w(draw, s, font):
    bb = draw.textbbox((0, 0), s, font=font)
    return bb[2] - bb[0]


def wrap(draw, text, font, max_w):
    """Greedy word wrap. Returns a list of word lists.

    Width is the LARGER of the two ways a line can be drawn, because
    the renderer has both: draw_lines_centered_r draws the joined
    string (natural space glyph, ~8 px at 30 pt but ~12 px at 44 pt),
    while draw_text_block/draw_caption draw words with a fixed 10 px
    gap. Measuring only one way overflows the other: the joined-only
    measure let a 30 pt caption draw 446 wide in a 440 column (56
    outro frames failed), and the gap-only measure let a 44 pt
    question line draw 459 wide (Q5 "In what year did"). Taking the
    max of both is conservative for either draw path and can never
    overflow the column.
    """
    lines, line = [], []
    for w in text.split():
        trial = line + [w]
        joined_w = text_w(draw, " ".join(trial), font)
        gap_w = sum(text_w(draw, x, font) + 10 for x in trial) - 10
        if line and max(joined_w, gap_w) > max_w:
            lines.append(line)
            line = [w]
        else:
            line = trial
    if line:
        lines.append(line)
    return lines


def draw_text_r(draw, s, font, x, y, fill, label):
    """Draw text at (x, y) and record its true ink box."""
    bb = draw.textbbox((0, 0), s, font=font)
    draw.text((x, y), s, font=font, fill=fill)
    rec(x + bb[0], y + bb[1], x + bb[2], y + bb[3], label)
    return bb[2] - bb[0]


def fit_stack(n_lines, n_groups, y_top, y_bottom, lh=48, gap=20,
              line_h=44, min_lh=40, min_gap=8):
    """Shrink a vertical stack's leading/gap until it fits.

    A stack of n_lines lines in n_groups groups, first line at y_top,
    spans (n_lines-1)*lh + (n_groups-1)*gap + line_h. If that exceeds
    y_bottom - y_top, reduce the leading (then the gap) until it fits.
    This is what keeps the riddle clue stack inside the safe box: the
    three clues wrap to up to 10 lines, which at the default 48/20
    reaches y=846, 6 px past the safe-box bottom. Returns (lh, gap).
    """
    while (n_lines - 1) * lh + max(0, n_groups - 1) * gap + line_h \
            > y_bottom - y_top and (lh > min_lh or gap > min_gap):
        if lh > min_lh:
            lh -= 2
        elif gap > min_gap:
            gap -= 2
    return lh, gap


def draw_lines_centered_r(draw, lines, font, cx, y, lh, fill, label):
    """Draw wrapped lines centred on cx; record each line's box.

    Centring is by INK box, not nominal width: a glyph's ink can
    start 1 px left of its draw origin (e.g. "True." at 30 pt has
    bbox x0=-1), so cx - w//2 alone let a full-width (440 px) line
    overhang the safe box by 1 px. Subtracting bb[0] puts the ink
    itself centred on cx, so a 440 px line spans exactly 80-520.
    """
    for line in lines:
        s = " ".join(line)
        bb = draw.textbbox((0, 0), s, font=font)
        w = bb[2] - bb[0]
        draw_text_r(draw, s, font, cx - w // 2 - bb[0], y, fill, label)
        y += lh
    return y


def ease_out(p):
    return 1 - (1 - min(1.0, max(0.0, p))) ** 3


def beat_at(t):
    for i, b in enumerate(BEATS):
        if b["start"] <= t < b["end"]:
            return i, b
    return len(BEATS) - 1, BEATS[-1]


def part_at(t):
    for bi, b in enumerate(BEATS):
        for pi, p in enumerate(b.get("parts", [])):
            if p["start"] - 0.05 <= t < p["end"] + 0.05:
                return bi, pi, p
    best = None
    for bi, b in enumerate(BEATS):
        for pi, p in enumerate(b.get("parts", [])):
            if p["end"] <= t < p["end"] + 0.6:
                if best is None or p["end"] > best[2]["end"]:
                    best = (bi, pi, p)
    return best if best else (None, None, None)


# --- pre-rendered assets (built once, reused every frame) ---
PHASE_ICONS = {
    "question": icons.icon_question(48),
    "lightbulb": icons.icon_lightbulb(48),
    "clock": icons.icon_clock(48),
    "star": icons.icon_star(48),
    "arrow": icons.icon_arrow(48),
}
CHECK_PARTIALS = [icons.icon_check_partial(80, p / 10.0)
                  for p in range(11)]


def _digit_image(digit):
    f = load_font(130, True)
    tmp = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    bb = d.textbbox((0, 0), str(digit), font=f)
    img = Image.new("RGBA", (bb[2] - bb[0] + 8, bb[3] - bb[1] + 8),
                    (0, 0, 0, 0))
    d2 = ImageDraw.Draw(img)
    d2.text((4 - bb[0], 4 - bb[1]), str(digit), font=f, fill=WHITE)
    return img


DIGITS = {n: _digit_image(n) for n in range(0, 11)}


TITLE_TOP = 430  # title image top in intro/outro cards (fixed)
SUBTITLE_GAP = 16  # clear space between the subtitle block and TITLE_TOP
SUBTITLE_Y = 310  # subtitle top for short subtitles (<=2 lines)


def _subtitle_lines(draw, text):
    """Wrap an intro/outro subtitle; shrink the font until it fits
    3 lines. Returns (lines, font, line_height).

    A 3-line subtitle drawn at the old fixed y=310 ran to ~y=454
    and struck through the title (trivia round 3 intro/outro and
    school round 3 intro — found by viewing full-res frames; the
    safe-zone checker only tests containment and could not see it).
    The subtitle block is therefore bottom-anchored above the title:
    its last line ends SUBTITLE_GAP px above TITLE_TOP. Capped at
    3 lines, the block starts at 430-3*50-16 = 264, 16 px below the
    progress track (y 238-248).

    The intro/outro phase icons (star/arrow) sit at the RIGHT edge
    (x=616, y=294), not the left: a 3-line subtitle's first line
    starts at y=264 and can extend left to x~80, and the 48 px icon
    at (104, 294) overlapped it — measured on round 3's outro,
    the arrow polygon (x 87-122, y 282-306) met the "C" of
    "Comment" (first line "Comment your score", left x 111.5).
    The right margin is clear of all centred text (max right edge
    520) by 72 px at that height, so the icons cannot meet any
    subtitle line there. Ask/think/answer icons stay at x=104.
    """
    size = 36
    font = F_BODY
    lh = 50
    lines = wrap(draw, text, font, layout.CONTENT_MAX_W)
    while len(lines) > 3 and size > 28:
        size -= 2
        font = load_font(size, False)
        lh = int(50 * size / 36)
        lines = wrap(draw, text, font, layout.CONTENT_MAX_W)
    return lines, font, lh


def _subtitle_top(n_lines, lh):
    """Top y for an intro/outro subtitle block of n_lines lines.

    Short subtitles keep the historical y=310 (so already-verified
    2-line renders stay byte-identical); longer blocks move up so
    their last line clears the title.
    """
    return min(SUBTITLE_Y, TITLE_TOP - n_lines * lh - SUBTITLE_GAP)


def _title_image(text, max_lines=None):
    """Render a title (possibly 2 lines) to a trimmed RGBA image.

    Auto-fit: a single word wider than CONTENT_MAX_W at 64 pt (e.g.
    KNOWLEDGE = 462 px) cannot be wrapped, so the title image would
    overflow the safe box on both sides — the intro title of
    trivia-quiz-round-3 failed 293/2917 frames exactly this way
    (box x 73-526: left edge < 80, and x1 > 520 below y=560). Shrink
    the font until the widest wrapped line fits, floor 36 pt; the
    line height scales with the font (80 px at 64 pt). This keeps the
    M6 topic phrase in the title instead of dropping it to fit.

    max_lines (EXP-022, intro question only): a long question at
    64 pt wraps to 4 lines and its image runs to y=720, striking
    through the 3-line intro caption (top y=704) — 133/3314 frames
    failed exactly this way on the first round-9 render. When set,
    keep shrinking until the text fits in max_lines lines, so the
    title block ends clear of the caption band.
    """
    font = F_TITLE
    size = 64
    lh = 80
    while size > 36:
        tmp = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
        d = ImageDraw.Draw(tmp)
        lines = wrap(d, text, font, layout.CONTENT_MAX_W)
        widest = 0
        for line in lines:
            joined_w = text_w(d, " ".join(line), font)
            gap_w = sum(text_w(d, x, font) + 10 for x in line) - 10
            widest = max(widest, joined_w, gap_w)
        if widest <= layout.CONTENT_MAX_W:
            break
        size -= 2
        font = load_font(size, True)
        lh = int(size * 1.25)
    if max_lines is not None:
        while size > 36:
            tmp = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
            d = ImageDraw.Draw(tmp)
            lines = wrap(d, text, font, layout.CONTENT_MAX_W)
            if len(lines) <= max_lines:
                break
            size -= 2
            font = load_font(size, True)
            lh = int(size * 1.25)
    tmp = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    lines = wrap(d, text, font, layout.CONTENT_MAX_W)
    # measure
    heights = []
    for line in lines:
        s = " ".join(line)
        bb = d.textbbox((0, 0), s, font=font)
        heights.append(bb[3] - bb[1])
    # Ink extents: line i's ink runs from y=i*lh to y=i*lh+h_i, so the
    # image must be (n-1)*lh + last-line height tall. (An earlier
    # version used sum(heights)+(n-1)*(leading-font_size) and clipped
    # the second line's descenders.)
    total_h = (len(lines) - 1) * lh + heights[-1]
    img = Image.new("RGBA", (W, total_h + 8), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(img)
    y = 0
    for line, h in zip(lines, heights):
        s = " ".join(line)
        bb = d2.textbbox((0, 0), s, font=font)
        d2.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y - bb[1]), s,
                font=font, fill=WHITE)
        y += lh
    bbox = img.getbbox()
    return img.crop(bbox) if bbox else img


TITLE_IMGS = {}
for _b in SPEC_BEATS:
    for _p in _b.get("parts", []):
        if "title" in _p and _p["title"] not in TITLE_IMGS:
            TITLE_IMGS[_p["title"]] = _title_image(_p["title"])


# Upgrade 2 (EXP-022, trivia round 9): the intro shows the FIRST
# question as the big on-screen text, not the static format title.
# Pre-rendered with the same auto-fit title machinery; the intro
# part's "title" string stays in the script for the record but is no
# longer the opening frame.
INTRO_Q_IMG = None
if len(SPEC_BEATS) > 1 and SPEC_BEATS[1].get("kind") == "ask":
    INTRO_Q_IMG = _title_image(SPEC_BEATS[1]["parts"][0]["display"],
                               max_lines=3)


# --- captions: current sentence only, bottom-anchored in the band ---
def _sentences(text):
    """Split speak text into sentences; return [(words, start_idx)]."""
    parts = re.split(r"(?<=[.?!])\s+", text.strip())
    out, idx = [], 0
    for s in parts:
        ws = s.split()
        if ws:
            out.append((ws, idx))
            idx += len(ws)
    return out


CAP_CACHE = {}


def caption_sentence(draw, bi, pi, p):
    key = (bi, pi)
    if key in CAP_CACHE:
        return CAP_CACHE[key]
    sents = _sentences(p["speak"])
    wrapped = []
    for ws, start in sents:
        # Wrap 2 px inside the column: a caption line's TRUE ink width
        # is the gap measure plus the first/last words' bearings (up
        # to +2 px), so wrapping at the full 440 lets a line's ink
        # reach 441 — the outro's full-width line failed 58 frames
        # exactly this way (box x1=521, right-column). The 2 px margin
        # guarantees the true ink width stays <= 440.
        lines = wrap(draw, " ".join(ws), F_CAP, layout.CAPTION_MAX_W - 2)
        wrapped.append((lines, start))
    CAP_CACHE[key] = wrapped
    return wrapped


def draw_caption(draw, t):
    bi, pi, p = part_at(t)
    if p is None:
        return
    # Match words by END time on the lower edge: Whisper timestamps
    # a part's first word up to ~0.3 s before the TTS part start
    # (trim boundaries differ), so matching on start alone dropped
    # the opening "True,"/"False," of 4 of 5 answers from the reveal
    # count and left it faint while spoken (round 4 EXP-008 reveal
    # frame). A word still sounding at the part start belongs to
    # this part; the >=0.25 s gaps between parts keep the previous
    # part's words out (they end >=0.6 s before this part starts).
    wlist = [w for w in WORDS if w["end"] >= p["start"] - 0.1
             and w["start"] <= p["end"] + 0.2]
    disp_words = p["speak"].split()
    if wlist:
        revealed = sum(1 for w in wlist if w["start"] <= t)
    else:
        frac = (t - p["start"]) / max(p["end"] - p["start"], 0.01)
        revealed = int(frac * len(disp_words))
    revealed = max(0, min(len(disp_words), revealed))
    wrapped = caption_sentence(draw, bi, pi, p)
    # current sentence: the one containing the last revealed word
    cur = 0
    for si, (lines, start) in enumerate(wrapped):
        nwords = sum(len(l) for l in lines)
        if start + nwords > max(0, revealed - 1):
            cur = si
            break
        cur = si
    lines, start = wrapped[cur]
    n_lines = len(lines)
    y = layout.subtitle_top(n_lines)
    lh = layout.CAPTION_LINE_H
    idx = start
    x0min, y0min, x1max, y1max = 10 ** 9, 10 ** 9, -1, -1
    for line in lines:
        total_w = sum(text_w(draw, w, F_CAP) + 10 for w in line) - 10
        # Centre by INK box: the first word's left bearing (bb[0])
        # can be -1 (e.g. "True."), which put a full-width caption
        # line's ink at x=79, 1 px outside the safe box (round 4
        # EXP-008: 11 frames failed on exactly this). Shift by the
        # first word's bearing, then clamp the right ink edge to 520.
        bb_first = draw.textbbox((0, 0), line[0], font=F_CAP)
        bb_last = draw.textbbox((0, 0), line[-1], font=F_CAP)
        # Centre by TRUE ink edges: the line's ink runs from
        # x + bb_first[0] to x + total_w + bb_last[0]. The old code
        # centred by the gap measure and computed the right edge 10 px
        # short (x + total_w - 10 + bb_last[0]), so a full-width line's
        # ink reached x=521 while the clamp saw 511 and did nothing.
        x = (2 * layout.CAPTION_CX - total_w - bb_first[0]
             - bb_last[0]) // 2
        ink_right = x + total_w + bb_last[0]
        if ink_right > layout.SAFE_BOX[2] - 120:  # 520, right column
            x -= ink_right - (layout.SAFE_BOX[2] - 120)
        if x + bb_first[0] < layout.SAFE_BOX[0]:
            x += layout.SAFE_BOX[0] - (x + bb_first[0])
        for w in line:
            if idx < revealed - 1:
                col = WHITE
            elif idx == revealed - 1:
                col = ACCENT
            else:
                col = FAINT
            bb = draw.textbbox((0, 0), w, font=F_CAP)
            draw.text((x, y), w, font=F_CAP, fill=col)
            x0min = min(x0min, x + bb[0])
            y0min = min(y0min, y + bb[1])
            x1max = max(x1max, x + bb[2])
            y1max = max(y1max, y + bb[3])
            x += text_w(draw, w, F_CAP) + 10
            idx += 1
        y += lh
    if x1max > 0:
        rec(x0min, y0min, x1max, y1max, "caption")


def draw_header(draw, bi, b, t):
    label = spec["format"].upper()
    # Auto-fit the header label: long format strings (e.g. the facts
    # format "DID YOU KNOW FACTS / TRUE OR FALSE", 621 px at 28 pt)
    # overflowed the safe-box right edge on every frame (round 4
    # EXP-008: 2841/2841 failed) and ran under the counter. Shrink
    # the font until the label fits the space left of the counter
    # (or the full safe width when there is no counter). Short
    # labels never trigger the shrink, so their renders are
    # unaffected.
    counter = f"{b['n']} / {b['total']}" if "n" in b else None
    counter_w = text_w(draw, counter, F_CHIP) if counter else 0
    avail = (layout.SAFE_BOX[2] - layout.SAFE_BOX[0]
             - (counter_w + 16 if counter else 0))
    label_font = F_CHIP
    size = 28
    while size > 16 and text_w(draw, label, label_font) > avail:
        size -= 2
        label_font = load_font(size, True)
    draw_text_r(draw, label, label_font, layout.SAFE_BOX[0], 180, ACCENT,
                "header label")
    if counter:
        rw = counter_w
        draw_text_r(draw, counter, F_CHIP, layout.SAFE_BOX[2] - rw, 180,
                    SOFT, "header counter")
    # progress track (graphic): x 80-640, y 238-248; fill + dot
    draw.rectangle([80, 238, 640, 248], fill=(40, 40, 56))
    frac = t / TOTAL
    draw.rectangle([80, 238, 80 + int(560 * frac), 248], fill=ACCENT)
    dx = 80 + int(560 * frac)
    draw.ellipse([dx - 8, 235, dx + 8, 251], fill=ACCENT)


def frame_for(fi):
    global BOXES
    BOXES = []
    t = fi / FPS
    img = frame_base(fi)
    draw = ImageDraw.Draw(img)
    bi, b = beat_at(t)
    sbeat = SPEC_BEATS[bi]
    kind = b["kind"]
    draw_header(draw, bi, b, t)

    if kind == "intro":
        p = b["parts"][0]
        lt = t - b["start"]
        # Phase icon at the RIGHT edge (x=616): the left slot (104, 294)
        # collides with a 3-line subtitle's first line (see _subtitle_lines).
        icons.paste_icon(img, PHASE_ICONS["star"], 616, 294)
        if lt > 0.3:
            sub = sbeat["parts"][0]["subtitle"]
            slines, sfont, slh = _subtitle_lines(draw, sub)
            draw_lines_centered_r(draw, slines, sfont, layout.CONTENT_CX,
                                  _subtitle_top(len(slines), slh), slh,
                                  SOFT, "subtitle")
        title = sbeat["parts"][0]["title"]
        # Upgrade 2 (EXP-022): frame 0 is the first QUESTION at title
        # size, not the static format title. The format name survives
        # only as the small header label ("TRIVIA / QUIZ"). The box is
        # still recorded as "title" so the subtitle/title overlap rule
        # and the middle-third tile check read the question now.
        timg = INTRO_Q_IMG if INTRO_Q_IMG is not None else TITLE_IMGS[title]
        # The intro title is the cover: TikTok web upload takes the
        # first frame as the cover by default, and Rule 5 requires
        # the title to read at tile size on frame 0. The old pop+fade
        # (scale 0.8, alpha 0 at lt=0) left frame 0 with no title at
        # all — measured on round-4 facts and round-5 facts/riddle
        # alike (title-zone bright fraction 0.000 at t=0, fully in
        # only at ~0.33 s). So the intro title is pasted at full
        # scale and opacity from the first frame. Frame 0 stays live
        # (Rule 3): the stripe field moves every frame, the progress
        # dot advances, and the subtitle fades in at 0.3 s. The
        # outro title keeps its pop/fade — it is not a cover.
        icons.paste_icon(img, timg, layout.CONTENT_CX, TITLE_TOP + timg.height // 2,
                         scale=1.0, alpha=255)
        rec(int(layout.CONTENT_CX - timg.width // 2), TITLE_TOP,
            int(layout.CONTENT_CX + timg.width // 2),
            int(TITLE_TOP + timg.height), "title")
    elif kind == "outro":
        p = b["parts"][0]
        lt = t - b["start"]
        # Arrow at the RIGHT edge (x=616): the left slot (104, 294) kissed
        # the "C" of "Comment" on round 3's 3-line outro subtitle (see
        # _subtitle_lines). The right margin is clear of centred text.
        icons.paste_icon(img, PHASE_ICONS["arrow"], 616, 294)
        if lt > 0.3:
            sub = sbeat["parts"][0]["subtitle"]
            slines, sfont, slh = _subtitle_lines(draw, sub)
            draw_lines_centered_r(draw, slines, sfont, layout.CONTENT_CX,
                                  _subtitle_top(len(slines), slh), slh,
                                  SOFT, "subtitle")
        title = sbeat["parts"][0]["title"]
        timg = TITLE_IMGS[title]
        sc = icons.pop_scale(lt, 0.5)
        al = icons.fade_alpha(lt, 0.3)
        icons.paste_icon(img, timg, layout.CONTENT_CX, TITLE_TOP + timg.height // 2,
                         scale=sc, alpha=al)
        rec(int(layout.CONTENT_CX - timg.width * sc / 2), TITLE_TOP,
            int(layout.CONTENT_CX + timg.width * sc / 2),
            int(TITLE_TOP + timg.height * sc), "title")
    elif kind == "ask":
        # ask_style: "stack" renders parts as a progressive stack
        # (riddle clues); "single" renders only the first part as one
        # fitted question. Default keeps the old id-prefix rule, so
        # rounds 1-6 scripts (no ask_style field) render
        # byte-identically. chip_prefix likewise defaults to the old
        # RIDDLE/QUESTION rule; a script may override it (e.g. ROUND).
        is_stack = (spec.get("ask_style", "stack" if spec["id"].startswith("riddle") else "single") == "stack")
        chip_prefix = spec.get("chip_prefix", "RIDDLE" if spec["id"].startswith("riddle") else "QUESTION")
        icon = PHASE_ICONS["lightbulb"] if is_stack else PHASE_ICONS["question"]
        icons.paste_icon(img, icon, 104, 294)
        chip = f"{chip_prefix} {b['n']}"
        cw = text_w(draw, chip, F_CHIP)
        draw_text_r(draw, chip, F_CHIP, layout.CONTENT_CX - cw // 2, 280,
                    ACCENT, "chip")
        if spec.get("ask_style") == "synonyms":
            # Synonyms ask (prototype-8): the word big, then three
            # option rows (letter chip + option text) shown together,
            # like the reference's cards — the viewer picks one during
            # the think beat. The word auto-fits: INFLAMMABLE (12
            # letters) is ~432 px at 50 pt bold, so shrink the font
            # until it fits the 440 px column (floor 36 pt). Rows start
            # at y=520 (row 76 px, gap 16) so the last row ends at 780,
            # inside the safe box (bottom 840).
            part = sbeat["parts"][0]
            wsize = 50
            wfont = F_Q
            while wsize > 36 and text_w(draw, part["display"], wfont) > layout.CONTENT_MAX_W:
                wsize -= 2
                wfont = load_font(wsize, True)
            ww = text_w(draw, part["display"], wfont)
            draw_text_r(draw, part["display"], wfont,
                        layout.CONTENT_CX - ww // 2, 360, WHITE, "word")
            y = 520
            for li, opt in enumerate(part["options"]):
                draw.rounded_rectangle([80, y, 520, y + 76], radius=18,
                                       fill=(38, 38, 54),
                                       outline=(96, 96, 120), width=2)
                cx, cy = 122, y + 38
                draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26],
                             fill=ACCENT)
                lbb = draw.textbbox((0, 0), "ABC"[li], font=F_CHIP)
                draw.text((cx - (lbb[2] - lbb[0]) // 2 - lbb[0],
                           cy - (lbb[3] - lbb[1]) // 2 - lbb[1]),
                          "ABC"[li], font=F_CHIP, fill=(20, 20, 30))
                obb = draw.textbbox((0, 0), opt, font=F_BODY)
                draw.text((160, cy - (obb[3] - obb[1]) // 2 - obb[1]),
                          opt, font=F_BODY, fill=WHITE)
                rec(80, y, 520, y + 76, "option")
                y += 92
        elif is_stack:
            # Wrap every visible clue first, then fit the whole stack
            # into the safe box (y 340 -> 830) by shrinking leading/gap.
            visible = []
            for pi, part in enumerate(sbeat["parts"]):
                tp = b["parts"][pi]
                if t >= tp["start"]:
                    visible.append(wrap(draw, part["display"], F_BODY,
                                        layout.CONTENT_MAX_W))
            n_lines = sum(len(ln) for ln in visible)
            lh, gap = fit_stack(n_lines, len(visible), 340, 830)
            y = 340
            for lines in visible:
                y = draw_lines_centered_r(draw, lines, F_BODY,
                                          layout.CONTENT_CX, y, lh,
                                          WHITE, "clue")
                y += gap
        else:
            part = sbeat["parts"][0]
            if "options" in part:
                # Upgrade 1 (EXP-022): multiple choice. The question is
                # fitted ABOVE the option stack (the question block must
                # end at or above y=500; the options start at y=520),
                # and the four options are stacked full-width buttons
                # (x 80-520), which also fills the empty lower half of
                # the frame. The question renders at 40 pt bold: at
                # 50 pt every round-9 question wraps to 3-4 lines and
                # cannot fit above the stack; at 40 pt all seven wrap
                # to at most 3 lines.
                qfont = load_font(40, True)
                lines = wrap(draw, part["display"], qfont,
                             layout.CONTENT_MAX_W)
                last_bb = draw.textbbox((0, 0), " ".join(lines[-1]),
                                        font=qfont)
                lh = 56
                while (330 + (len(lines) - 1) * lh + last_bb[3] > 500
                       and lh > 40):
                    lh -= 2
                draw_lines_centered_r(draw, lines, qfont,
                                      layout.CONTENT_CX, 330, lh, WHITE,
                                      "question")
                y = 520
                for li, opt in enumerate(part["options"]):
                    draw.rounded_rectangle([80, y, 520, y + 64], radius=16,
                                           fill=(38, 38, 54),
                                           outline=(96, 96, 120), width=2)
                    cx, cy = 122, y + 32
                    draw.ellipse([cx - 24, cy - 24, cx + 24, cy + 24],
                                 fill=ACCENT)
                    lbb = draw.textbbox((0, 0), "ABCD"[li], font=F_CHIP)
                    draw.text((cx - (lbb[2] - lbb[0]) // 2 - lbb[0],
                               cy - (lbb[3] - lbb[1]) // 2 - lbb[1]),
                              "ABCD"[li], font=F_CHIP, fill=(20, 20, 30))
                    obb = draw.textbbox((0, 0), opt, font=F_BODY)
                    draw.text((160, cy - (obb[3] - obb[1]) // 2 - obb[1]),
                              opt, font=F_BODY, fill=WHITE)
                    rec(80, y, 520, y + 64, "option")
                    y += 76
                # (options end at 520 + 4*64 + 3*12 = 812, inside the
                # safe box bottom 840; the question ends at or above
                # y=500, so the options/question overlap pair cannot
                # fire on a correct render.)
            else:
                # Fit the question block into the safe box (y 360 -> 830):
                # a 7-line question at the default 72 px leading runs its
                # last line 10 px past the safe-box bottom (trivia round 5
                # Q4 failed 211/2806 frames exactly this way — the fixed
                # y=360 + 72 px leading had no fit logic, unlike the
                # riddle clue stack, which fits via fit_stack). Shrink
                # the leading until the block's last ink line ends at or
                # above y=830; content that already fits keeps lh=72, so
                # verified renders stay byte-identical. If even lh=40
                # cannot fit, the safe-zone checker still fails the
                # render loudly (exit 2) — the question is then too long
                # and must be shortened in the script, not clipped.
                lines = wrap(draw, sbeat["parts"][0]["display"], F_Q,
                             layout.CONTENT_MAX_W)
                last_bb = draw.textbbox((0, 0), " ".join(lines[-1]), font=F_Q)
                lh = 72
                while (360 + (len(lines) - 1) * lh + last_bb[3] > 830
                       and lh > 40):
                    lh -= 2
                draw_lines_centered_r(draw, lines, F_Q, layout.CONTENT_CX,
                                      360, lh, WHITE, "question")
    elif kind == "step":
            # Explainer step (round 6, EXP-016): a step headline, not a
        # question — no question chip, no answer banner, no think
        # beat. The headline is fitted ABOVE the caption band (see
        # the fit loop below); the spoken explanation runs in the
        # caption band (see draw_caption — "step" is a caption kind).
        icons.paste_icon(img, PHASE_ICONS["lightbulb"], 104, 294)
        chip = f"STEP {b['n']}"
        cw = text_w(draw, chip, F_CHIP)
        draw_text_r(draw, chip, F_CHIP, layout.CONTENT_CX - cw // 2, 280,
                    ACCENT, "chip")
        lines = wrap(draw, sbeat["parts"][0]["display"], F_Q,
                     layout.CONTENT_MAX_W)
        last_bb = draw.textbbox((0, 0), " ".join(lines[-1]), font=F_Q)
        # Fit the headline block ABOVE the caption band, not merely
        # inside the safe box: a step beat draws captions too, and
        # the caption band is bottom-anchored at y=830, climbing to
        # y=578 for a 6-line sentence. The old fit (y=360, bottom
        # <=830) let 4-line headlines end at y=624-634, so captions
        # of >=5 lines struck through the headline's last line on
        # 502/2467 frames of the explainer first pass (round 6).
        # The headline now starts at y=330 (the STEP chip above it
        # ends ~y=315) and its last ink line must end at or above
        # y=560, leaving >=18 px clear of the tallest caption in
        # this video. If even lh=40 cannot fit, the safe-zone
        # checker still fails the render loudly — the headline is
        # then too long and must be shortened in the script.
        lh = 60
        while (330 + (len(lines) - 1) * lh + last_bb[3] > 560
               and lh > 40):
            lh -= 2
        draw_lines_centered_r(draw, lines, F_Q, layout.CONTENT_CX,
                              330, lh, WHITE, "headline")
    elif kind == "think":
        icons.paste_icon(img, PHASE_ICONS["clock"], 104, 294)
        prev = SPEC_BEATS[bi - 1]
        if spec.get("ask_style") == "synonyms":
            # Synonyms recap: the word + the three options in small
            # text, then a draining timer bar (the think clock) above
            # the THINK! label. The bar drains from full to empty
            # across the think beat — visible motion every frame, on
            # top of the particles and the stripe field.
            part = prev["parts"][0]
            ww = text_w(draw, part["display"], F_BODY)
            draw_text_r(draw, part["display"], F_BODY,
                        layout.CONTENT_CX - ww // 2, 330, WHITE, "recap")
            y = 396
            for li, opt in enumerate(part["options"]):
                s = f"{'ABC'[li]}. {opt}"
                sw = text_w(draw, s, F_SMALL)
                draw_text_r(draw, s, F_SMALL,
                            layout.CONTENT_CX - sw // 2, y, DIM, "recap")
                y += 34
            frac = max(0.0, min(1.0, (b["end"] - t) / b["seconds"]))
            draw.rectangle([80, 600, 520, 616], fill=(40, 40, 56))
            draw.rectangle([80, 600, 80 + int(440 * frac), 616],
                           fill=ACCENT)
        elif prev["parts"][0].get("options"):
            # Upgrade 1 (EXP-022): options recap during think time —
            # the question small, then the four lettered options, then
            # a draining timer bar above the THINK! label (as in the
            # synonyms think beat). Recap rows are labelled "recap",
            # not "option": there is no question box or caption band
            # in a think beat for them to collide with.
            part = prev["parts"][0]
            y = 330
            lines = wrap(draw, part["display"], F_SMALL,
                         layout.CONTENT_MAX_W)
            y = draw_lines_centered_r(draw, lines, F_SMALL,
                                      layout.CONTENT_CX, y, 34, DIM,
                                      "recap")
            y += 10
            for li, opt in enumerate(part["options"]):
                s = f"{'ABCD'[li]}. {opt}"
                sw = text_w(draw, s, F_SMALL)
                draw_text_r(draw, s, F_SMALL,
                            layout.CONTENT_CX - sw // 2, y, DIM, "recap")
                y += 34
            frac = max(0.0, min(1.0, (b["end"] - t) / b["seconds"]))
            draw.rectangle([80, 600, 520, 616], fill=(40, 40, 56))
            draw.rectangle([80, 600, 80 + int(440 * frac), 616],
                           fill=ACCENT)
        else:
            y = 330
            for part in prev["parts"]:
                lines = wrap(draw, part["display"], F_SMALL,
                             layout.CONTENT_MAX_W)
                y = draw_lines_centered_r(draw, lines, F_SMALL,
                                          layout.CONTENT_CX, y, 34, DIM,
                                          "recap")
                y += 10
        draw_text_r(draw, "THINK!", F_LABEL,
                    layout.CONTENT_CX - text_w(draw, "THINK!", F_LABEL) // 2,
                    680, ACCENT, "think label")
        remaining = b["end"] - t
        num = int(math.ceil(remaining - 1e-9))
        num = max(1, min(b["seconds"], num))
        dimg = DIGITS[num]
        sc = icons.pulse_scale(t - b["start"], amp=0.04, period=1.0)
        icons.paste_icon(img, dimg, layout.CONTENT_CX, 780, scale=sc)
        rec(int(layout.CONTENT_CX - dimg.width * sc / 2),
            int(780 - dimg.height * sc / 2),
            int(layout.CONTENT_CX + dimg.width * sc / 2),
            int(780 + dimg.height * sc / 2), "countdown")
    elif kind == "answer":
        p = b["parts"][0]
        lt = t - b["start"]
        # checkmark tick-draw above the banner
        prog = icons.tick_progress(lt, 0.3)
        step = int(round(prog * 10))
        icons.paste_icon(img, CHECK_PARTIALS[step], layout.CONTENT_CX, 350)
        # answer banner, pop-in about its centre (300, 455)
        sc = icons.pop_scale(lt, 0.4)
        hw, hh = int(220 * sc), int(55 * sc)
        draw.rounded_rectangle([layout.CONTENT_CX - hw, 455 - hh,
                                layout.CONTENT_CX + hw, 455 + hh],
                               radius=max(4, int(24 * sc)), fill=GREEN)
        if lt > 0.05:
            lab = "ANSWER"
            draw_text_r(draw, lab, F_LABEL,
                        layout.CONTENT_CX - text_w(draw, lab, F_LABEL) // 2,
                        440, WHITE, "answer label")
        ans = sbeat["parts"][0]["answer"]
        ask_part = (SPEC_BEATS[bi - 2]["parts"][0]
                    if bi >= 2 and SPEC_BEATS[bi - 2].get("kind") == "ask"
                    else None)
        if ask_part is not None and "options" in ask_part:
            # Upgrades 1+3 (EXP-022): the reveal IS the option stack —
            # the correct option goes green, the rest go grey; the
            # spoken explanation is gone, replaced by a short on-screen
            # "why" line (<=10 words, one line) under the options. The
            # correct option is recorded as both "answer" and "option"
            # so the caption/answer and option/caption overlap pairs
            # both cover it. Compact rows (44 px + 10 gap) end at
            # y=726; the why line sits at y=740, clear of the
            # one-line caption whose top is y=788.
            correct = ask_part["correct"]
            y = 520
            for li, opt in enumerate(ask_part["options"]):
                if li == correct:
                    fill, tcol = GREEN, WHITE
                    chip_fill, chip_text = ACCENT, (20, 20, 30)
                else:
                    fill, tcol = (38, 38, 54), DIM
                    chip_fill, chip_text = (70, 70, 85), WHITE
                draw.rounded_rectangle([80, y, 520, y + 44], radius=14,
                                       fill=fill,
                                       outline=(96, 96, 120), width=2)
                cx, cy = 122, y + 22
                draw.ellipse([cx - 18, cy - 18, cx + 18, cy + 18],
                             fill=chip_fill)
                lbb = draw.textbbox((0, 0), "ABCD"[li], font=F_CHIP)
                draw.text((cx - (lbb[2] - lbb[0]) // 2 - lbb[0],
                           cy - (lbb[3] - lbb[1]) // 2 - lbb[1]),
                          "ABCD"[li], font=F_CHIP, fill=chip_text)
                obb = draw.textbbox((0, 0), opt, font=F_SMALL)
                draw.text((160, cy - (obb[3] - obb[1]) // 2 - obb[1]),
                          opt, font=F_SMALL, fill=tcol)
                if li == correct:
                    rec(80, y, 520, y + 44, "answer")
                rec(80, y, 520, y + 44, "option")
                y += 54
            why = sbeat["parts"][0].get("why", "")
            if why:
                wsize = 28
                wfont = F_SMALL
                wlines = wrap(draw, why, wfont, layout.CONTENT_MAX_W)
                while len(wlines) > 1 and wsize > 18:
                    wsize -= 2
                    wfont = load_font(wsize, False)
                    wlines = wrap(draw, why, wfont, layout.CONTENT_MAX_W)
                draw_lines_centered_r(draw, wlines, wfont,
                                      layout.CONTENT_CX, 740, 36, SOFT,
                                      "why")
        else:
            alines = wrap(draw, ans, F_ANS, layout.CONTENT_MAX_W)
            draw_lines_centered_r(draw, alines, F_ANS, layout.CONTENT_CX,
                                  540, 64, WHITE, "answer")
        # NOTE: no static explain text — the spoken explanation is shown
        # word-by-word in the caption band (see draw_caption).

    # Captions: only where the speech is NOT already on screen as large
    # text. Ask beats show the question/clues; think beats have no speech.
    if kind in ("intro", "answer", "outro", "step"):
        draw_caption(draw, t)
    return img


def main():
    wav = os.path.join(os.path.dirname(os.path.abspath(script_path)),
                       f"{spec['id']}-narration.wav")
    cmd = ["ffmpeg", "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "pipe:0",
           "-i", wav,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
           "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-shortest",
           "-movflags", "+faststart", out_path]
    t0 = time.time()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    violations = []
    for fi in range(TOTAL_FRAMES):
        img = frame_for(fi)
        passed, bad = layout.check_boxes(BOXES)
        if not passed:
            violations.append({"frame": fi, "t": round(fi / FPS, 3),
                               "violations": bad})
        proc.stdin.write(img.tobytes())
    _, err = proc.communicate()
    dt = time.time() - t0
    check = {"video": os.path.basename(out_path),
             "frames_checked": TOTAL_FRAMES,
             "frames_failed": len(violations),
             "passed": len(violations) == 0,
             "violations": violations[:20]}
    check_path = out_path.replace(".mp4", "-safezone.json")
    with open(check_path, "w") as f:
        json.dump(check, f, indent=2)
    print(f"frames_written={TOTAL_FRAMES} expected={TOTAL_FRAMES} "
          f"returncode={proc.returncode} render_time={dt:.1f}s", flush=True)
    print(f"safezone: checked {TOTAL_FRAMES} frames, "
          f"{len(violations)} failed -> "
          f"{'PASS' if not violations else 'FAIL'}", flush=True)
    if proc.returncode != 0:
        print(err.decode(errors="replace"), file=sys.stderr)
        sys.exit(1)
    print(f"wrote {out_path} ({os.path.getsize(out_path)} bytes)", flush=True)
    if violations:
        print("SAFEZONE FAIL — see", check_path, flush=True)
        sys.exit(2)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
