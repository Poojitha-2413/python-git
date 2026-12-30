Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #concatenation
>>> a="code"
>>> b="gnan"
>>> print(a+b)
codegnan
>>> a="python"
>>> b="course"
>>> print(a+" "+b)
python course
>>> print(fname+" "+lname).title())
SyntaxError: unmatched ')'
>>> print(fname+" "+lname.title())
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(fname+" "+lname.title())
NameError: name 'fname' is not defined
>>> fname="poojitha"
>>> lname="bhavanam"
>>> print(fname+" "+lname.title())
poojitha Bhavanam
>>> 
>>> #formatting
>>> a=24
>>> b=13
>>> print(a+b)
37
>>> print("the sum is,a+b")
the sum is,a+b
>>> print("the sum is",a+b)
the sum is 37
>>> city="vja"
>>> print("city is",city)
city is vja
>>> name="poojitha"
>>> print("the name is",name)
the name is poojitha
>>> 
>>> #format
>>> a=motu
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    a=motu
NameError: name 'motu' is not defined
>>> a="motu"
>>> b="patlu"
print("hello",a+b)
hello motupatlu
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} {}".format(a,b))
hello motu patlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu
print("hello {}\nhello {}".format(a,b))
hello motu
hello patlu
print("hello {} hello {}".format(a,b).title())
Hello Motu Hello Patlu


#fstring
a="john"
b="henry"
print(f"hello {a}{b}")
hello johnhenry
print(f"hello {a} {b}")
hello john henry
print(f"hello {a} hello {b}")
hello john hello henry
print((f"hello {a} hello {b}").title())
Hello John Hello Henry

a=24
b=13
print("multiplication is",a*b)
multiplication is 312
print("multiplication is".format(a,b))
multiplication is
print("multiplication is {}*{}".format(a,b))
multiplication is 24*13
print("multiplication is {}{}".format(a,b))
multiplication is 2413
print("multiplication is {}".format(a,b))
multiplication is 24
print("multiplication is {a}{b}".format(a,b))
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    print("multiplication is {a}{b}".format(a,b))
KeyError: 'a'
print(f"multiplication is a*b)
      
SyntaxError: unterminated f-string literal (detected at line 1)
print(f"multiplication is a*b")
      
multiplication is a*b
print(f"multiplication is {a*b})
      
SyntaxError: unterminated f-string literal (detected at line 1)
print(f"multiplication is {a*b}")
      
multiplication is 312
c=a*b
      
print(c)
      
312
print("product is {}".format(c))
      
product is 312
print("product is {}".format(a*b))
      
product is 312


#swapping of two numbers
      
a="hello"
      
b="world"
      
print("swapping of two variables",b,a)
      
swapping of two variables world hello
print("a,b=b,a")
      
a,b=b,a
print(a,b=b,a)
      
SyntaxError: positional argument follows keyword argument
print("swap two variables",a,b=b,a)
      
SyntaxError: positional argument follows keyword argument
print("swap two variables",b,a)
      
swap two variables world hello
