Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #indexing
>>> a="india"
>>> a[2]
'd'
>>> a[4]
'a'
>>> a[0]+a[1]+a[2]+a[3]+a[4]
'india'
>>> 
>>> b="i am busy"
>>> a[5]+a[6]+a[7]+a[8]
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a[5]+a[6]+a[7]+a[8]
IndexError: string index out of range
>>> b[5]+ b[6]+b[7]+b[8]
'busy'
>>> b[2]+b[3]
'am'
>>> b[0]
'i'
>>> b[1]
' '
>>> b[4]
' '
>>> b[1]+b[4]
'  '
>>> 
>>> c="she is beautiful"
>>> c[4]
'i'
>>> c[7]
'b'
>>> c[7]+c[8]+c[9]+c[10]+c[11]+c[12]+c[13]+c[14]+c[15]
'beautiful'
>>> c[4]+c[5]
'is'
c[0]+c[1]+c[2]
'she'
c[3]
' '
c[6]
' '
c[3]+c[6]
'  '
