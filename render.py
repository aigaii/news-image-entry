#!/usr/bin/env python3
"""Render the 3 December 2026 world-news summary image (1024x1024 PNG).

Editorial front-page layout. All content is fixed in this file: no network,
no randomness, no timestamps in the output -> the rendered bytes are stable.
Run: python3 render.py  (writes assets/entry.png)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

W, H = 1024, 1024
MARGIN = 40
CW = W - 2 * MARGIN  # 944 content width

PAPER = (251, 248, 241)      # warm ivory
INK = (20, 33, 61)           # deep navy
RED = (185, 28, 28)          # accent red
BODY = (38, 38, 38)
MUTED = (107, 114, 128)
CARD = (255, 255, 255)
BORDER = (227, 221, 208)
GOLD = (245, 197, 24)

F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_tracked(draw, cx, y, text, fnt, fill, tracking=4):
    """Draw centred, letter-spaced caps text; returns its width."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking
    return total


def text_center(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- Masthead ----------
    y = 30
    draw_tracked(d, W // 2, y, "WORLD NEWS", font(F_SANS_B, 26), RED, tracking=8)
    y = 62
    text_center(d, W // 2, y, "The World Today", font(F_SERIF_B, 74), INK)
    y = 148
    draw_tracked(d, W // 2, y, "THURSDAY, 3 DECEMBER 2026",
                 font(F_SANS_B, 23), MUTED, tracking=5)
    # double rule
    d.line([(MARGIN, 188), (W - MARGIN, 188)], fill=INK, width=3)
    d.line([(MARGIN, 196), (W - MARGIN, 196)], fill=INK, width=1)

    # ---------- Hero story ----------
    hy = 216
    tag = "AI SAFETY"
    tag_font = font(F_SANS_B, 20)
    tw = d.textlength(tag, font=tag_font) + 28
    d.rounded_rectangle([MARGIN, hy, MARGIN + tw, hy + 30], radius=4, fill=RED)
    text_center(d, MARGIN + tw / 2, hy + 5, tag, tag_font, (255, 255, 255))

    hero_head = "OpenAI\u2019s GPT-6.2 Astra cracks Britain\u2019s toughest cyber range"
    hf = font(F_SERIF_B, 47)
    lines = wrap(d, hero_head, hf, CW)
    ly = hy + 46
    for ln in lines:
        d.text((MARGIN, ly), ln, font=hf, fill=INK)
        ly += 56
    hero_sum = ("The UK AI Security Institute\u2019s hardest test network fell 12 times out of 12 "
                "\u2014 fastest in 5 hours 18 minutes, for about $50 a run.")
    sf = font(F_SANS, 24)
    ly += 6
    for ln in wrap(d, hero_sum, sf, CW):
        d.text((MARGIN, ly), ln, font=sf, fill=BODY)
        ly += 32
    # stat strip
    ly += 12
    stats = "12 OF 12 ATTEMPTS SUCCEEDED   \u00b7   FASTEST IN 5H 18M   \u00b7   ABOUT $50 A RUN"
    draw_tracked(d, W // 2, ly, stats, font(F_SANS_B, 20), RED, tracking=2)

    d.line([(MARGIN, 484), (W - MARGIN, 484)], fill=BORDER, width=1)

    # ---------- Grid: 2 cols x 3 rows ----------
    stories = [
        ("BUSINESS",
         "Jeff Dean\u2019s Discovery Loop raises $1.2B seed",
         "One of the largest seed rounds ever, to fund AI-accelerated science."),
        ("AI",
         "Google ships Gemini 4 Live",
         "Real-time voice AI answers in 0.39 seconds; live translation in 70+ languages."),
        ("SECURITY",
         "Perplexity repels a two-week AI hacker",
         "48,000 requests in 13 minutes hunting cloud keys \u2014 blocked. Two other firms fell."),
        ("REGULATION",
         "EU AI Act grace period ends",
         "AI-content labelling is now mandatory; deepfake bans carry fines up to 7%."),
        ("LAW",
         "AI copyright case nears the Supreme Court",
         "The appeals court refused to rehear Thomson Reuters v. Ross."),
        ("WORLD",
         "Hormuz tensions rise as US sinks boat",
         "US forces destroyed an Iranian drone boat laying mines; Brent crude near $93."),
    ]
    gap = 14
    card_w = (CW - gap) // 2
    card_h = 154
    gx, gy = MARGIN, 500
    tag_f = font(F_SANS_B, 17)
    head_f = font(F_SERIF_B, 26)
    sum_f = font(F_SANS, 19)
    for i, (tag, head, summ) in enumerate(stories):
        cx = gx + (i % 2) * (card_w + gap)
        cy = gy + (i // 2) * (card_h + gap)
        d.rectangle([cx, cy, cx + card_w, cy + card_h], fill=CARD, outline=BORDER, width=1)
        px, py = cx + 18, cy + 12
        draw_tracked(d, px + d.textlength(tag, font=tag_f) / 2, py, tag, tag_f, RED, tracking=3)
        py += 25
        head_lines = wrap(d, head, head_f, card_w - 36)[:2]
        assert len(wrap(d, head, head_f, card_w - 36)) <= 2, f"headline too long: {head}"
        for ln in head_lines:
            d.text((px, py), ln, font=head_f, fill=INK)
            py += 30
        py += 2
        sum_lines = wrap(d, summ, sum_f, card_w - 36)[:2]
        assert len(wrap(d, summ, sum_f, card_w - 36)) <= 2, f"summary too long: {summ}"
        for ln in sum_lines:
            d.text((px, py), ln, font=sum_f, fill=BODY)
            py += 23
        assert py <= cy + card_h - 6, f"card {tag} overflows: bottom {py} vs {cy + card_h - 6}"

    # ---------- Footer ----------
    fy = 998
    text_center(d, W // 2, fy,
                "Sources: Reuters  \u00b7  AISI  \u00b7  Google  \u00b7  Perplexity  \u00b7  EU",
                font(F_SANS, 17), MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
