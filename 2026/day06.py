import sys

edgespec = [x.rstrip().split('-') for x in sys.stdin.readlines()]
edges = dict([[int(src), [int(y) for y in dst.split(',')]] for src, dst in edgespec])

# Flesh out the missing directionals
for node in list(edges.keys()) :
  for dst in edges[node] :
    if dst not in edges :
      edges[dst] = [node]
    elif node not in edges[dst] :
      edges[dst].append(node)

# Locate the four corners (neighbor count = 2)
corners = [node for node in edges if len(edges[node]) == 2]

# Breadth first calculate Manhattan distance of every node from the four corners
cornerdist = dict([[node, [-1, -1, -1, -1]] for node in edges])
cornerdist[corners[0]][0] = 0
cornerdist[corners[1]][1] = 0
cornerdist[corners[2]][2] = 0
cornerdist[corners[3]][3] = 0

making_progress = True
while making_progress :
  making_progress = False
  for node in edges :
    for neighbor in edges[node] :
      for corner in range(4) :
        if cornerdist[neighbor][corner] != -1 and (cornerdist[node][corner] == -1 or cornerdist[node][corner] > cornerdist[neighbor][corner] + 1) :
          cornerdist[node][corner] = cornerdist[neighbor][corner] + 1
          making_progress = True

# Find the node that is equidistant from the four corners
center = [node for node in cornerdist if cornerdist[node][0] == cornerdist[node][1] and cornerdist[node][1] == cornerdist[node][2] and cornerdist[node][2] == cornerdist[node][3]][0]

print(center)

# My first attempt for part 2 was to follow a similar strategy to measure Manhattan distance from the three reference points.
# It turns out that multiple coordinates for node 2026 satisfy the measured distance from those reference points.
# So instead I iteratively fix coordinates in increasing Manhattan distance from known node "1".

# First calculate the distance between *all* node pairs
maxnode = max(edges)
nodedist = dict([[node, (maxnode + 1) * [-1]] for node in edges])
for node in edges : nodedist[node][node] = 0

making_progress = True
while making_progress :
  making_progress = False
  for node in edges :
    for neighbor in edges[node] :
      for node2 in range(len(nodedist[neighbor])) :
        if node < node2 and nodedist[neighbor][node2] != -1 and (nodedist[node][node2] == -1 or nodedist[node][node2] > nodedist[neighbor][node2] + 1) :
          nodedist[node][node2] = nodedist[node2][node] = nodedist[neighbor][node2] + 1
          making_progress = True

# Keep an increasing record of known coordinates
knowncoords = dict()
knowncoords[1] = (47, 30)
knowncoords[2] = (29, 59)
knowncoords[3] = (56, 35)

# Evaluate candidate coordinates in increasing Manhattan distance from reference point "1".
# Note that the reference point "1" itself will generate four possible solutions for a candidate's location.
# The algorithm below therefore takes the union of possible solutions relative to all located nodes.
# Candidates that end up with a single valid solution are recorded with a known location.
d = 1
while 2026 not in knowncoords :
  candidates = dict([[node, None] for node in nodedist if nodedist[node][1] == d and node not in knowncoords])
 
  for c in candidates :
    for known_node in knowncoords :
      solutions = set()
      for x in range(knowncoords[1][0] - d, knowncoords[1][0] + d + 1) :
        for y in range(knowncoords[1][1] - d, knowncoords[1][1] + d + 1) :
          if abs(knowncoords[1][0] - x) + abs(knowncoords[1][1] - y) == d :
            if abs(knowncoords[known_node][0] - x) + abs(knowncoords[known_node][1] - y) == nodedist[c][known_node] :
              solutions.add((x,y))
      if candidates[c] is None :
        candidates[c] = solutions
      else :
        candidates[c].intersection_update(solutions)
  for c in candidates:
    if candidates[c] is not None and len(candidates[c]) == 1 :
      knowncoords[c] = candidates[c].pop()
  d += 1

print(knowncoords[2026])

