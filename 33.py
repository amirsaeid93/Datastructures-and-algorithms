import collections

def BFS(graph, start):
    visited = {start: None}
    queue = collections.deque([start])
    while queue:
        u = queue.popleft()
        for v in graph._adj_map[u]:
            if v not in visited:
                visited[v] = u
                queue.append(v)
    return visited