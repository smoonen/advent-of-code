import numpy, sys

# IMPORTANT - specs must not be a dict as there are some records with the same LHS. Instead we store a list of tuples.
specs = list()
locations = dict()

# Parse input
for s in (x.rstrip() for x in sys.stdin.readlines()) :
  if 'is at' in s :
    n, coord = s.split(' is at ')
    locations[n] = [int(x) for x in coord.split(',')]
  elif 'is between' in s :
    n, n2 = s.split(' is between ')
    specs.append([n, 'BETWEEN'] + n2.split(' and '))
  else :
    n, delta = s.split(' is ')
    coord, n2 = delta.split(' from ')
    x, y = [int(x) for x in coord.split(',')]
    specs.append((n, 'OFFSET', n2, x, y))

opportunistic_int = lambda x : int(x) if x.is_integer() else x

# Process all possible rules.
# Initially we stopped when 'SHOVEL' was located; to better serve part 2 we now calculate all possibilities.
# Part 2 drove us to add some additional calculations where LHS value was already known. Unfortunately this still doesn't uncover location of X.
while True :
  calculated = list()
  for spec_index in range(len(specs)) :
    s = specs[spec_index]
    if s[1] == 'OFFSET' :
      if s[2] in locations :
        locations[s[0]] = (opportunistic_int(locations[s[2]][0] + s[3]), opportunistic_int(locations[s[2]][1] + s[4]))
        calculated.append(spec_index)
      elif s[0] in locations : # Interesting case where we know the LHS already but not the RHS
        locations[s[2]] = (opportunistic_int(locations[s[0]][0] - s[3]), opportunistic_int(locations[s[0]][1] - s[4]))
        calculated.append(spec_index)
    else : # BETWEEN
      if s[2] in locations and s[3] in locations :
        locations[s[0]] = (opportunistic_int((locations[s[2]][0] + locations[s[3]][0]) / 2), opportunistic_int((locations[s[2]][1] + locations[s[3]][1]) / 2))
        calculated.append(spec_index)
      elif s[0] in locations and (s[2] in locations or s[3] in locations) : # Interesting case where we know LHS already but not the RHS
        # Fixate the known location to s[2]
        if s[3] in locations : _tmp = s[3]; s[3] = s[2]; s[2] = _tmp
        locations[s[3]] = (opportunistic_int(2 * locations[s[0]][0] - locations[s[2]][0]), opportunistic_int(2 * locations[s[0]][1] - locations[s[2]][1]))
        calculated.append(spec_index)

  calculated.sort(reverse = True) # Delete from the end so we don't have to recalculate indices
  for s in calculated :
    del specs[s]
  if len(calculated) == 0 :
    break

print(locations['SHOVEL'])

# Part 2 is not solveable by the above approach; there are circular dependencies resulting in a system of equations.
variables = ['X']
new_variables = ['X']
def find_or_add_variable(v) :
  if v in variables :
    return variables.index(v)
  variables.append(v)
  if v not in new_variables :
    new_variables.append(v)
  return len(variables) - 1

x_coefficients = []
y_coefficients = []
x_sums = []
y_sums = []
while len(new_variables) > 0 :
  queue = new_variables
  new_variables = []

  for v in queue :
    v1_index = variables.index(v)

    # Work through all specs where our variable of interest appears either on the LHS or the RHS.
    for s in specs :
      # Search on RHS
      if ((s[1] == 'OFFSET' and s[2] == v) or (s[1] == 'BETWEEN' and (s[2] == v or s[3] == v))) and s[0] not in variables :
        if s[0] not in locations : # LHS is unknown
          variables.append(s[0])
          new_variables.append(s[0])
        else : # LHS is known so we are able to add an equation to our matrix. Given what we've already done this must be a 'BETWEEN' with RHS unknown
          assert(s[1] == 'BETWEEN')
          assert(s[2] not in locations and s[3] not in locations)
          # 0.5V1 + 0.5V2 = known_value
          v2_index = find_or_add_variable(s[2])
          v3_index = find_or_add_variable(s[3])
          x_row = [0] * (max(v2_index, v3_index) + 1)
          y_row = [0] * (max(v2_index, v3_index) + 1)
          x_row[v2_index] = x_row[v3_index] = y_row[v2_index] = y_row[v3_index] = 0.5
          x_coefficients.append(x_row)
          y_coefficients.append(y_row)
          x_sums.append(locations[s[0]][0])
          y_sums.append(locations[s[0]][1])

      # Process LHS
      if s[0] == v :
        if s[1] == 'OFFSET' : # V1 = V2 + DELTA => V1 - V2 = DELTA
          v2_index = find_or_add_variable(s[2])
          x_row = [0] * (max(v1_index, v2_index) + 1)
          y_row = [0] * (max(v1_index, v2_index) + 1)
          x_row[v1_index] = y_row[v1_index] = 1
          x_row[v2_index] = y_row[v2_index] = -1
          x_coefficients.append(x_row)
          y_coefficients.append(y_row)
          x_sums.append(s[3])
          y_sums.append(s[4])
        else : # BETWEEN
          if s[2] not in locations and s[3] not in locations : # Two unknown locations
            # V1 = 0.5V2 + 0.5V3 => V1 - 0.5V2 - 0.5V3 = 0
            v2_index = find_or_add_variable(s[2])
            v3_index = find_or_add_variable(s[3])
            x_row = [0] * (max(v1_index, v2_index, v3_index) + 1)
            y_row = [0] * (max(v1_index, v2_index, v3_index) + 1)
            x_row[v1_index] = y_row[v1_index] = 1
            x_row[v2_index] = x_row[v3_index] = y_row[v2_index] = y_row[v3_index] = -0.5
            x_coefficients.append(x_row)
            y_coefficients.append(y_row)
            x_sums.append(0)
            y_sums.append(0)
          else : # One unknown location
            # Fixate the known location to s[3]
            if s[2] in locations : _tmp = s[3]; s[3] = s[2]; s[2] = _tmp
            # V1 = 0.5V2 + 0.5(known_value) => V1 - 0.5V2 = 0.5(known_value)
            v2_index = find_or_add_variable(s[2])
            x_row = [0] * (max(v1_index, v2_index) + 1)
            y_row = [0] * (max(v1_index, v2_index) + 1)
            x_row[v1_index] = y_row[v1_index] = 1
            x_row[v2_index] = y_row[v2_index] = -0.5
            x_coefficients.append(x_row)
            y_coefficients.append(y_row)
            x_sums.append(0.5 * locations[s[3]][0])
            y_sums.append(0.5 * locations[s[3]][1])

# Now fill out the coefficient rows to the needed length
for row in range(len(x_coefficients)) :
  x_coefficients[row] += [0] * (len(variables) - len(x_coefficients[row]))
  y_coefficients[row] += [0] * (len(variables) - len(y_coefficients[row]))

# There are excess variables so we must use lstsq instead of solve
#x_solution = numpy.linalg.solve(x_coefficients, x_sums)
#y_solution = numpy.linalg.solve(y_coefficients, y_sums)
x_solution, x_residuals, rank, singular_values = numpy.linalg.lstsq(x_coefficients, x_sums)
y_solution, y_residuals, rank, singular_values = numpy.linalg.lstsq(y_coefficients, y_sums)

# Check for unique solution
assert(len(x_residuals) == 0)
assert(len(y_residuals) == 0)

print((opportunistic_int(numpy.round(x_solution[0], decimals=4)), opportunistic_int(numpy.round(y_solution[0], decimals=4))))

