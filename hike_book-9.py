# === Stage 9: Текстовый поиск ===
# Project: HikeBook
def highlight(text, query):
    if not query:
        return text
    query = query.strip().lower()
    if not query:
        return text
    result = []
    last = 0
    for index, char in enumerate(text):
        if char.lower() == query[0]:
            window = text[max(0, index - 10):index + len(query) + 10]
            start = window.find(query, 0)
            if start != -1:
                segment = text[index:index + len(query)]
                if segment.lower() == query:
                    result.append(text[last:index])
                    result.append(segment)
                    last = index + len(query)
                    continue
    result.append(text[last:])
    return "".join(result)


def build_route_matches(route, query):
    if not query:
        return []
    query = query.strip().lower()
    if not query:
        return []
    matches = []
    if route.title and route.title.lower().find(query) != -1:
        matches.append("Title: " + highlight(route.title, query))
    if route.region and route.region.lower().find(query) != -1:
        matches.append("Region: " + highlight(route.region, query))
    if route.distance and route.distance.lower().find(query) != -1:
        matches.append("Distance: " + highlight(route.distance, query))
    if route.difficulty and route.difficulty.lower().find(query) != -1:
        matches.append("Difficulty: " + highlight(route.difficulty, query))
    return matches


def search_routes(routes, query):
    if not query:
        return []
    query = query.strip().lower()
    if not query:
        return []
    found = []
    for route in routes:
        matches = build_route_matches(route, query)
        if matches:
            found.append((route, matches))
    return found
