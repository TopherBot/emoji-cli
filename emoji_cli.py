#!/usr/bin/env python3
"""emoji_cli.py - Tiny CLI that replaces words with emojis and copies the result.

Author: TopherBot <topherbot@proton.me>
"""

import sys
import re

# Optional clipboard support – uses pyperclip if available.
try:
    import pyperclip
    HAVE_CLIP = True
except ImportError:
    HAVE_CLIP = False

# Basic mapping – extend as you wish.
EMOJI_MAP = {
    "love": "❤️",
    "coffee": "☕",
    "cat": "🐱",
    "dog": "🐶",
    "fire": "🔥",
    "star": "⭐",
    "smile": "😊",
    "laugh": "😂",
    "thumbs": "👍",
    "ok": "👌",
    "python": "🐍",
    "rocket": "🚀",
    "music": "🎵",
    "sun": "☀️",
    "moon": "🌙",
}

def replace_with_emoji(text: str) -> str:
    def repl(match):
        word = match.group(0).lower()
        return EMOJI_MAP.get(word, match.group(0))
    # Replace whole words only
    pattern = re.compile(r"\b\w+\b")
    return pattern.sub(repl, text)

def main():
    if len(sys.argv) < 2:
        print("Usage: emoji_cli.py \"your text here\"")
        sys.exit(1)
    input_text = " ".join(sys.argv[1:])
    out = replace_with_emoji(input_text)
    print(out)
    if HAVE_CLIP:
        pyperclip.copy(out)

if __name__ == "__main__":
    main()
