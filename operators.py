Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=3
b=8
print(3+8)
11
print(a-b)
-5
a=2
b=2
print(a*b)
4
a=10
b=2
print(a/b)
5.0
a=2
b=2
print(a**b)
4
print(a&b)
2

#assignment

a=4
b=6
print(b+=a)
SyntaxError: invalid syntax
b+=a
b
10
b-=a
b
6
b-=4
b
2
b*=5
b
10
b//=6
b
1
b/=7
b
0.14285714285714285
b**=8
b
1.7346652555743026e-07
b%=9
b
1.7346652555743026e-07

#comparison
a=10
b=15
a<b
True
b>a
True
a<=b
True
b>=a
True
a>=b
False
b<=a
False
a!=b
True
a==b
False

#logical

a=4
b=8
a<b and b>a
True
a>b and b<a
False
a<=b and b>=a
True
a!=b and a==b
False

a<b or b>a
True
a>b or b<a
False
a1=b or a==b
a!=b or a==b
True

not True
False
not False
True
a<b not b>a
SyntaxError: invalid syntax

#identify

a=24
type(a) is int
True
type(a) is not int
False
type(a) is float
False
type(a) is not float
True
b="june"
type(b) is str
True
type(b) is float
False
type(b) is complex
False
type(b) is not float
True
type(b) is not complex
True
c=4J
c=4j
type(c) is complex
True
type(c) is not float
True
type(C) is not str
Traceback (most recent call last):
  File "<pyshell#84>", line 1, in <module>
    type(C) is not str
NameError: name 'C' is not defined. Did you mean: 'c'?
type(c) is not str
True
type(c) is bool
False

#membership
a=1,2,3,4,5,6,7
4 in a
True
8 in a
False
8 not in a
True
9 not in a
True

#bitwise

a=4
b=6
a&b
4
a=4
b=8
a&b
0

#or
a=6
b=9
a|b
15
>>> a=5
>>> b=10
>>> a|b
15
>>> 
>>> #not
>>> a=4
>>> ~a
-5
>>> b=-7
>>> ~b
6
>>> 
>>> #xor
>>> a=3
>>> b=5
>>> a^b
6
>>> bin(3)
'0b11'
>>> bin(5)
'0b101'
>>> a=7
>>> a<<2
28
>>> bin(3)
'0b11'
>>> bin(7)
'0b111'
>>> 
>>> 
>>> 
>>> #above left shift
>>> 
>>> #right shift
>>> 
>>> a=6
>>> a>>2
1
>>> bin(6)
'0b110'
>>> a=8
>>> a>>3
1
>>> bin(8)
'0b1000'
