import sys

# Test whether a code can be satisfied by any program of the given length
def encodable(code, length) :
  # Start with an unconstrained program
  constraints = length * ['.']

  for i in range(len(code)) :
    if code[i] != '?' : # Barcode has a character in this position that must be programmed
      # Fail if the pattern is already constrained to a different letter
      if constraints[i % length] not in ('.', code[i]) :
        return False
      constraints[i % length] = code[i]

  # The code is satisfiable at this program length
  return True

codes = [x.rstrip() for x in sys.stdin.readlines()]

# Part 1 - small codes

cost = 0
for code in codes :
  for i in range(1, len(code) + 1) :
    if encodable(code, i) :
      cost += i
      break

print(cost)

# Part 2 - join codes
# No change needed to original logic! Just join the codes into one.

code = ''.join(codes)
for i in range(1, len(code) + 1) :
  if encodable(code, i) :
    cost = i
    break

print(cost)

