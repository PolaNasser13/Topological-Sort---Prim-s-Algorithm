from algorithms import topologicalSort, prim


def getAlgorithmRunner(algorithmName):
    runners = {
        "Topological Sort": runTopologicalSort,
        "Prim's Algorithm": runPrim,
    }
    return runners.get(algorithmName)


def runTopologicalSort(nodes, adjacency, graphType):
    if graphType != "directed":
        return None, "Error: Topological Sort requires a Directed Graph.\nPlease load a JSON file with \"type\": \"directed\""

    result, error = topologicalSort(nodes, adjacency)
    return result, error


def runPrim(nodes, adjacency, graphType):
    if graphType != "undirected":
        return None, "Error: Prim's Algorithm requires an Undirected Weighted Graph.\nPlease load a JSON file with \"type\": \"undirected\""

    result, error = prim(nodes, adjacency)
    return result, error
