from jobfeed.feed import search

def job(title, city, experience, posted_on):
    return {"company": "Acme", "title": title, "city": city, "experience": experience, "posted_on": posted_on}

JOBS = [
    job("Data Analyst", "bangalore", "0-2 yrs", "2026-11-01"),
    job("Business Analyst", "Bengaluru", "Fresher", "2026-11-05"),
    job("Senior Analyst", "Bengaluru", "5+ years", "2026-11-09"),
    job("Designer", "Pune", "Fresher", "2026-11-03"),
]

def titles(found):
    return [j["title"] for j in found]

def test_filters_and_sorts_newest_first():
    assert titles(search(JOBS, city="BANGALORE", role_contains="analyst")) == ["Business Analyst", "Data Analyst"]

def test_fresher_only_false_includes_everyone():
    assert titles(search(JOBS, fresher_only=False))[0] == "Senior Analyst"
    assert len(search(JOBS, fresher_only=False)) == 4
