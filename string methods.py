Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="poojitha"
len(a)
8
b="gsk"
len(b)
3
c=""
len(C)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    len(C)
NameError: name 'C' is not defined. Did you mean: 'c'?
len(c)
0
d=" "
len(d)
1
0
0

#count
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("T")
0
a.count("t")
5
a.count(" ")
3

#find()
a="python"
a[1]
'y'
a.find("y")
1
b="hello"
b.find("l")
2
b[2:4]
'll'

#escape sequences
#\->new line
#t\->tab space

a="name\nmobileno\tmailid\naddress"
print(a)
name
mobileno	mailid
address

b="name:poojitha\nmobileno:0000000000\tmailid:poojitha@gmail.com\naddress:vja"
print(b)
name:poojitha
mobileno:0000000000	mailid:poojitha@gmail.com
address:vja

#replace()
a="wait until you succeed"
a.replace("wait", "work")
'work until you succeed'
a
'wait until you succeed'
b=a.replace("wait", "work")
b
'work until you succeed'

#upper
a="codegnan"
a.upper()
'CODEGNAN'
#lower
b="PYTHON"
b.lower()
'python'
c="python"
c.upper(0)
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    c.upper(0)
TypeError: str.upper() takes no arguments (1 given)
#capitalize()
c.capitalize()
'Python'
#title
d=python course
SyntaxError: invalid syntax
d="python course"
d.title()
'Python Course'

a="data"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
a=1234
a.isdigit()
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    a.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
a="1234"
a.isdigit()
True
c="data science"
c.isalpha()
False
d="pythoncourse"
d.isalpha()
True
e="hello"
a.isalnum()
True
f="poojitha@1"
f.isalnum()
False
#startswith
a="java"
a.startswith("j")
True
>>> #endswith
>>> a.endswith("a")
True
>>> a.endswith(v")
...            
SyntaxError: unterminated string literal (detected at line 1)
>>> a.endswith("v")
...            
False
>>> #strip()
...            
>>> #lstrip(), rstrip()
...            
>>> a="       poojitha       "
...            
>>> a.strip()
...            
'poojitha'
>>> a.lstrip()
...            
'poojitha       '
>>> a.rstrip()
...            
'       poojitha'
>>> 
>>> #split()
...            
>>> a="python full stack")
SyntaxError: unmatched ')'
>>> a="python full stack"
>>> a.split()
['python', 'full', 'stack']

>>> #join
>>> a="vja", "hyd", "vzg"
>>> "".join(a)
'vjahydvzg'
>>> " ".join(a)
'vja hyd vzg'
>>> b="data"
>>> "k".join(b)
'dkaktka'
>>> c="data","science"
>>> "K".join(c)
'dataKscience'
