"""Keep identities and references out of assistance and review output."""

import html
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote

ROSTER = Path(__file__).resolve().parent.parent / "references" / "reviewers.json"


def protected():
    return set(json.loads(ROSTER.read_text(encoding="utf-8")))


def contains_identity(value, names):
    text = unicodedata.normalize("NFKC", html.unescape(unquote(value))).casefold()
    if re.search(r"@|#\s*\d|(?:https?:|mailto:|www\.|github\.com|githubusercontent\.com)"
                 r"|(?:^|\s)u/[\w-]+|[-\w.]+/[-\w.]+#|\]\s*\(|<[^>]*?://|\\[ux][a-f0-9]{2}", text):
        return True
    if any(unicodedata.category(c) in ("Cf", "Cs", "Co") or
           (unicodedata.category(c) == "Cc" and c not in "\n\t") for c in text):
        return True
    # Compare complete tokens, including split and punctuated variants.
    tokens = re.findall(r"[^\W_]+", text)
    blocked = {"".join(re.findall(r"[^\W_]+", name.casefold())) for name in names} - {""}
    return any("".join(tokens[i:i+width]) in blocked
               for width in range(1, 5) for i in range(len(tokens) - width + 1))


def check_comment(value, names):
    return not (contains_identity(value, names) or re.search(
        r"(?i)\b(?:according to|credit(?:s|ed)?|thanks? to|authored by|signed.off.by|reviewed by|"
        r"maintainer|reviewer|username|github|asked by|suggested by|requested by|"
        r"person|nickname|contact|tagged|shout.out|pr.review)\b", value))
