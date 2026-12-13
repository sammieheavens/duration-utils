import re

def slugify(title):
  text = title.strip().lower()
  text = re.sub(r"[^a-z0-9]+", "-", text)
  return text.strip("-")

def parse_duration(text):
  match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?", text.strip())
  if not match or not any(match.groups()):
    raise ValueError(f"invalid duration: {text!r}")
  hours = int(match.group(1) or 0)
  minutes = int(match.group(2) or 0)
  return hours * 60 + minutes
