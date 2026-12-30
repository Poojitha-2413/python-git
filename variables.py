Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
a=10
print(a)
10
print(b)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    print(b)
NameError: name 'b' is not defined
a=24
b=13
print(a+b)
37
a=1,2,3,4
print(a)
(1, 2, 3, 4)
a,b,c=10,10,10
print(a,b,c)
10 10 10
x=30
print(X)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    print(X)
NameError: name 'X' is not defined. Did you mean: 'x'?
print(x)
30
a=b=c=10
print(a,b,c)
10 10 10
>>> a8=100
>>> print(a8)
100
>>> 8=100
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
>>> _a=10
>>> print(_a)
10
>>> _=24
>>> print(_)
24
>>> f_name=poojitha
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    f_name=poojitha
NameError: name 'poojitha' is not defined
>>> f_name="poojitha"
>>> print(f_name)
poojitha
>>> f_name="poojitha"
>>> l_name="B"
>>> print(f_name+""+l_name)
poojithaB
>>> print(f_name+" "+l_name)
poojitha B
>>> print(f_name, l_name)
poojitha B
>>> city="vja"
>>> print(city)
vja
>>> year=2000
>>> print(year)
2000
>>> a=4;b=4
>>> print(a+b)
8
>>> b=10
>>> print(b)
10
>>> del b
>>> print(b)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    print(b)
NameError: name 'b' is not defined
