graph={
    'A':['B','C'],
    'B':['D','E'],
    'D':[],
    'E':[],
    'C':['F','G'],
    'F':[],
    'G':[]
}
visited=[]
stack=[]
def dfs(visited,graph,node):
    visited.append(node)
    stack.append(node)
    while stack:
        m=stack.pop(-1)
        print(m,end=" ")
        for neighbour in reversed(graph[m]):
            if neighbour not in visited:
                visited.append(neighbour)
                stack.append(neighbour)
print("Following the Depth-First-Search")
dfs(visited, graph, 'A')