import json

def loadGraphFromFile(filepath):
    with open(filepath, "r") as file:
        data = json.load(file)
    return data


def parseGraph(data):
    graphType = data.get("type")
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    return graphType, nodes, edges


def buildAdjacencyList(nodes, edges, graphType):

    adjacency = {}
    for node in nodes:
      adjacency[node] = []
      
    if graphType == "directed":
        for edge in edges:
            source, destination = edge[0], edge[1]
            adjacency[source].append(destination)

    elif graphType == "undirected":
        for edge in edges:
            source, destination, weight = edge[0], edge[1], edge[2]
            adjacency[source].append((destination, weight))
            adjacency[destination].append((source, weight))

    return adjacency
