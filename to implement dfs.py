def bfs(graph,start):
  visited=set()
  order=[]
q=deque([start])
visited.add(start)
while q:
   u=q.popleft()
   order.append(u)
   for v in graph[u]:
    if v not in visited:
      visited.add(v)
      q.appened(v)
  retum order
#Sample undirected graph
graph={
  'A':['B'.'C'],
  'B':['A','D','E'],
  'C':['A','F'],
  'D':['B'],
  'E':['B','F'],
  'F':['C','E'],
    }
prin("AdjacencyList":,graph)
start=input("Enter sart node(A-F):").strip().upper()
print("BFSTravesal  :",join(bfs(graph,start)))
