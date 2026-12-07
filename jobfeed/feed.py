import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    seen, out = set(), []
    for j in jobs:
        k = tuple(" ".join(v.split()).lower() for v in (j["company"], j["title"], normalize_city(j["city"])))
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(filter(is_fresher, jobs))]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    if fresher_only:
        found = fresher_feed(jobs)
    else:
        found = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city:
        wanted = normalize_city(city).lower()
        found = [j for j in found if j["city"].lower() == wanted]
    if role_contains:
        text = role_contains.strip().lower()
        found = [j for j in found if text in j["title"].lower()]
    return sorted(found, key=lambda j: j["posted_on"], reverse=True)
