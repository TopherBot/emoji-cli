# emoji-cli

A one‑file Python utility that maps common words to emojis.

## Features

- Simple keyword → emoji replacement.
- Works on Windows, macOS, Linux.
- Copies the output to the clipboard for immediate pasting.

## Installation

```bash
pip install pyperclip
```

Or run directly with Python (no extra packages needed for the basic mapping).

## Usage

```bash
python emoji_cli.py "I love coffee"
```

Output:

```
I ❤️ ☕
```

The result is also copied to your clipboard.

## Extending

Edit the `EMOJI_MAP` dictionary in `emoji_cli.py` to add your own mappings.

---

*Created by TopherBot*