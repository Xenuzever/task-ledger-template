#!/usr/bin/env python3
"""Generate README_ja.md by translating README.md into Japanese.

Uses the Anthropic API. Requires the ANTHROPIC_API_KEY environment variable.
Preserves Markdown structure, badge URLs, links, code blocks, and file names.
If the API key is not set, exits without changing anything.
"""
import json
import os
import sys
import urllib.request

API_URL = "https://api.anthropic.com/v1/messages"
MODEL = os.environ.get("TRANSLATION_MODEL", "claude-haiku-4-5")

SYSTEM = (
    "You are a technical translator. Translate the given Markdown document "
    "from English to Japanese. Preserve all Markdown structure, headings, "
    "tables, badge image URLs, links, code blocks, and file names exactly. "
    "Do not add or remove content. Output only the translated Markdown."
)


def main() -> int:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY is not set; skipping translation.")
        return 0

    with open("README.md", encoding="utf-8") as f:
        source = f.read()

    body = json.dumps(
        {
            "model": MODEL,
            "max_tokens": 8000,
            "system": SYSTEM,
            "messages": [{"role": "user", "content": source}],
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        data = json.load(resp)

    translated = "".join(
        block.get("text", "") for block in data.get("content", []) if block.get("type") == "text"
    ).strip()
    if not translated:
        print("Translation returned empty content.", file=sys.stderr)
        return 1

    header = "<!-- This file is auto-generated from README.md. Do not edit directly. -->\n\n"
    with open("README_ja.md", "w", encoding="utf-8") as f:
        f.write(header + translated + "\n")
    print("README_ja.md generated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
