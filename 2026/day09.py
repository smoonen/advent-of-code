import sys

matrix = [list(line.rstrip()) for line in sys.stdin.readlines()]

# Return left/right/up/down neighbors, but pretend there are obstructions beyond the edge
def get_directions(x, y) :
  safe = lambda x, y : False if (x<0) or (x>=len(matrix)) or (y<0) or (y>=len(matrix[x])) else True
  return ('#' if not safe(x,y-1) else matrix[x][y-1], # left
          '#' if not safe(x,y+1) else matrix[x][y+1], # right
          '#' if not safe(x-1,y) else matrix[x-1][y], # up
          '#' if not safe(x+1,y) else matrix[x+1][y]) # down

# Fix a cell if it is fully determined
def fix_cell(x, y) :
  left, right, up, down = get_directions(x,y)

  must_left, open_left = (left in '-FL', left in '-FL.')
  must_right, open_right = (right in '-7J', right in '-7J.')
  must_up, open_up = (up in '|F7', up in '|F7.')
  must_down, open_down = (down in '|LJ', down in '|LJ.')

  if (must_up and must_down)    or (not open_left and not open_right) : return '|'
  if (must_left and must_right) or (not open_up and not open_down)    : return '-'
  if (must_down and must_right) or (not open_up and not open_left)    : return 'F'
  if (must_down and must_left)  or (not open_up and not open_right)   : return '7'
  if (must_up and must_right)   or (not open_down and not open_left)  : return 'L'
  if (must_up and must_left)    or (not open_down and not open_right) : return 'J'
  return '.'

making_progress = True
while making_progress :
  making_progress = False
  for x in range(len(matrix)) :
    for y in range(len(matrix[x])) :
      if matrix[x][y] == '.' :
        newval = fix_cell(x, y)
        if newval != '.' :
          making_progress = True
          matrix[x][y] = newval

basetimes = { '.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }
cost = 0
for x in range(len(matrix)) :
  for y in range(len(matrix[x])) :
    cost += basetimes[matrix[x][y]] * (1 + x + 1000*y)

print(cost)

# Part 2

# Find next available undetermined cell
def nextdot(rowstart = 0) :
  for x in range(rowstart, len(matrix)) :
    for y in range(len(matrix[x])) :
      if matrix[x][y] == '.' :
        return (x,y)
  return (None, None)

# Move the turtle at the given character given that we arrive with a particular directionality. (-1, -1) means "get started".
def moveturtle(c, dx, dy) :
  if (dx, dy) == (-1, -1) : return { '|':(1,0), '-':(0,1), 'F':(1,0), '7':(1,0), 'L':(0,1), 'J':(0,-1) }[c]
  if (dx, dy) == (1, 0)   : return { '|':(1,0), 'L':(0,1), 'J':(0,-1) }[c]
  if (dx, dy) == (-1, 0)  : return { '|':(-1,0), 'F':(0,1), '7':(0,-1) }[c]
  if (dx, dy) == (0, 1)   : return { '-':(0,1), '7':(1,0), 'J':(-1,0) }[c]
  return { '-':(0,-1), 'F':(1,0), 'L':(-1,0) }[c]

# Look for a closed circuit at (x,y) that obviously excludes some traces
trace_count = sum(sum([1 for x in line if x != '#']) for line in matrix)
def invalidate(x, y) :
  mycircuit = 0
  dx, dy = -1, -1
  i, j = x, y

  while True :
    dx, dy = moveturtle(matrix[i][j], dx, dy)

    i, j = (i+dx, j+dy)
    if matrix[i][j] == '.' :       # Open circuit; uncertain; continue
      return False

    mycircuit += 1
    if i == x and j == y :
      if mycircuit == trace_count : # Winner
        return False
      else :                       # Left somebody out
        return True

stack = []
x, y = nextdot(0)
candidates = None
while True :
  if x is None : # Success
    break

  if candidates is None :
    candidates = list('|-F7LJ')

    left, right, up, down = get_directions(x, y)

    if left in '|7J#'   : candidates = [x for x in candidates if x not in '-7J']
    elif left in '-FL'  : candidates = [x for x in candidates if x not in '|FL']

    if right in '|FL#'  : candidates = [x for x in candidates if x not in '-FL']
    elif right in '-7J' : candidates = [x for x in candidates if x not in '|7J']

    if up in '-LJ#'     : candidates = [x for x in candidates if x not in '|LJ']
    elif up in '|F7'    : candidates = [x for x in candidates if x not in '-F7']

    if down in '-F7#'   : candidates = [x for x in candidates if x not in '|F7']
    elif down in '|LJ'  : candidates = [x for x in candidates if x not in '-LJ']

  exhausted = True
  while len(candidates) > 0 :
    matrix[x][y] = candidates.pop()

    if not invalidate(x, y) : # Continue; push our location onto the stack
      stack.append((x,y,candidates))
      x, y = nextdot(x)
      candidates = None
      exhausted = False
      break
    else :                    # Backtrack
      continue

  if exhausted :              # Pop stack until we find uncompleted element
    while True :
      matrix[x][y] = '.'
      x, y, candidates = stack.pop()
      if len(candidates) > 0 :
        break

cost = 0
for x in range(len(matrix)) :
  for y in range(len(matrix[x])) :
    cost += basetimes[matrix[x][y]] * (1 + x + 1000*y)

print(cost)

