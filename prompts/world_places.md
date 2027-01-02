# Add a country or city to the hospital map

Paste this into an AI coding assistant, with the region filled in. The result goes into [`data/world/`](../data/world/README.md).

---

Find the hospitals and clinics in **[region]**, whether or not they work with AI, and say which clinical decisions each one faces.

**Cover it fairly.** Capital and smaller cities, public and private, rich and poor areas. Teaching, community, children's, cancer, rehabilitation and mental health hospitals, primary care, and big clinic networks. For a large city, aim for every hospital and its main departments.

**Search in this order.** ClinicalTrials.gov by city, then by hospital name. PubMed by affiliation, with words for AI and for each decision. Open facility lists from governments. Then each hospital's own pages. Use local languages.

**For each place, fill the columns of `places.csv`.** Name, group, kind, city, region, country, position, specialties (from `data/coverage.csv`), AI status, what the AI does, its source, up to three decisions, the evidence they fit, its source, the record system, the official page, and the date you looked.

**For each department or program, fill `departments.csv`.**

**Rules**
- Never invent. Blank beats a guess. Every claim needs the page or paper it came from.
- *Using AI in care* only when a source says it runs in care. A paper by its staff is *Studying AI*. Say which.
- *None found* means you looked and found nothing. Search a large place by name before you write it.
- No person's name, email or phone number. Teams and departments are fine.
- Positions: GeoNames (CC BY 4.0) for the city, or a list whose licence you have read.
- Contact nobody. Sign up for nothing.
- Check your 20 most important rows a second time at their source.

Then run `python scripts/build_world.py`. It refuses rows with no source, unknown specialties, and anything that looks like an email.
