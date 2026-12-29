#!/usr/bin/env python3
"""Checks intro/pages.json and packs it with its pictures, as base64, into one file for the game.
Usage: python3 pack.py [output file]     Needs nothing but Python."""
import base64, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOUNDS = ["bell", "click", "coin", "fine", "meow", "splash", "stomp", "throw", "whistle", "win"]      # those inside the app
MOST = 8_000_000                                                                                      # bytes: the game refuses more


def pack(folder):
    problems, pages = [], []
    data = json.load(open(os.path.join(folder, "pages.json"), encoding="utf-8"))
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    if data.get("format") != 1:
        problems.append("format must stay 1")
    if not isinstance(data.get("tagline"), str) or not data["tagline"]:
        problems.append("tagline is missing")
    if not data.get("pages"):
        problems.append("there are no pages")
    for i, p in enumerate(data.get("pages", []), 1):
        say = lambda t: problems.append(f"page {i}: {t}")
        for k in set(p) - {"who", "words", "edge", "sound", "layers"}:
            say(f"unknown entry {k}")
        if not isinstance(p.get("words"), str) or not 1 <= len(p["words"]) <= 110:
            say("words must have 1 to 110 characters")
        if "who" in p and not (isinstance(p["who"], str) and 1 <= len(p["who"]) <= 20):
            say("who must have 1 to 20 characters")
        if not re.fullmatch("[0-9a-f]{6}", str(p.get("edge"))):
            say('edge must be a colour like "f3c75c"')
        if "sound" in p and p["sound"] not in SOUNDS:
            say(f"sound must be one of {', '.join(SOUNDS)}")
        layers = []
        for l in p.get("layers") or [{}]:
            if set(l) == {"picture"}:
                path = os.path.join(folder, "pictures", os.path.basename(l["picture"]))
                png = open(path, "rb").read() if os.path.exists(path) else b""
                size = (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big"))
                if png[:8] != b"\x89PNG\r\n\x1a\n":
                    say(f"there is no PNG {l['picture']}"); continue
                if size != (1170, 1680):
                    say(f"{l['picture']} is {size[0]} x {size[1]}, and must be 1170 x 1680")
                layers.append({"image": base64.b64encode(png).decode()})
            elif set(l) == {"tony"} and set(l["tony"]) == {"x", "y", "scale", "armL", "armR"} and all(map(number, l["tony"].values())):
                layers.append(l)
            else:
                say("a layer is either a picture, or tony with x, y, scale, armL and armR")
        pages.append({**p, "layers": layers})
    text = json.dumps({**data, "pages": pages}, ensure_ascii=False, separators=(",", ":"))
    if len(text.encode()) > MOST:
        problems.append(f"too large: {len(text.encode())} bytes, and the most is {MOST}")
    return problems, text


if __name__ == "__main__":
    problems, text = pack(os.path.join(HERE, "intro"))
    if problems:
        sys.exit("\n".join(problems))
    if len(sys.argv) > 1:
        os.makedirs(os.path.dirname(os.path.abspath(sys.argv[1])), exist_ok=True)
        open(sys.argv[1], "w", encoding="utf-8").write(text)
    print(f"No mistakes. {len(json.loads(text)['pages'])} pages, {len(text.encode()) // 1000} kB")
