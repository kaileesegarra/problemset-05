from collections import deque
from heapq import heappush, heappop


def shortest_shortest_path(graph, source):
    """Return each vertex's minimum (path weight, number of edges)."""
    dist = {v: (float('inf'), float('inf')) for v in graph}
    for neighbors in graph.values():
        for v, weight in neighbors:
            dist.setdefault(v, (float('inf'), float('inf')))
    dist[source] = (0, 0)
    heap = [(0, 0, source)]

    while heap:
        weight, edges, u = heappop(heap)
        if (weight, edges) != dist[u]:
            continue
        for v, w in graph.get(u, ()):
            candidate = (weight + w, edges + 1)
            # Tuples compare weight first, then edge count to break ties.
            if candidate < dist[v]:
                dist[v] = candidate
                heappush(heap, (candidate[0], candidate[1], v))
    return dist
