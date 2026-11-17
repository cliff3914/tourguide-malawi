import numpy as np


def cosine_similarity_score(vec_a, vec_b):
    """Pure-Python cosine similarity. No scipy needed."""
    a = np.array(vec_a, dtype=float)
    b = np.array(vec_b, dtype=float)
    denom = (np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def recommend_destinations(user_vector, budget=None, region=None, location_type=None, top_n=5):
    """
    Rank all destinations by cosine similarity to the user's preference vector.
    Optionally filter by budget, region, and location_type.
    """
    from .models import Destination

    qs = Destination.objects.all()
    if budget:
        qs = qs.filter(budget=budget)
    if region:
        qs = qs.filter(region=region)
    if location_type:  # <-- NEW LINE
        qs = qs.filter(location_type=location_type) # <-- NEW LINE

    destinations = list(qs)
    if not destinations:
        return []

    user_vec = np.array(user_vector, dtype=float)
    results = []

    for dest in destinations:
        dest_vec = np.array(dest.feature_vector(), dtype=float)
        score = cosine_similarity_score(user_vec, dest_vec)
        results.append((dest, score))

    results.sort(key=lambda x: x[1], reverse=True)
    return results[:top_n]