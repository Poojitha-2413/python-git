Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets{}
a={3,6.7,"python",7+9j,False,True}
print(a)
{False, True, (7+9j), 3, 6.7, 'python'}
type(a)
<class 'set'>
b={6,8,9,3,4,5,7,8,6}
print(b)
{3, 4, 5, 6, 7, 8, 9}

#add
a={10,20,30,40}
a.add(50)
a
{40, 10, 50, 20, 30}

#subset
a={1,2,3,4,5,6,7,8}
b={5,6,7,8}
a.issubse(b)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.issubse(b)
AttributeError: 'set' object has no attribute 'issubse'. Did you mean: 'issubset'?
a.issubset(b)
False
b.issubset(a)
True

#superset
a={3,4,5,6,7,8,9}
b={6,7,8,9}
a.issuperset(b)
True
b.issuperset(a)
False

#union
a={10,11,12,13,14,15}
b={14,15,16,17,18}
a.union(b)
{10, 11, 12, 13, 14, 15, 16, 17, 18}

#intersection

a={2,3,4,5,6,7}
b={1,5,6,7,8,9}
a.intersection(b)
{5, 6, 7}

#difference

a={3,4,5,6,7,8,9}
b={6,7,8,9,10,11}
a.difference(b)
{3, 4, 5}
b.difference(a)
{10, 11}


#update

a={5,6,7,8,9,10}
b={7,8,9,10,11,12}
a.update(b)
a
{5, 6, 7, 8, 9, 10, 11, 12}
a
{5, 6, 7, 8, 9, 10, 11, 12}
b.update(a)
b
{5, 6, 7, 8, 9, 10, 11, 12}
b
{5, 6, 7, 8, 9, 10, 11, 12}

#symmetric difference

a={5,6,7,8,9,10}
b={8,9,10,11,12,13}
a.symmetric difference(b)
SyntaxError: invalid syntax
a.symmetric_difference(b)
{5, 6, 7, 11, 12, 13}

#difference_update

a={2,3,4,5,6,7}
b={1,2,3,4,5,6}
a.difference_update(b)
a
{7}
a
{7}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6}
b
{1, 2, 3, 4, 5, 6}

#intersection_updare
a={5,6,7,8,9,10}
b={1,2,3,4,5,6,7}
a.intersection_update(b)
a
{5, 6, 7}
b.intersection_update(a)
b
{5, 6, 7}

#symmetric_difference_update

a={1,2,3,4,5}
b={4,5,6,7,8}
a.symmetric_difference_update(b)
a
{1, 2, 3, 6, 7, 8}
a
{1, 2, 3, 6, 7, 8}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5}
b
{1, 2, 3, 4, 5}

#copy
a={1,2,3,4,5,6,7}
a.copy()
{1, 2, 3, 4, 5, 6, 7}

pop
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    pop
NameError: name 'pop' is not defined. Did you mean: 'pow'?
>>> #pop
>>> a.pop(@)
SyntaxError: invalid syntax
>>> a.pop(2)
Traceback (most recent call last):
  File "<pyshell#99>", line 1, in <module>
    a.pop(2)
TypeError: set.pop() takes no arguments (1 given)
>>> a.pop()
1
>>> a
{2, 3, 4, 5, 6, 7}
>>> a.remove(2)
>>> a
{3, 4, 5, 6, 7}
>>> 
>>> a={3,5,6,7}
>>> a.discard(4)
>>> a
{3, 5, 6, 7}
>>> 
>>> a.clear()
>>> a
set()
>>> b=set()
>>> b.add(80)
>>> b
{80}
>>> 
>>> #disjoint
>>> a={3,4,5,6,7,8}
>>> b={6,7,8,9,0,1}}
SyntaxError: unmatched '}'
>>> 
>>> b={6,7,8,9,0,1}
>>> 
>>> a.isdisjoint(b)
False
>>> c={6,7,8,9}
>>> d={1,2,3,4}
>>> c.isdisjoint(d)
True
