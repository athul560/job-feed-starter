# Notes

- **What broke:** `normalize_city` checked `CITY_ALIASES` before lowercasing (`"Bangalore"` missed `"bangalore"`), `min_years` used `nums[-1]` (picking max years instead of min, dropping `"0-2 yrs"` and `"1-3 years"`), and `dedupe` used raw case-sensitive `(company, title, city)` strings.
- **What changed:** Lowercased/stripped `city` in `normalize_city`, changed `min_years` to `min(int(n) for n in nums)`, normalized company/title/city in `dedupe`, added `encoding="utf-8"` in `load`, and added `search()` sorted newest first.
- **Backend & Frontend:** Added Flask `GET /jobs` in `app.py` and a mobile-first `index.html` with city filter, role search, and static `data/jobs.json` fallback.
- **Thrown away:** Replaced `nums[-1]` max-year parsing and raw case-sensitive deduplication keys.
