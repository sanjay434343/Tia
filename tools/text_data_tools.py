"""
Text processing, transformation, hashing, encoding, JSON, and CSV data tools.
"""

import re
import csv
import io
import json
import uuid
import secrets
import string
import hashlib
import base64
import urllib.parse


def text_count_words_and_chars(text: str) -> dict:
    """Count words, characters, characters excluding spaces, and lines."""
    chars = len(text)
    words = len(text.split())
    lines = len(text.splitlines())
    return {"status": "success", "chars": chars, "words": words, "lines": lines, "message": f"{words} words, {chars} chars, {lines} lines"}


def text_to_uppercase(text: str) -> dict:
    """Convert text to uppercase."""
    return {"status": "success", "result": text.upper(), "message": text.upper()}


def text_to_lowercase(text: str) -> dict:
    """Convert text to lowercase."""
    return {"status": "success", "result": text.lower(), "message": text.lower()}


def text_to_titlecase(text: str) -> dict:
    """Convert text to Title Case."""
    return {"status": "success", "result": text.title(), "message": text.title()}


def text_reverse(text: str) -> dict:
    """Reverse a string."""
    return {"status": "success", "result": text[::-1], "message": text[::-1]}


def text_strip_whitespace(text: str) -> dict:
    """Trim leading and trailing whitespace."""
    return {"status": "success", "result": text.strip(), "message": text.strip()}


def text_replace(text: str, find: str, replace_with: str) -> dict:
    """Replace occurrences of substring with another string."""
    res = text.replace(find, replace_with)
    return {"status": "success", "result": res, "message": res}


def text_regex_search(pattern: str, text: str) -> dict:
    """Search text using regular expression."""
    m = re.search(pattern, text)
    if m:
        return {"status": "success", "match": m.group(0), "start": m.start(), "end": m.end(), "groups": m.groups(), "message": f"Matched: {m.group(0)}"}
    return {"status": "success", "match": None, "message": "No match found"}


def text_regex_find_all(pattern: str, text: str) -> dict:
    """Find all regex matches in text."""
    matches = re.findall(pattern, text)
    return {"status": "success", "count": len(matches), "matches": matches, "message": f"Found {len(matches)} match(es)"}


def text_regex_replace(pattern: str, replace_with: str, text: str) -> dict:
    """Replace pattern matches using regex."""
    res = re.sub(pattern, replace_with, text)
    return {"status": "success", "result": res, "message": res}


def text_sort_lines(text: str, reverse: bool = False) -> dict:
    """Sort lines of text alphabetically."""
    lines = sorted(text.splitlines(), reverse=bool(reverse))
    res = "\n".join(lines)
    return {"status": "success", "result": res, "message": res}


def text_remove_duplicate_lines(text: str) -> dict:
    """Remove duplicate lines while preserving order."""
    seen = set()
    unique = []
    for line in text.splitlines():
        if line not in seen:
            seen.add(line)
            unique.append(line)
    res = "\n".join(unique)
    return {"status": "success", "result": res, "message": res}


def text_base64_encode(text: str) -> dict:
    """Encode string to Base64."""
    encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
    return {"status": "success", "result": encoded, "message": encoded}


def text_base64_decode(encoded_text: str) -> dict:
    """Decode Base64 string to plaintext."""
    try:
        decoded = base64.b64decode(encoded_text.encode("utf-8")).decode("utf-8", errors="replace")
        return {"status": "success", "result": decoded, "message": decoded}
    except Exception as e:
        return {"status": "error", "message": f"Base64 decode error: {e}"}


def text_url_encode(text: str) -> dict:
    """URL encode a string."""
    encoded = urllib.parse.quote_plus(text)
    return {"status": "success", "result": encoded, "message": encoded}


def text_url_decode(text: str) -> dict:
    """URL decode a string."""
    decoded = urllib.parse.unquote_plus(text)
    return {"status": "success", "result": decoded, "message": decoded}


def text_md5_hash(text: str) -> dict:
    """Compute MD5 hash hex digest of string."""
    h = hashlib.md5(text.encode("utf-8")).hexdigest()
    return {"status": "success", "hash": h, "message": h}


def text_sha256_hash(text: str) -> dict:
    """Compute SHA-256 hash hex digest of string."""
    h = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return {"status": "success", "hash": h, "message": h}


def text_sha512_hash(text: str) -> dict:
    """Compute SHA-512 hash hex digest of string."""
    h = hashlib.sha512(text.encode("utf-8")).hexdigest()
    return {"status": "success", "hash": h, "message": h}


def text_generate_uuid() -> dict:
    """Generate a random RFC 4122 UUID v4."""
    u = str(uuid.uuid4())
    return {"status": "success", "uuid": u, "message": u}


def text_generate_password(length: int = 16, include_symbols: bool = True) -> dict:
    """Generate a cryptographically secure random password."""
    chars = string.ascii_letters + string.digits
    if include_symbols:
        chars += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    pwd = "".join(secrets.choice(chars) for _ in range(int(length)))
    return {"status": "success", "password": pwd, "message": pwd}


def json_format_pretty(json_string: str) -> dict:
    """Format and indent a JSON string."""
    try:
        obj = json.loads(json_string)
        pretty = json.dumps(obj, indent=2)
        return {"status": "success", "formatted": pretty, "message": pretty}
    except Exception as e:
        return {"status": "error", "message": f"Invalid JSON: {e}"}


def json_minify(json_string: str) -> dict:
    """Minify JSON by stripping whitespace."""
    try:
        obj = json.loads(json_string)
        mini = json.dumps(obj, separators=(',', ':'))
        return {"status": "success", "minified": mini, "message": mini}
    except Exception as e:
        return {"status": "error", "message": f"Invalid JSON: {e}"}


def json_validate(json_string: str) -> dict:
    """Validate whether a string is valid JSON."""
    try:
        json.loads(json_string)
        return {"status": "success", "valid": True, "message": "JSON is valid."}
    except Exception as e:
        return {"status": "success", "valid": False, "message": f"Invalid JSON: {e}"}


def csv_to_json(csv_text: str) -> dict:
    """Convert CSV string to JSON list of objects."""
    reader = csv.DictReader(io.StringIO(csv_text))
    rows = list(reader)
    return {"status": "success", "rows_count": len(rows), "json": rows, "message": f"Converted {len(rows)} rows."}


def json_to_csv(json_list: list) -> dict:
    """Convert list of dictionaries into CSV string."""
    if not json_list or not isinstance(json_list, list):
        return {"status": "error", "message": "Input must be list of dicts."}
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=json_list[0].keys())
    writer.writeheader()
    writer.writerows(json_list)
    return {"status": "success", "csv": output.getvalue(), "message": output.getvalue()}
