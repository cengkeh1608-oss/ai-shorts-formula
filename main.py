"""Best AI Shorts Formula entry: writes the formula text to entry.txt."""

import os

ENTRY = (
    "0-2s alarm06:00 +$47 digit blur; 'I slept. It farmed.' Loop digit@27s. "
    "Caps karaoke MontXB72 low3rd,times+money yellow. "
    "2-7 setup;7-18 2:00/3:30/5:00+rehook7s/14s;18-24 glitch;24-27 reveal;"
    "27-30 frame1 'double/dead?' Veo3+ElevenLabs.95x+CapCut cut1.2s. "
    "Alarm/skin/balance carry."
)


def main():
    # Gate: entry.txt must be UTF-8 text of 1..280 characters.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
