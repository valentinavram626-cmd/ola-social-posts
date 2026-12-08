#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Alt text for a SOLO post frame, derived mechanically from the post itself.

`alt.py` was written for the retired four-card carousel: it keys off a
card's `type` field, which a solo post does not have, so `alt_for` returns
the generic fallback for every frame. A generic alt string on all 25 images
is the same defect as the null `mediaAltText` of 5 November 2026, so this
shim maps the solo fields onto the same _plain/_clip treatment instead of
leaving the gate standing on nothing.

    from alt_solo import alt_for_solo
    alt_for_solo(post)   # -> one string, <=120 chars, never empty
"""
import html, re

MAX = 120


def _plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", str(s or "")))).strip()


def _clip(s):
    if len(s) <= MAX:
        return s
    cut = s[:MAX].rsplit(" ", 1)[0].rstrip(" ,;:—-")
    return cut + "…"


def alt_for_solo(post):
    kind = post.get("kind")
    if kind == "joke":
        parts = [_plain(post.get("setup")), _plain(post.get("punch"))]
    elif kind == "quote":
        line, who = _plain(post.get("line")), _plain(post.get("attrib"))
        parts = [f"{line} — {who}" if who else line]
    else:
        parts = [_plain(post.get("hero")), _plain(post.get("sub"))]
    s = _clip(" ".join(p for p in parts if p))
    return s or "Ola Accountancy — Luton & Birmingham."
