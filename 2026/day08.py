import math, sys

seed = sys.stdin.readline().rstrip().split(': ')[1]
pstart = int(sys.stdin.readline().rstrip().split(': ')[1])
plen = int(sys.stdin.readline().rstrip().split(': ')[1])
REBASE = 100000000000000

# Part 1 - short 
i = 1
while len(seed) < pstart+plen :
  seed += seed[i-1:2*i-1][::-1]
  i += 1

print(seed[pstart-1:pstart+plen-1])

# Begin part 2 by generating enough seed to take us pastthe end of the line; something around 30MB
goal = 2 * math.ceil(math.sqrt(2 * REBASE + pstart + plen))

while len(seed) < goal :
  seed += seed[i-1:2*i-1][::-1]
  i += 1
seedlen = len(seed)

# If we were mining bitcoin with this algorithm we would definitely flatten this loop to a single calculation.
# But since neutrinos are such lightweights we'll be a little lazy.
# "Generate" throwaway content that will never be read.

while seedlen < REBASE + pstart :
  if seedlen + i >= REBASE + pstart - 1 :
    break
  seedlen += i
  i += 1

# Now generate a window of content beyond the part that we skipped
window = seed[i-1:2*i-1][::-1] + seed[i:2*i+1][::-1]

# Fetch the password from this window
print(window[REBASE+pstart-1 - seedlen:REBASE+pstart+plen-1 - seedlen])

