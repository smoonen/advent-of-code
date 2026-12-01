import collections, functools, sys

# My intial approach for top3 was to collect & discard as we went
# This made a single pass through the large list with many small sorts along the way rather than one big sort at the end
# This approach does not work for bottom3; any item that is not bottom3 intermediately may become bottom3 by the end
# Thus we end up with a more brute force approach.

## INITIALLY
#counts = collections.defaultdict(int)
#top3 = dict()
#
#for item in sys.stdin.readlines() :
#  item = int(item)
#  counts[item] += 1
#  if item in top3.keys() :
#    top3[item] = counts[item]
#  else :
#    items = list(top3.items()) + [(item, counts[item])]
#    items.sort(key = lambda x : -x[1])
#    top3 = dict(items[:3])
#
#print(functools.reduce(int.__mul__, top3.keys()))

counts = collections.defaultdict(int)
for item in sys.stdin.readlines() :
  counts[int(item)] += 1

tuples = list(counts.items())
tuples.sort(key = lambda x : x[1])
print(functools.reduce(int.__mul__, [x[0] for x in tuples[-3:]]))
print(functools.reduce(int.__mul__, [x[0] for x in tuples[:3]]))

