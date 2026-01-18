from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

class Edge(BaseModel):
    source: str
    target: str

class Pipeline(BaseModel):
    nodes: List[Dict]
    edges: List[Edge]

def is_dag(nodes, edges):
    graph = {n["id"]: [] for n in nodes}
    for e in edges:
        graph[e.source].append(e.target)

    visited, stack = set(), set()

    def dfs(v):
        visited.add(v)
        stack.add(v)
        for n in graph[v]:
            if n not in visited and dfs(n): return True
            if n in stack: return True
        stack.remove(v)
        return False

    return not any(dfs(n) for n in graph if n not in visited)

@app.post("/pipelines/parse")
def parse_pipeline(p: Pipeline):
    return {
        "num_nodes": len(p.nodes),
        "num_edges": len(p.edges),
        "is_dag": is_dag(p.nodes, p.edges)
    }
