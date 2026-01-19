def dijkstra_shortest_path(source_vertex, destination_vertex, graph):
    """
    Calculate the shortest path between two vertices using Dijkstra's algorithm.
    """

    vertices = graph.get_vertices()
    dist = {v: float('inf') for v in vertices}
    dist[source_vertex] = 0
    previous = {v: None for v in vertices}

    unvisited = vertices.copy()

    while unvisited:
        current = min(unvisited, key=lambda v: dist[v])
        unvisited.remove(current)

        if current == destination_vertex:
            break

        for neighbor in graph.get_adjacent_vertices(current):
            edge = graph.get_edge(current, neighbor)
            weight = edge.value()

            new_dist = dist[current] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                previous[neighbor] = current


    path = []
    cur = destination_vertex
    while cur is not None:
        path.append(cur)
        cur = previous[cur]

    path.reverse()

    return (dist[destination_vertex], path)
