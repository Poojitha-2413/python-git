Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]
a=[24,13.0,"shashi",24+13j,True,False]
print(a)
[24, 13.0, 'shashi', (24+13j), True, False]
type(a)
<class 'list'>
b=7.8
type(b)
<class 'float'>
c=[24.13]
type(c)
<class 'list'>

#append
a=["python","java","c"]
a.append("html")
a
['python', 'java', 'c', 'html']
a.append(["css","js"])
a
['python', 'java', 'c', 'html', ['css', 'js']]

#extend

b=["cat","dog"]
a.extend(["ball","mouse"])
a
['python', 'java', 'c', 'html', ['css', 'js'], 'ball', 'mouse']
b.extend(["ball","mouse"])
b
['cat', 'dog', 'ball', 'mouse']

#insert
a=["mango","guava"]
a.insert(0,"watermelon")
a
['watermelon', 'mango', 'guava']















#index
a=["c","c++","java","python"]
a.index("java")
2
a.find("c++)
       
SyntaxError: unterminated string literal (detected at line 1)
a.find("c++")
       
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a.find("c++")
AttributeError: 'list' object has no attribute 'find'


#sort
       
a=["buffallo","elephant","tiger","rabbit"]
       
a.sort()
       
a
       
['buffallo', 'elephant', 'rabbit', 'tiger']


#reverse()
       
a=["india","indonesia","uk","china"]
       
a.reverse()
       
a
       
['china', 'uk', 'indonesia', 'india']

b=[8,6,0,1,5,7]
       
b.reverse()
       
b
       
[7, 5, 1, 0, 6, 8]


#pop
       

a=["code","codegnan","python","trainer"]
       
a.pop("codegnan")
       
Traceback (most recent call last):

  File "<pyshell#66>", line 1, in <module>
    a.pop("codegnan")
TypeError: 'str' object cannot be interpreted as an integer
a.pop(1)
       
'codegnan'
a.pop()
       
'trainer'
a
       
['code', 'python']


#remove
       
a.remove("code")
       
a
       
['python']


#shallow copy
       
a=["hi","hello","how"]
       
a.copy()
       
['hi', 'hello', 'how']
b=a.copy()
       
b
       
['hi', 'hello', 'how']


#clear
       
a.clear()
       
a
       
[]
a.append("data")
       
a
       
['data']

#len
       
a=["sweety","cuty","honey"]
       
len(a)
       
3
b="sweety"
       
len(b)
       
6
c=["sweety"]
       
len(c)
       
1
#count
       
a.count("honey")
       
1

#tuple
       
a=(4,8.9,"poojitha",4+9j,True,False)
       
print(a)
       
(4, 8.9, 'poojitha', (4+9j), True, False)
type(a)
       
<class 'tuple'>
len(a)
       
6
a.count(4+9j)
       
1

a.index(True)
       
4


#task
...        
>>> a=[9,1,5,2,8,4,6,3,7,0]
...        
>>> #[7,6,4,3,0,9,8,5,2,1]
...        
>>> a=[9,1,5,2,8]
...        
>>> a.extend([4,6,3,7,0])
...        
>>> a
...        
[9, 1, 5, 2, 8, 4, 6, 3, 7, 0]
>>> 
>>> a=[9,1,5,2,8]
...        
>>> list1=[9,1,5,2,8,4,6,3,7,0]
...        
>>> list1
...        
[9, 1, 5, 2, 8, 4, 6, 3, 7, 0]
>>> a1=a[0:5]
...        
>>> a1
...        
[9, 1, 5, 2, 8]
>>> a1.sort
...        
<built-in method sort of list object at 0x000001822CBA81C0>
>>> 

>>> 

>>> a1.sort()
...        
>>> a2=a[5:10]
...        
>>> a1
...        
[1, 2, 5, 8, 9]
>>> 
>>> b1=b[0:5]
...        
>>> b
...        
'sweety'
>>> 
