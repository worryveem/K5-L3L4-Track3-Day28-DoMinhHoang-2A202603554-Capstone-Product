"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}   # bỏ "không" khỏi từ đệm vì là chữ số 0
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN_PREFIX = re.compile(r"đê hát", re.I)
_TOK = re.compile(r"[^\s,.!?]+")


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    candidates: list[tuple[int, str, float, str]] = []

    for m in _WRITTEN.finditer(transcript):
        candidates.append((m.start(), f"DH-{m.group(2)}", 0.95, m.group(0)))

    low = transcript.lower()
    for pm in _SPOKEN_PREFIX.finditer(low):
        start = pm.start()
        after = pm.end()
        digits: list[str] = []
        last_end = after
        for tm in _TOK.finditer(low, after):
            tok = tm.group(0)
            if tok in WORD2DIGIT:
                digits.append(WORD2DIGIT[tok])
                last_end = tm.end()
            elif tok in FILLERS:
                last_end = tm.end()
                continue
            else:
                break
            if len(digits) == 3:
                break
        if len(digits) == 3:
            span = transcript[start:last_end]
            candidates.append((start, "DH-" + "".join(digits), 0.8, span))

    if candidates:
        candidates.sort(key=lambda c: c[0])
        _, oid, conf, span = candidates[-1]
        out.update(order_id=oid, confidence=conf, evidence=span, ask_back=False)
    return out
