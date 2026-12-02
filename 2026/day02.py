import functools, itertools, sys

rainbow = itertools.cycle('oygbvr') # we are already on 'r' - advance cycle by 1
program = sys.stdin.readline().rstrip()

# For our purposes it is a handy feature of takewhile that it consumes the matching element.
# But this requires us to increase our step count by 1 for each instruction, hence the start=1 on sum().
result = sum([sum([1 for c in itertools.takewhile(lambda x: x != inst, rainbow)], 1) for inst in program])

print(result)

# Part 2 is simply a matter of consuming all 'r', then all 'v', etc. Each of these represents a jump of 6.
# Each move to a subsequent letter is a -1 on the assumed +6 jump that the first occurrence of the letter assumes.
# This is true also if a letter is absent; its 0 should become an extra -1 on the first jump for the next letter.
# Thus we have a net delta of -5 as we walk through the six letters (i.e., no deduction for 'r').
#
# The calculation is not dependent on the order of the letters, but the execution is.
result2 = sum([sum([6 for inst in program if inst == c]) for c in 'rvbgyo']) - 5

print(result2)

