# === Stage 11: Группировка ===
# Project: HikeBook
from collections import Counter


def group_hikes_by_region(hikes):
    """Group hikes by region and count the number of hikes in each region.

    Args:
        hikes: An iterable of hike dictionaries. Each hike must contain the
            keys 'title', 'region', 'distance' and 'difficulty'.

    Returns:
        A dictionary mapping each region to the number of hikes that belong
        to it. Regions are returned in the order they were first encountered.
    """
    counts = Counter()
    for hike in hikes:
        counts[hike['region']] += 1
    return dict(counts)


def summarize_by_region(hikes):
    """Group hikes by region and describe each group.

    Args:
        hikes: An iterable of hike dictionaries. Each hike must contain the
            keys 'title', 'region', 'distance' and 'difficulty'.

    Returns:
        A dictionary mapping each region to a summary dictionary with the
            total number of hikes, the total distance and the list of hike
            titles that belong to that region.
    """
    summary = {}
    for hike in hikes:
        region = hike['region']
        entry = summary.setdefault(region, {'count': 0, 'distance': 0.0, 'titles': []})
        entry['count'] += 1
        entry['distance'] += float(hike['distance'])
        entry['titles'].append(hike['title'])
    return summary


if __name__ == '__main__':
    sample = [
        {'title': 'Alps Loop', 'region': 'Europe', 'distance': 12.5, 'difficulty': 'hard'},
        {'title': 'Green Valley', 'region': 'Asia', 'distance': 8.0, 'difficulty': 'easy'},
        {'title': 'Pyrenees Trail', 'region': 'Europe', 'distance': 20.0, 'difficulty': 'hard'},
        {'title': 'Sakura Ridge', 'region': 'Asia', 'distance': 15.0, 'difficulty': 'medium'},
    ]

    grouped = group_hikes_by_region(sample)
    for region, count in grouped.items():
        print(f'Region: {region}, hikes: {count}')

    detailed = summarize_by_region(sample)
    for region, info in detailed.items():
        print(f'Region: {region}, hikes: {info["count"]}, '
              f'total distance: {info["distance"]:.1f} km')
