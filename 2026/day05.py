import sys

#opcodes = [x[1:-1] for x in '[9] [*9] [/2] [1->9] [oct] [bksp]'.rstrip().split(' ')]
opcodes = [x[1:-1] for x in sys.stdin.readline().rstrip().split(' ')]
outcomes = set()

def op(c, reg) :
  if c == 'oct' : return oct(int(reg))[2:]
  if c == 'bksp' : return str(int(reg) // 10)
  if c[0] == '*' : return str(int(reg) * int(c[1:]))
  if c[0] == '/' : return str(int(reg) // int(c[1:]))
  if '-' in c : digits = c.split('->'); return reg.replace(digits[0], digits[1])
  return (reg + c) if reg != '0' else c

def iterate(d, reg) :
  outcomes.add(reg) # You are here
  if d > 0 :
    for oper in opcodes :
      iterate(d - 1, op(oper, reg))

iterate(3, '0')
print(sum((int(x) for x in outcomes)))

safeop = lambda c, reg : result if len(result := op(c, reg)) <= 4 else reg

# From experimentation we have to shift to a breadth-first strategy for part 2
outcomes = set('0')
new_outcomes = outcomes

while True :
  collect = set()
  for x in new_outcomes :
    for oper in opcodes :
      result = safeop(oper, x)
      if result not in outcomes :
        collect.add(result)

  if len(collect) > 0 :
    outcomes.update(collect)
    new_outcomes = collect
  else :
    break

print(sum((int(x) for x in outcomes)))

