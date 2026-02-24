from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
from collections import defaultdict, deque

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class Edge(BaseModel):
    source: str
    target: str
    id: str

class Node(BaseModel):
    id: str
    type: str
    data: Dict[str, Any]
    position: Dict[str, float]

class Pipeline(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

class ParseResponse(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

def is_directed_acyclic_graph(nodes: List[Node], edges: List[Edge]) -> bool:
    """
    Check if the pipeline forms a directed acyclic graph (DAG).
    Uses topological sort (Kahn's algorithm) to detect cycles.
    
    A graph is a DAG if and only if it has no cycles.
    """
    if not edges:
        # Empty graph (no edges) is a DAG
        return True
    
    # Build adjacency list and in-degree count
    node_ids = {node.id for node in nodes}
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    
    # Initialize in-degree for all nodes
    for node in nodes:
        if node.id not in in_degree:
            in_degree[node.id] = 0
    
    # Build the graph
    for edge in edges:
        # Only add edges if both nodes exist
        if edge.source in node_ids and edge.target in node_ids:
            graph[edge.source].append(edge.target)
            in_degree[edge.target] += 1
    
    # Kahn's algorithm for topological sort
    queue = deque([node_id for node_id in node_ids if in_degree[node_id] == 0])
    sorted_nodes = 0
    
    while queue:
        node_id = queue.popleft()
        sorted_nodes += 1
        
        for neighbor in graph[node_id]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    # If we sorted all nodes, there are no cycles
    return sorted_nodes == len(node_ids)

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: Pipeline):
    """
    Parse a pipeline and return:
    - Number of nodes
    - Number of edges
    - Whether it forms a directed acyclic graph (DAG)
    """
    num_nodes = len(pipeline.nodes)
    num_edges = len(pipeline.edges)
    is_dag = is_directed_acyclic_graph(pipeline.nodes, pipeline.edges)
    
    return ParseResponse(
        num_nodes=num_nodes,
        num_edges=num_edges,
        is_dag=is_dag
    )

