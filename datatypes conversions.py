Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype conversions
int
<class 'int'>







int(4)
4
int(4.5)
4
int("hello")
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
>>> int(3+5j)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    int(3+5j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(true)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    int(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> int(False)
0
>>> 
>>> #float
>>> float(5)
5.0
>>> float(5+8j)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    float(5+8j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(5.7)
5.7
>>> float('hi')
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    float('hi')
ValueError: could not convert string to float: 'hi'
>>> float(True)
1.0
>>> float(False)
0.0
>>> 
>>> #string
>>> str(4)
'4'
>>> str(4.4)
'4.4'
>>> str('hello')
'hello'
>>> str(4+9j)
'(4+9j)'
str(True)
'True'
str(False)
'False'

#complex

complex(2)
(2+0j)
complex(2.2)
(2.2+0j)
complex('hi')
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    complex('hi')
ValueError: complex() arg is a malformed string
complex(True)
(1+0j)
complex(False)
0j

bool(3)
True
bool(7.8)
True
bool('dog')
True
bool(8+9j)
True
bool(true)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    bool(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
bool(True)
True
bool(False)
False
