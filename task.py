Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #task
>>> 
>>> a=[9,1,5,2,8,4,6,3,7,0]
>>> a1=a[0:5]
>>> a1
[9, 1, 5, 2, 8]
>>> a1.sort()
>>> a1
[1, 2, 5, 8, 9]
>>> a1.reverse()
>>> a1
[9, 8, 5, 2, 1]
>>> a2=a[5:10]
>>> a2
[4, 6, 3, 7, 0]
>>> a2.reverse()
>>> a2
[0, 7, 3, 6, 4]
>>> c=a2+a1
>>> c
[0, 7, 3, 6, 4, 9, 8, 5, 2, 1]
>>> a2.sort()
>>> a2
[0, 3, 4, 6, 7]
>>> a2.reverse()
>>> a2
[7, 6, 4, 3, 0]
>>> c=a2+a1
>>> c
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
