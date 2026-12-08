
"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",
    "gurgaon": "Gurugram",
    "gurugram": "Gurugram",
    "delhi": "New Delhi",
    "new delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city names and handle case differences."""
    if not city:
        return ""

    c = " ".join(city.strip().split())
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Return the smallest number of years a post accepts."""
    if not experience:
        return None

    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+(?:\.\d+)?", e)

    if not nums:
        return None

    return min(float(n) for n in nums)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts, ignoring case and whitespace differences."""
    seen = set()
    out = []

    for j in jobs:
        company = " ".join(j.get("company", "").split()).casefold()
        title = " ".join(j.get("title", "").split()).casefold()
        city = normalize_city(j.get("city", "")).casefold()

        key = (company, title, city)

        if key not in seen:
            seen.add(key)
            out.append(j)

    return out


def fresher_feed(jobs):
    """Return cleaned jobs suitable for freshers."""
    return [
        dict(j, city=normalize_city(j.get("city", "")))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role, and fresher eligibility."""
    results = dedupe(jobs)

    if fresher_only:
        results = [job for job in results if is_fresher(job)]

    if city:
        target_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if normalize_city(job.get("city", "")).casefold() == target_city
        ]

    if role_contains:
        query = role_contains.strip().casefold()
        results = [
            job for job in results
            if query in job.get("title", "").casefold()
        ]

    # Sort newest first. ISO dates (YYYY-MM-DD) sort correctly as strings.
    results.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in results
    ]
