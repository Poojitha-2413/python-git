Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
arithmetic
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    arithmetic
NameError: name 'arithmetic' is not defined
#arithmetic

a=4
b=8
print(a+b)
12
print(a-b)
-4
a=4
a=7
print(a*b)
56
a=8
b=2
print(a/b)
4.0
print(a**b)
64
print(a%b)
0

#assignment

a=5
b=10
b+=a
b
15
b-=a
b
10
b*=a
b
50
b//=a
b
10
b/=a
b
2.0
b**=a
b
32.0
b%==a
SyntaxError: invalid syntax
b%=a
b
2.0

#comparison

a=15
b=20
a<b
True
b>a
True

a<=b
True
b>=a
True
a>b
False
b<a
False
a!=b
True
a==b
False

#logical

a=8
b=12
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
a!=b or a==b
True

not True
False
not False
True

#identify

a=14
type(a) is int
True
type(A) is not int
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    type(A) is not int
NameError: name 'A' is not defined. Did you mean: 'a'?
type(a) is not int
False
type(a)
<class 'int'>
type(a) is float
False
type(a) is not float
True
type(b) is complex
False

c=8j
type(c) is complex
True
type(c) is not float
True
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
10 not in a
True

#bitwise

a=5
b=10
a&b
0
a=4
b=6
a&b
4

#or

>>> a=7
>>> b=8
>>> a|b
15
>>> a=10
>>> b=20
>>> a|b
30
>>> 
>>> #not
>>> 
>>> a=8
>>> ~
SyntaxError: invalid syntax
>>> ~a
-9
>>> b=-5
>>> ~b
4
>>> 
>>> #xor
>>> 
>>> a=4
>>> b=6
>>> a^b
2
>>> bin(3)
'0b11'
>>> bin(4)
'0b100'
>>> bin(6)
'0b110'
>>> 
>>> #left shift
>>> 
>>> a=4
>>> a<<2
16
>>> 
>>> bin(4)
'0b100'
>>> 
>>> #right shift
>>> 
>>> a=8
>>> a>>2
2
bin(8)
'0b1000'
a=6
a>>>3
SyntaxError: invalid syntax
a>>3
0
bin(6)
'0b110'
