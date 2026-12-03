import sys

matrix = [list(line.rstrip()) for line in sys.stdin.readlines()]

rows = len(matrix)
count1 = 0
count2 = 0

# After rewrite, calculating part 1 and part 2 in a single pass
# Part 1 counter will only be incremented if dx == 0

# The initial corner will be a top-left corner for the square case and we will search to the right for corner 2
# For the rhombus case, it will be the top corner and we will search to the right (and possibly downwards) for corner 2
for x1 in range(len(matrix)) :
  for y1 in (y for y in range(len(matrix[0])) if matrix[x1][y] == '#') :
    # Now loop through dx and dy.
    # These are distances to the next corner, not dimensions of a shape.
    # They need to be clipped so that subsequent corners do not extend "below" or to the "left" of the forest.
    # For readability we'll test most clips individually rather than merging into loop conditions.
    # We do build one clip into the loop conditions - note that the second point cannot fall into the last row so we pullback dx from that.
    # (Note: if we were focused only on part 1, we would simply fix dx = 0 or remove the variable altogether.)
    for dx in range(len(matrix) - x1 - 1) :
      if y1 - dx < 0 : continue                   # Fourth corner would be to the "left" of the forest
      for dy in range(1, len(matrix[0]) - y1) :
        if x1 + dx + dy >= len(matrix) : continue # Third corner would be "below" the forest
        if y1 + dy - dx < 0 : continue            # Third corner would be to the "left" of the forest

        # Test all four corners for trees
        if matrix[x1+dx][y1+dy] == '#' and matrix[x1+dx+dy][y1+dy-dx] == '#' and matrix[x1+dy][y1-dx] == '#' :
          count2 += 1
          if dx == 0 : count1 += 1

print(count1)
print(count2)

