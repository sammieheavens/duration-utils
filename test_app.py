import pytest
from app import slugify, parse_duration

def test_slugify_basic():
  assert slugify("Hello World") == "hello-world"

def test_slugify_punctuation():
  assert slugify("Ship it, now!") == "ship-it-now"

def test_slugify_trims_spaces():
  assert slugify(" Team Notes ") == "team-notes"

def test_duration_hours_and_minutes():
  assert parse_duration("1h30m") == 90

def test_duration_minutes_only():
  assert parse_duration("45m") == 45

def test_duration_hours_only():
  assert parse_duration("2h") == 120

def test_duration_rejects_text():
  with pytest.raises(ValueError):
    parse_duration("abc")

def test_duration_rejects_empty():
  with pytest.raises(ValueError):
    parse_duration("")
