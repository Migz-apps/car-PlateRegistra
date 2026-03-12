import re

# Regex pattern for Rwandan plates: 3 Letters, 3 Digits, 1 Letter (e.g., RAH972U)
PLATE_RE = re.compile(r'[A-Z]{3}[0-9]{3}[A-Z]')

def extract_valid_plate(raw_text):
    if not raw_text:
        return None
    # Find a match within the raw text
    match = PLATE_RE.search(raw_text.upper())
    if match:
        return match.group(0)
    return None