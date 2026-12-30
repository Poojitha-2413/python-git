Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#negative indexing
a="codegnan"
a[-4]+a[-3]+a[-2]+a[-1]
'gnan'
a[-8]+a[-7]+a[-6]+a[-5]
'code'

               
b="work until you succeed"
b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'succeed'
b[-11]+b[-10]+b[-9]
'you'
b[-17]+b[-16]+b[-15]+b[-14]+b[-13]
'until'
b[-22]+b[-21]+b[-20]+b[-19]
'work'
b[-8]+b[-12]+b[-18]
'   '

#slicing
#positive





















a="codegnan"
a[0:4]
'code'
a[4:8]
'gnan'
a[:4]
'code'
a[4:]
'gnan'

b="vizag is a city of destiny"
b[0:5]
'vizag'
b[11:15]
'city'
b[19:26]
'destiny'

c="i am learning python fullstack"
c[14:20]
'python'
c[5:10]
'learn'
c[2:4]
'am'
c[26:31]
'tack'
c[25:31]
'stack'
c[21:30]
'fullstack'


#negative slicing

a='simple is better than complex"
SyntaxError: unterminated string literal (detected at line 1)
a="simple is better than complex"
a[-29:-23]
'simple'
a[-19:-13]
'better'
a[-22:-20]
'is'
a[[-12:-8]
  
SyntaxError: invalid syntax
a[-12:-8]
  
'than'
a[-7:0]
  
''
a[-7:-1]
  
'comple'
a[-7:]
  
'complex'

#striding
  
a="data science"
  
>>> a[::]
...   
'data science'
>>> a[::1]
...   
'data science'
>>> a[::@]
...   
SyntaxError: invalid syntax
>>> a[::2]
...   
'dt cec'
>>> 
>>> 
>>> 
>>> b="machine learning"
...   
>>> a[::4]
...   
'd e'
>>> 
>>> #striding
...   
>>> b[::4]
...   
'miln'
>>> b[::6]
...   
'men'
>>> b[:9]
...   
'machine l'
>>> b[7:]
...   
' learning'
>>> b[5:11]
...   
'ne lea'
>>> b[::2]
...   
'mcielann'
>>> 
>>> 
>>> 
>>> 
>>> 
>>> c="cloud computing"
  
a[1:12:2]
  
'aasine'
c[1:12:2]
  
'lu opt'

c[2:14:3]
  
'o mt'
c[1:13:4]
  
'l p'
c[3:11:2]
  
'u op'
c[5:14:5]
  
' u'

#negative
  
a="python course"
  
a[-1:-9:-2]
  
'ero '
a[-2:-12:-4]
  
'sch'
a[::-1]
  
'esruoc nohtyp'
