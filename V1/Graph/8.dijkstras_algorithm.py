# Design and implement Dijkstra's algorithm which allows us to find the shortest path between any two vertices of a graph in Time Complexity O(Edge Log(Vertices)) Asked in : Google, Uber, Facebook

import sys
import heapq

# from numpy import Inf




def dijkstra(graph, start):
    vertices = len(graph)

    # initialize all node distances as infinite
    dist_frm_src = [sys.maxsize for _ in range(vertices)]

    # set the distance of starting node as 0
    dist_frm_src[start] = 0

    # create a list that indicates if a node is visited or not
    visited = [False for _ in range(vertices)]

    # creating a priority queue
    pqueue = [(0, start)]

    # this while will run till there is some node to process
    while pqueue:
        # we don't need the current node distance so use '_' as a variable for it.
        _, vert_u = heapq.heappop(pqueue)

        # skip the node if it is visited
        if not visited[vert_u]:
            # set the current node as visited i.e True
            visited[vert_u] = True

            for vert_v, edge_dist in graph[vert_u]:
                if dist_frm_src[vert_u] + edge_dist < dist_frm_src[vert_v]:
                    dist_frm_src[vert_v] = dist_frm_src[vert_u] + edge_dist
                    heapq.heappush(pqueue, (dist_frm_src[vert_v], vert_v))

    return dist_frm_src


graph = {
    0: [(1, 1)],
    1: [(0, 1), (2, 2), (3, 3)],
    2: [(1, 2), (3, 1), (4, 5)],
    3: [(1, 3), (2, 1), (4, 1)],
    4: [(2, 5), (3, 1)],
}

vertices = [[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]
edges = [[0, 3, 4, 0], [0, 0, 0.5, 0], [0, 0, 0, 1], [0, 0, 0, 0]]


# print(dijkstra(graph, 0))


def dijkstra2(vertices, edges, start):
    graph = {}
    for i in range(len(vertices)):
        for j in range(len(vertices[0])):
            if vertices[i][j] == 1:
                graph.setdefault(i, []).append((j, edges[i][j]))
    # print(graph)
    dist_fsrc = [(-1, sys.maxsize) for i in range(len(vertices))]
    dist_fsrc[start] = (0, 0)

    pqueue = [(0, start)]

    visited = [False for i in range(len(vertices))]

    while pqueue:
        dist_frm_src_u, vert_u = heapq.heappop(pqueue)
        # print(vert_u)
        # print(visited[vert_u])
        if not visited[vert_u]:
            visited[vert_u] = True

            for child in graph[vert_u]:
                vrt_v, edge_dist_v = child

                if not visited[vrt_v]:
                    if dist_frm_src_u + edge_dist_v < dist_fsrc[vrt_v][1]:
                        dist_fsrc[vrt_v] = vert_u, dist_frm_src_u + edge_dist_v
                        heapq.heappush(pqueue, (dist_fsrc[vrt_v][1], vrt_v))
                        # print(dist_fsrc)
                        # print(pqueue)

    return dist_fsrc



vertices1 = [
    [0, 1, 0, 0, 0],
    [1, 0, 1, 1, 0],
    [0, 1, 0, 1, 1],
    [0, 1, 1, 0, 1],
    [0, 0, 1, 1, 0],
]
edges1 = [
    [0, 1, 0, 0, 0],
    [1, 0, 2, 3, 0],
    [0, 2, 0, 1, 5],
    [0, 3, 1, 0, 1],
    [0, 0, 5, 1, 0],
]


vertices2 = [[0, 1, 1, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
            [0, 0, 0, 0]]
edges2 =  [[0, 3, 4, 0],
          [0, 0, 0.5, 0],
          [0, 0, 0, 1],
          [0, 0, 0, 0]]

print(dijkstra2(vertices2, edges2, 0))
