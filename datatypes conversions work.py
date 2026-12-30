Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype conversions
#int
int(7)
7
int(5.8)
5
int("india")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("india")
ValueError: invalid literal for int() with base 10: 'india'
int(8+7j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(8+7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0


#float
float(4)
4.0
float(7.6)
7.6
float("india")
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    float("india")
ValueError: could not convert string to float: 'india'
float(3+9j)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    float(3+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0

#string
str(5)
'5'
dtr(9.8)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    dtr(9.8)
NameError: name 'dtr' is not defined. Did you mean: 'dir'?
str(9.8)
'9.8'
str("india")
'india'
str(3+7j)
'(3+7j)'
str(True)
'True'
>>> str(False)
'False'
>>> 
>>> #complex
>>> 
>>> complex(3)
(3+0j)
>>> complex(5.8)
(5.8+0j)
>>> complex("india")
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    complex("india")
ValueError: complex() arg is a malformed string
>>> complex(8j+7)
(7+8j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> 
>>> #bool
>>> bool(3)
True
>>> bool(9,4)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    bool(9,4)
TypeError: bool expected at most 1 argument, got 2
>>> bool(9.4)
True
>>> bool('cat')
True
>>> bool(2+3j)
True
>>> bool(True)
True
>>> bool(False)
False
