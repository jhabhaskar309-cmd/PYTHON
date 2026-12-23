# properties:  1.unordered - element's order does not matter.
#              2.unindexed - cannot access element by index.
#              3.mutable   - can add or remove element after creating a set.
#              4.sets do  ot allow duplicate values.

#operations on sets 

# Method	            Use
# add()	                Adds one element
# update()	            Adds multiple elements
# remove()	            Removes an element (error if absent)
# discard()	            Removes an element (no error if absent)
# pop()	                Removes an arbitrary(random) element
# clear()	            Removes all elements
# union()	            Combines two sets
# intersection()	    Returns common elements
# difference()	        Returns elements present only in the first set

1.
s = {5,6,7,1,56,5,5,5,"bhaskar"}
s.add(766)
print(s, type(s))

2.
s.remove(1)
print(s, type(s))