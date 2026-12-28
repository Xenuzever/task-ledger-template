#!/usr/bin/env python3
"""Generate README_ja.md by translating README.md into Japanese.

Uses Argos Translate (open source, offline, free). No API key, no paid service.

Setup:
    pip install argostranslate
    python3 -c "import argostranslate.package; argostranslate.package.update_package_index(); \
        p=[x for x in argostranslate.package.get_available_packages() if x.from_code=='en' and x.to_code=='ja'][0]; \
        argostranslate.package.install_from_path(p.download())"

Markdown structure is protected: fenced code blocks, inline code, URLs,
badge lines, and the language-switch link are never sent to the translator.
"""
import re
import sys

PROTECT_PATTERNS = [
    re.compile(r"```.*?```", re.DOTALL),          # fenced code blocks
    re.compile(r"`[^`]*`"),                        # inline code
    re.compile(r"!\[[^\]]*\]\([^)]*\)"),           # images / badges
    re.compile(r"https?://\S+"),                   # bare URLs
]

LANG_LINK_EN = "[日本語](README_ja.md)"
LANG_LINK_JA = "[English](README.md)"


def protect(text, store):
    def repl(m):
        store.append(m.group(0))
        return f"\u0000{len(store) - 1}\u0000"

    for pat in PROTECT_PATTERNS:
        text = pat.sub(repl, text)
    return text


def restore(text, store):
    for i, chunk in enumerate(store):
        text = text.replace(f"\u0000{i}\u0000", chunk)
    return text


def main() -> int:
    try:
        import argostranslate.translate as at
    except ImportError:
        print("argostranslate is not installed. See the docstring for setup.", file=sys.stderr)
        return 1

    with open("README.md", encoding="utf-8") as f:
        source = f.read()

    out_lines = []
    for line in source.splitlines():
        stripped = line.strip()
        if stripped == LANG_LINK_EN:
            out_lines.append(LANG_LINK_JA)
            continue
        if not stripped or stripped.startswith("|") and "---" in stripped:
            out_lines.append(line)
            continue
        store = []
        protected = protect(line, store)
        translated = at.translate(protected, "en", "ja")
        out_lines.append(restore(translated, store))

    header = "<!-- This file is auto-generated from README.md. Do not edit directly. -->\n\n"
    with open("README_ja.md", "w", encoding="utf-8") as f:
        f.write(header + "\n".join(out_lines).strip() + "\n")
    print("README_ja.md generated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
