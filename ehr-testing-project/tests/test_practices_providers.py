"""
Author: Carol Deng
Project: EHR Testing Showcase
File: test_practices_providers.py
Purpose: Practice locations, provider enrollment, and directory search.
Note: Synthetic data only, no real PHI.
"""
import pytest


PRACTICES = [
    {"id": "PRAC01", "name": "Portland Family Medicine", "city": "Portland", "accepting_new": True},
    {"id": "PRAC02", "name": "Beaverton Pediatrics", "city": "Beaverton", "accepting_new": False},
]

PROVIDERS = [
    {"npi": "1234567893", "name": "SMITH^JOHN", "practice_id": "PRAC01", "specialty": "Family Medicine", "credentialed": True},
    {"npi": "9876543213", "name": "LEE^MARY", "practice_id": "PRAC02", "specialty": "Pediatrics", "credentialed": True},
    {"npi": "5555555555", "name": "DOE^ALEX", "practice_id": "PRAC01", "specialty": "Family Medicine", "credentialed": False},
]


def test_npi_unique_per_provider():
    npis = [p["npi"] for p in PROVIDERS]
    assert len(npis) == len(set(npis))


def test_every_provider_belongs_to_known_practice():
    practice_ids = {p["id"] for p in PRACTICES}
    assert all(p["practice_id"] in practice_ids for p in PROVIDERS)


def test_only_credentialed_providers_in_directory():
    directory = [p for p in PROVIDERS if p["credentialed"]]
    assert len(directory) == 2
    assert all(p["name"] != "DOE^ALEX" for p in directory)


def test_search_by_specialty():
    results = [p for p in PROVIDERS if p["specialty"] == "Pediatrics" and p["credentialed"]]
    assert [p["name"] for p in results] == ["LEE^MARY"]


def test_accepting_new_patients_filter():
    open_practices = [p["name"] for p in PRACTICES if p["accepting_new"]]
    assert open_practices == ["Portland Family Medicine"]


@pytest.mark.parametrize("city,expected", [("Portland", 1), ("Beaverton", 1), ("Salem", 0)])
def test_practices_by_city(city, expected):
    assert len([p for p in PRACTICES if p["city"] == city]) == expected
