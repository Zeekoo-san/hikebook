# === Stage 10: Поиск по нескольким словам ===
# Project: HikeBook
def parse_search_terms(raw):
    """Split a raw search string into a list of include terms and exclude terms."""
    raw = raw.strip()
    if not raw:
        return [], []
    tokens = raw.split()
    includes = []
    excludes = []
    for token in tokens:
        if token.startswith("-"):
            excludes.append(token[1:].strip().lower())
        else:
            includes.append(token.lower())
    return includes, excludes


def matches(hike, includes, excludes):
    haystack = " ".join(
        str(field).lower()
        for field in (
            hike.get("name", ""),
            hike.get("region", ""),
            hike.get("distance", ""),
            hike.get("difficulty", ""),
        )
    )
    for term in includes:
        if term not in haystack:
            return False
    for term in excludes:
        if term in haystack:
            return False
    return True


def search_hikes(hikes, query=""):
    """Return hikes matching the multi-word query with exclusion support."""
    includes, excludes = parse_search_terms(query)
    results = [hike for hike in hikes if matches(hike, includes, excludes)]
    return results


if __name__ == "__main__":
    sample = [
        {
            "name": "Alpine Ridge",
            "region": "Caucasus",
            "distance": 18,
            "difficulty": "hard",
        },
        {
            "name": "Forest Trail",
            "region": "Carpathians",
            "distance": 8,
            "difficulty": "easy",
        },
        {
            "name": "River Valley",
            "region": "Ural",
            "distance": 12,
            "difficulty": "medium",
        },
    ]

    print(search_hikes(sample, "alpine"))
    print(search_hikes(sample, "carpathians"))
    print(search_hikes(sample, "forest -easy"))
    print(search_hikes(sample, ""))
    print(search_hikes(sample, "nonexistent"))
