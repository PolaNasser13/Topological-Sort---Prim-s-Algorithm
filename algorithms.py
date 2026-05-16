import heapq
from collections import deque


def computeIndegrees(nodes, adjacency):
    indegree = {node: 0 for node in nodes}
    for node in nodes:
        for neighbor in adjacency[node]:
            indegree[neighbor] += 1
    return indegree


def detectCycle(nodes, adjacency):
    indegree = computeIndegrees(nodes, adjacency)
    queue = deque()

    for n in nodes:
     if indegree[n] == 0:
            queue.append(n)  
              
    count = 0
    while queue:
        current = queue.popleft()
        count += 1
        for neighbor in adjacency[current]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    return count != len(nodes)

# def BFS(nodes, adjacency, start):
#     queue = deque()
#     visited = set()
#     queue.append(start)
#     visited.add(start)
#     order = []
#     while queue:
#         current = queue.popleft()
#         order.append(current)
#         for neighbor in adjacency[current]:
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 queue.append(neighbor)
#     return order

def topolgicalBFS(nodes, adjacency):
    indegree = computeIndegrees(nodes, adjacency)
    queue = deque()
    for n in nodes:
     if indegree[n] == 0:
           queue.append(n)    

    order = []
    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in adjacency[current]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    return order


def topologicalSort(nodes, adjacency):
    if detectCycle(nodes, adjacency):
        return None, "Graph contains a cycle (not a DAG)"
    order = topolgicalBFS(nodes, adjacency)
    return order, None


# def topologicalSort(nodes, adjacency):
#     indegree = {node: 0 for node in nodes}
#     for node in nodes:
#         for neighbor in adjacency[node]:
#             indegree[neighbor] += 1
#     queue = deque()
#     for node in nodes:
#         if indegree[node] == 0:
#             queue.append(node)
#     order = []
#     while queue:
#         current = queue.popleft()
#         order.append(current)
#         for neighbor in adjacency[current]:
#             indegree[neighbor] -= 1
#             if indegree[neighbor] == 0:
#                 queue.append(neighbor)
#     if len(order) != len(nodes):
#         return None, "Graph contains a cycle (not a DAG)"
#     return order, None


def prim(nodes, adjacency):
    if not nodes:
        return None, "Graph has no nodes"

    start = nodes[0]
    visited = set()
    heap = [(0, start, -1)] #(cost, node, parent)

    distance = {}
    for n in nodes:
        distance[n] = float("inf")

    distance[start] = 0
    mstEdges = []
    totalCost = 0

    while heap:
        cost, current, parent = heapq.heappop(heap)
        if current in visited:
            continue
        visited.add(current)
        totalCost += cost
        if parent != -1:
            mstEdges.append((parent, current, cost))
        for neighbor, weight in adjacency[current]:
            if neighbor not in visited and weight < distance[neighbor]:
                distance[neighbor] = weight
                heapq.heappush(heap, (weight, neighbor, current))

    return (mstEdges, totalCost), None 